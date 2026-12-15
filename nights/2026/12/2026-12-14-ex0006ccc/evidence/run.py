import numpy as np, torch as t, json,time,hashlib,pathlib,math
P=pathlib.Path(__file__).parent;t.set_num_threads(1);t.set_default_dtype(t.float64);t.use_deterministic_algorithms(True)
NS=[0,1,4,16,64,256,1024,2048];SEEDS=[17,29,41];Q=96
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
assert sha(P/'PROTOCOL.md')==(P/'FREEZE.sha256').read_text().split()[0]
NF=7680;DF=7128;NP=3904;DP=3622;OR=80;AW=NF+OR+48;FIX=92;NEW=5*OR+4+32+math.ceil(2/3*4**3+2*4**2)+4;AFF=124;AI=40
NT=32*6*(3*(NF-96)+3*96+OR+4+44+24+48)+15*NP;DT=32*(3*(DF-108)+3*108+24)+15*DP;CAL=768*OR;FIT=CAL+3*(2*256*25+2*256*5*4+2*125+2*25*4)
def world(seed):
 rng=np.random.default_rng(seed);a=[];r=[];b=[]
 for _ in range(3):
  u=np.linalg.qr(rng.normal(size=(4,4)))[0];a.append((u*np.array([.65,.85,1.05,1.25]))@u.T);v=rng.normal(size=(4,4));r.append(v/np.linalg.norm(v,2));b.append(rng.normal(0,.2,4))
 return tuple(t.tensor(np.array(z)) for z in (a,r,b))
def oracle(w,c,x):
 a,r,b=w
 with t.no_grad():return t.bmm(a[c],x[:,:,None]).squeeze(-1)+.3*t.tanh(t.bmm(r[c],x[:,:,None]).squeeze(-1)+b[c])
def inp(c,b,*z):return t.cat((t.nn.functional.one_hot(c,3).to(b.dtype),b,*z),1)
def network(direct):
 h=54 if direct else 48;m=t.nn.Sequential(t.nn.Linear(7 if direct else 15,h),t.nn.Tanh(),t.nn.Linear(h,h),t.nn.Tanh(),t.nn.Linear(h,4 if direct else 16))
 if not direct:t.nn.init.zeros_(m[-1].weight);t.nn.init.zeros_(m[-1].bias)
 return m
def delta(m,w,c,b,x,shift=0):
 r=b-oracle(w,c,x);return .7*r+t.bmm(m(inp((c+shift)%3,b,x,r)).reshape(-1,4,4),r[:,:,None]).squeeze(-1)
def train(seed,w,c,x,b,direct):
 t.manual_seed(seed+1000);g=t.Generator().manual_seed(seed+2000);m=network(direct);opt=t.optim.Adam(m.parameters(),lr=.003);s={};times={};start=time.perf_counter()
 for n in range(2049):
  if n in NS:s[n]={k:v.detach().clone() for k,v in m.state_dict().items()};times[n]=time.perf_counter()-start
  if n==2048:break
  ids=t.randint(len(c),(32,),generator=g);ci,xi,bi=c[ids],x[ids],b[ids];opt.zero_grad()
  if direct:loss=(m(inp(ci,bi))-xi).square().mean()
  else:
   y=t.zeros_like(xi);losses=[]
   for _ in range(6):
    d=delta(m,w,ci,bi,y);losses.append((d-(xi-y)).square().mean());y=(y+d).detach()
   loss=t.stack(losses).mean()
  loss.backward();opt.step()
 return m,s,times
@t.no_grad()
def predict(kind,m,w,c,b,k,fit,shift=0):
 if kind=='direct':return m(inp(c,b))
 x=t.zeros_like(b)
 if kind=='affine':x=t.bmm(fit[c,:4].transpose(1,2),b[:,:,None]).squeeze(-1)+fit[c,4]
 for _ in range(k-(kind=='affine')):
  if kind=='neural':x=x+delta(m,w,c,b,x,shift)
  elif kind=='fixed':x=x+.7*(b-oracle(w,c,x))
  elif kind=='affine':x=x+t.bmm(fit[c,:4].transpose(1,2),(b-oracle(w,c,x))[:,:,None]).squeeze(-1)
  elif kind=='newton':
   y=oracle(w,c,x);cols=[]
   for j in range(4):
    xp=x.clone();xp[:,j]+=1e-5;cols.append((oracle(w,c,xp)-y)/1e-5)
   v,info=t.linalg.solve_ex(t.stack(cols,-1),(b-y)[:,:,None]);x=x+t.where(info[:,None]==0,v.squeeze(-1),t.full_like(x,float('nan')))
 return x
def good(p,z):return t.isfinite(p).all(1)&((p-z).norm(dim=1)<=.05*z.norm(dim=1).clamp_min(.1))
def evaluate(kind,m,w,f,k,fit,shift=0):
 sx,sc,sb,x,c1,c2,h,b=f;ss=predict(kind,m,w,sc,sb,k,fit,shift);hh=predict(kind,m,w,c2,b,k,fit,shift);xx=predict(kind,m,w,c1,hh,k,fit,shift)
 return np.stack([ss.numpy(),hh.numpy(),xx.numpy()]),dict(single=int(good(ss,sx).sum()),chain=int((good(hh,h)&good(xx,x)).sum()),invalid=int((~t.isfinite(ss).all(1)).sum()+(~(t.isfinite(hh).all(1)&t.isfinite(xx).all(1))).sum()))
def cost(kind,n,k):
 if kind=='neural':return ((CAL+n*NT) if n else 0,2*k*AW,2*k,NP*8)
 if kind=='direct':return ((CAL+n*DT) if n else 0,2*DF,0,DP*8)
 if kind=='fixed':return (0,2*k*FIX,2*k,8)
 if kind=='newton':return (0,2*k*NEW,10*k,0)
 return (FIT,2*(AI+(k-1)*AFF),2*(k-1),3*5*4*8)
def main():
 start=time.perf_counter();worlds={}
 for seed in SEEDS:
  w=world(seed);g=t.Generator().manual_seed(seed+2000);c=t.arange(3).repeat_interleave(256);x=t.rand((768,4),generator=g)*2-1;b=oracle(w,c,x)
  m,s,ts=train(seed,w,c,x,b,False);dm,ds,dts=train(seed,w,c,x,b,True)
  ck={f'{kind}_{n}_{key}':val.numpy() for kind,ss in [('neural',s),('direct',ds)] for n,v in ss.items() for key,val in v.items()};fit=[]
  for i in range(3):
   z=t.cat([b[c==i],t.ones((256,1))],1);fit.append(t.linalg.solve(z.T@z,z.T@x[c==i]))
  fit=t.stack(fit);ck['affine']=fit.numpy();cp=P/f'weights_{seed}.npz';np.savez_compressed(cp,**ck);ch=sha(cp)
  qg=t.Generator().manual_seed(seed+3000);sx=(t.rand((Q,4),generator=qg)*2-1)*.65;sc=(t.arange(Q)%3)[t.randperm(Q,generator=qg)];sb=oracle(w,sc,sx);xx=(t.rand((Q,4),generator=qg)*2-1)*.65;pair=(t.arange(Q)%9)[t.randperm(Q,generator=qg)];c1=pair//3;c2=pair%3;h=oracle(w,c1,xx);bb=oracle(w,c2,h);f=(sx,sc,sb,xx,c1,c2,h,bb)
  np.savez_compressed(P/f'fixtures_{seed}.npz',A=w[0],R=w[1],bias=w[2],cal_c=c,cal_x=x,cal_b=b,**dict(zip(('sx','sc','sb','x','c1','c2','h','b'),f)))
  rows={};pred={};drift={}
  with t.no_grad():
   for kind,model,snaps in [('neural',m,s),('direct',dm,ds),('fixed',None,{0:None}),('newton',None,{0:None}),('affine',None,{0:None})]:
    for n,weights in snaps.items():
     if model is not None:model.load_state_dict(weights)
     for k in ([1] if kind=='direct' else range(1,7)):
      key=f'{kind}_{n}_{k}';p,row=evaluate(kind,model,w,f,k,fit);prep,awake,calls,bytes_=cost(kind,n,k);rows[key]={**row,'prep':prep,'awake':awake,'oracle_calls_per_chain':calls,'retained_bytes':bytes_};pred[key]=p
     if kind=='neural':drift[str(n)]=float(delta(model,w,sc,sb,sx).norm(dim=1).max())
   m.load_state_dict(s[2048])
   for key,kind,shift in [('control_shift','neural',1),('control_zero','fixed',0),('control_restore','neural',0)]:pred[key],rows[key]=evaluate(kind,m,w,f,1,fit,shift)
  np.savez_compressed(P/f'predictions_{seed}.npz',**pred);worlds[str(seed)]={'rows':rows,'drift':drift,'checkpoint_sha256_before_queries':ch,'neural_training_seconds':ts,'direct_training_seconds':dts}
  print(seed,[(n,[rows[f'neural_{n}_{k}']['chain'] for k in range(1,7)]) for n in NS],flush=True)
 out={'protocol_sha256':sha(P/'PROTOCOL.md'),'code_sha256':sha(P/'run.py'),'worlds':worlds,'cost_proxy':dict(neural_awake=AW,direct_forward=DF,fixed_awake=FIX,newton_awake=NEW,affine_refine=AFF,affine_init=AI,neural_train_update=NT,direct_train_update=DT,calibration=CAL,affine_fit=FIT),'torch':t.__version__,'numpy':np.__version__,'elapsed_seconds':time.perf_counter()-start,'planned_per_world_per_arm':Q};(P/'results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()

# Independent NumPy replay; no imports from training/evaluation instrument.
import numpy as np,json,hashlib,pathlib,math
P=pathlib.Path(__file__).parent; R=json.loads((P/'results.json').read_text());NS=[0,1,4,16,64,256,1024,2048];N=96;W=[17,29,41];checks=0;maxdiff=0.;flips={}
def ck(x):
 global checks
 assert bool(x),f'check {checks+1}';checks+=1
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
for line in (P/'FREEZE.sha256').read_text().splitlines():
 h,p=line.split();ck(sha(P/pathlib.Path(p).name)==h)
ck(R['protocol_sha256']==sha(P/'PROTOCOL.md'));ck(R['code_sha256']==sha(P/'run.py'))
expected={f'neural_{n}_{k}' for n in NS for k in range(1,7)}|{f'direct_{n}_1' for n in NS}|{f'{a}_0_{k}' for a in ['fixed','newton','affine'] for k in range(1,7)}|{'control_shift','control_zero','control_restore'}
def test(a,b):return np.isfinite(a).all(axis=-1)&(np.linalg.norm(a-b,axis=-1)<=.05*np.maximum(np.linalg.norm(b,axis=-1),.1))
for seed in W:
 f=np.load(P/f'fixtures_{seed}.npz');s=np.load(P/f'weights_{seed}.npz');p=np.load(P/f'predictions_{seed}.npz');z=R['worlds'][str(seed)];rows=z['rows'];ck(set(p.files)==set(rows)==expected);ck(sha(P/f'weights_{seed}.npz')==z['checkpoint_sha256_before_queries']);ck(len(f['cal_x'])==768);ck(len(f['x'])==len(f['sx'])==N);ck(np.all(np.bincount(f['sc'])==32));ck(np.ptp(np.bincount(3*f['c1']+f['c2']))<=1)
 A,Rr,bias=f['A'],f['R'],f['bias'];ck(np.min(np.linalg.eigvalsh(A))>=.65-1e-12);ck(max(np.linalg.norm(x,2) for x in Rr)<=1+1e-12)
 def oracle(c,x):return np.einsum('nij,nj->ni',A[c],x)+.3*np.tanh(np.einsum('nij,nj->ni',Rr[c],x)+bias[c])
 for a,b in [(oracle(f['cal_c'],f['cal_x']),f['cal_b']),(oracle(f['sc'],f['sx']),f['sb']),(oracle(f['c1'],f['x']),f['h']),(oracle(f['c2'],f['h']),f['b'])]:ck(np.max(abs(a-b))<1e-12)
 for i in range(3):
  mask=f['cal_c']==i;zfit=np.column_stack([f['cal_b'][mask],np.ones(256)]);ck(np.max(abs(np.linalg.lstsq(zfit,f['cal_x'][mask],rcond=None)[0]-s['affine'][i]))<1e-10)
 def net(kind,n,c,b,*extra):
  y=np.column_stack([np.eye(3)[c],b,*extra]);prefix=f'{kind}_{n}_'
  for i in [0,2,4]:
   y=y@s[prefix+f'{i}.weight'].T+s[prefix+f'{i}.bias'];y=np.tanh(y) if i!=4 else y
  return y
 def predict(kind,n,c,b,k,shift=0):
  if kind=='direct':return net(kind,n,c,b)
  x=np.zeros_like(b);fit=s['affine']
  if kind=='affine':x=np.einsum('nji,nj->ni',fit[c,:4],b)+fit[c,4]
  for _ in range(k-(kind=='affine')):
   y=oracle(c,x);r=b-y
   if kind=='neural':x=x+.7*r+np.einsum('nij,nj->ni',net(kind,n,(c+shift)%3,b,x,r).reshape(-1,4,4),r)
   elif kind=='fixed':x=x+.7*r
   elif kind=='affine':x=x+np.einsum('nji,nj->ni',fit[c,:4],r)
   else:
    J=np.stack([(oracle(c,x+np.eye(4)[j]*1e-5)-y)/1e-5 for j in range(4)],axis=-1);x=x+np.linalg.solve(J,r[...,None]).squeeze(-1)
  return x
 def costs(kind,n,k):
  nf=2*(15*48+48*48+48*16)+96;df=2*(7*54+54*54+54*4)+108;nt=192*(3*(nf-96)+288+80+4+44+24+48)+15*3904;dt=32*(3*(df-108)+324+24)+15*3622
  if kind=='neural':return (61440+n*nt if n else 0,2*k*(nf+128),2*k,3904*8)
  if kind=='direct':return (61440+n*dt if n else 0,2*df,0,3622*8)
  if kind=='fixed':return (0,184*k,2*k,8)
  if kind=='newton':return (0,1030*k,10*k,0)
  return (131910,2*(40+(k-1)*124),2*(k-1),480)
 passmask={}
 for key in sorted(expected):
  if key.startswith('control'):kind,n,k,shift=('fixed',0,1,0) if key=='control_zero' else ('neural',2048,1,int(key=='control_shift'))
  else:kind,n,k=key.split('_');n,k=int(n),int(k);shift=0;ck(tuple(rows[key][a] for a in ('prep','awake','oracle_calls_per_chain','retained_bytes'))==costs(kind,n,k))
  ss=predict(kind,n,f['sc'],f['sb'],k,shift);hh=predict(kind,n,f['c2'],f['b'],k,shift);xx=predict(kind,n,f['c1'],hh,k,shift);replay=np.stack([ss,hh,xx]);raw=p[key];ck(raw.shape==(3,N,4));err=float(np.max(abs(raw-replay)));maxdiff=max(maxdiff,err);ck(err<1e-8);single=test(raw[0],f['sx']);chain=test(raw[1],f['h'])&test(raw[2],f['x']);ck(int(single.sum())==rows[key]['single']);ck(int(chain.sum())==rows[key]['chain']);ck(rows[key]['invalid']==0 and np.isfinite(raw).all());passmask[key]=chain
 ck(np.array_equal(p['control_restore'],p['neural_2048_1']));ck(np.array_equal(p['control_zero'],p['fixed_0_1']));ck(all(v==0 for v in R['worlds'][str(seed)]['drift'].values()));flips[str(seed)]={str(n):sum(int((passmask[f'neural_{n}_{k}']&~passmask[f'neural_{n}_{k+1}']).sum()) for k in range(1,6)) for n in NS}
rows=[R['worlds'][str(s)]['rows'] for s in W];den=288
pool=lambda key:sum(r[key]['chain'] for r in rows)
kmin=lambda n,rr:next((k for k in range(1,7) if sum(r[f'neural_{n}_{k}']['chain'] for r in rr)>=.9*N*len(rr)),None)
mins={str(n):[kmin(n,[r]) for r in rows]+[kmin(n,rows)] for n in NS};a,b=mins['64'],mins['2048'];ka,kb=a[-1],b[-1];g1=all(r['neural_2048_1']['single']>=.9*N for r in rows) and sum(r['neural_2048_1']['single']-r['neural_0_1']['single'] for r in rows)>=.1*den;g2a=all(x is not None for x in a+b) and all(y<=x for x,y in zip(a[:3],b[:3])) and sum(y<x for x,y in zip(a[:3],b[:3]))>=2 and kb<ka
ra,rb=rows[0][f'neural_64_{ka}'],rows[0][f'neural_2048_{kb}'];cost=lambda r,q:r['prep']+q*r['awake'];g2b=cost(rb,64)<cost(ra,64);breakeven=(rb['prep']-ra['prep'])/(ra['awake']-rb['awake']) if ra['awake']>rb['awake'] else None;g3=all(r[f'neural_2048_{kb}']['chain']>=.9*N for r in rows);correct=pool('neural_2048_1');g4=all(correct-pool(k)>=.1*den for k in ['control_shift','control_zero']);base={key:dict(chain=pool(key),cost64=cost(rows[0][key],64)) for key in expected if key.startswith(('direct','fixed','newton','affine'))};best=min((v['cost64'],k) for k,v in base.items() if v['chain']>=.9*den);g5=pool(f'neural_2048_{kb}')>=.9*den and cost(rb,64)<best[0]
out=dict(checks=checks,max_replay_abs_diff=maxdiff,scored_cases=len(expected)*len(W)*2*N,invalid=0,kmin=mins,flips=flips,gates={'01':g1,'02a':g2a,'02b':g2b,'02compound':g2a and g2b,'03':g3,'04':g4,'05':g5},pool_frontier={str(n):[pool(f'neural_{n}_{k}') for k in range(1,7)] for n in NS},world_k1=[r['neural_2048_1']['chain'] for r in rows],cost64_shallow=cost(ra,64),cost64_deep=cost(rb,64),break_even=breakeven,workloads={str(q):[cost(ra,q),cost(rb,q)] for q in [1,8,16,64,256,1024,4096,16384,65536,1048576]},baseline=base,best_baseline=best)
(P/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if k!='baseline'},indent=2))

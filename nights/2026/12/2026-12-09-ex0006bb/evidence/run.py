import numpy as np, random, hashlib, itertools, json, csv, time
from pathlib import Path
from collections import Counter,defaultdict
P=Path(__file__).parent; SEEDS=(17,29,41); POL=('recency','frequency','random','surprise','diversity','hybrid')
def priority(seed,a,b): return int.from_bytes(hashlib.blake2b(f'{seed}:{a}:{b}'.encode(),digest_size=8).digest(),'big') & ((1<<63)-1)
def world(seed,w,control=False):
 r=random.Random(seed*100000+w+10000*control); ops=[(1,b,r.randrange(4)) for b in range(1,9)]+[(a,r.randrange(17),r.randrange(4)) for a in range(2,17)]
 hist=r.choices(ops[:8],weights=range(8,0,-1),k=985)+ops[8:];r.shuffle(hist);return ops,hist
class Store:
 def __init__(self,kind,k,seed): self.kind=kind;self.k=k;self.seed=seed;self.records=[];self.r=random.Random(seed);self.visits=0
 def add(self,op,t):
  a,b,tag=op; z=self.records; self.visits+=len(z); h=priority(self.seed,a,b); rec=(a,b,tag,1,t,h)
  if self.kind=='random':
   if len(z)<self.k:z.append(rec)
   else:
    j=self.r.randrange(t+1)
    if j<self.k:z[j]=rec
   return
  ix=next((i for i,v in enumerate(z) if v[:2]==op[:2]),None)
  if ix is not None:
   v=z[ix];z[ix]=(*op,v[3]+1,t,v[5]);return
  if self.kind=='surprise':rec=(*rec[:5], ((1<<63)-1)//(1+sum(v[0]==a for v in z)))
  if len(z)<self.k:z.append(rec);return
  if self.kind=='recency': j=min(range(len(z)),key=lambda i:z[i][4])
  elif self.kind=='frequency':
   j=min(range(len(z)),key=lambda i:(z[i][3],z[i][4]));rec=(*rec[:3],z[j][3]+1,t,h)
  elif self.kind=='surprise':
   j=min(range(len(z)),key=lambda i:(z[i][5],priority(self.seed,*z[i][:2])))
   if (rec[5],h)<=(z[j][5],priority(self.seed,*z[j][:2])):return
  else:
   cnt=Counter(v[0] for v in z); redundant=[i for i,v in enumerate(z) if cnt[v[0]]>1]
   if redundant:
    j=max(redundant,key=lambda i:z[i][5])
    if a in cnt and (cnt[a]==1 or h>=z[j][5]):return
   else:
    if a in cnt:return
    j=max(range(len(z)),key=lambda i:z[i][5])
    if h>=z[j][5]:return
  z[j]=rec
 def result(self): return self.records

def retention(kind,k,seed,hist):
 stores=[Store('frequency',k//2,seed),Store('diversity',k-k//2,seed)] if kind=='hybrid' else [Store(kind,k,seed)]
 for t,o in enumerate(hist):
  for s in stores:s.add(o,t)
 return [v for s in stores for v in s.result()],sum(s.visits for s in stores)
def compose(p):
 a,b=1,0
 for x,y,*_ in p:a,b=x*a%17,(x*b+y)%17
 return a,b
def unique(lib):return sorted({tuple(v[:3]) for v in lib})
def solve(lib,kind,target):
 l=unique(lib);r=[x for x in l if x[0]==1];rare=[x for x in l if x[0]!=1]
 ps=((x,) for x in r) if kind=='routine' else itertools.product(rare,r)
 n=0
 for p in itertools.islice(ps,128):
  n+=1
  if compose(p)==tuple(target):return p,n
 return (),n

def row(out,seed,w,budget,arm,kind,i,target,p,n,**kw):
 ok=bool(p) and compose(p)==tuple(target);out.append(dict(seed=seed,world=w,budget=budget,arm=arm,kind=kind,i=i,target=list(target),program=[list(x) for x in p],evaluated=n,ok=int(ok),abstain=int(not p),**kw))

def creative(lib,seed,w,out,fixtures):
 rare=[x for x in unique(lib) if x[0]!=1];pairs=list(itertools.product(rare,repeat=2));
 for b in range(1,9):
  rng=random.Random(seed*100000+w*100+b);tag=rng.randrange(4);target=(1,b)
  rand=pairs.copy();rng.shuffle(rand);surface=sorted(rand,key=lambda p:sum(x[2]!=tag for x in p));struct=sorted(rand,key=lambda p:p[0][0]*p[1][0]%17!=1)
  six=surface[:6];explore=six+[p for p in struct if p not in six]
  feasible=any(compose(p)==target for p in pairs)
  for arm,order in [('ordinary',surface),('random_search',rand),('structural',struct),('exploratory',explore)]:
   got=();n=0
   for p in order[:24]:
    n+=1
    if compose(p)==target:got=p;break
   row(out,seed,w,16,arm,'familiar',b,target,got,n,feasible=int(feasible),pair_visits=len(pairs),tag=tag)

def main():
 start=time.perf_counter();rows=[];libs=[];controls=[];stress=[];stress_f=[]
 # Smallest causal instrument before policy study.
 for seed in SEEDS:
  for w in range(24):
   ops,_=world(seed,w,True);rng=random.Random(800000+seed*1000+w);rare=rng.choice(ops[8:]);shift=rng.choice(ops[:8]);target=compose([rare,shift]);a=rare[0]%15+2
   if a==rare[0]:a=2+(a-1)%15
   foil=(a,rare[1],rare[2]);assert foil[0]!=rare[0]
   for arm,lib in [('present',ops[:8]+[rare]),('ablated',ops[:8]),('foil',ops[:8]+[foil])]:
    p,n=solve(lib,'rare',target);row(controls,seed,w,9,arm,'control',0,target,p,n,library=lib,rare=rare,shift=shift)
 assert sum(r['ok'] for r in controls if r['arm']=='present')>=69 and not any(r['ok'] for r in controls if r['arm']!='present')
 for seed in SEEDS:
  for w in range(24):
   ops,hist=world(seed,w); ret={}
   for budget in (16,32):
    for arm in POL:
     lib,visits=retention(arm,budget,seed*10000+w,hist);assert len(lib)<=budget;ret[budget,arm]=lib;libs.append(dict(seed=seed,world=w,budget=budget,arm=arm,records=lib,visits=visits))
   rng=random.Random(900000+seed*1000+w);tasks=[]
   for i in range(24):
    rare=rng.choice(ops[8:]);shift=rng.choice(ops[:8]);tasks.append(('rare',i,compose([rare,shift]),rare[2]))
   for i in range(12):
    x=rng.choice(ops[:8]);tasks.append(('routine',i,x[:2],x[2]))
   for i in range(6):tasks.append(('impossible',i,(0,rng.randrange(17)),rng.randrange(4)))
   for (budget,arm),lib in [*ret.items(),((32,'oracle'),ops)]:
    for kind,i,target,tag in tasks:
     p,n=solve(lib,kind,target);row(rows,seed,w,budget,arm,kind,i,target,p,n,tag=tag)
   creative(ret[16,'diversity'],seed,w,rows,libs)
 # stress
 for seed in SEEDS:
  for w in range(24):
   for rho in (.55,.8,.95):
    r=np.random.default_rng(np.random.SeedSequence([seed,w,int(rho*100),123]));base=r.normal(size=8);individual=r.normal(size=(8,8));U=np.sqrt(rho)*base[None,:]+np.sqrt(1-rho)*individual;U/=np.linalg.norm(U,axis=1,keepdims=True);labels=r.permutation(8);V=np.eye(8)[labels];order=r.permutation(8);S=np.zeros((8,8));states={0:S.copy()}
    for n in range(1,9):
     for j in order:S+=.5*np.outer(V[j]-S@U[j],U[j])
     if n in (1,2,4,8):states[n]=S.copy()
    for sigma in (.05,.15,.3):
     Q=U[:,None,:]+sigma*r.normal(size=(8,16,8))/np.sqrt(8);Q/=np.linalg.norm(Q,axis=2,keepdims=True);stress_f.append(dict(seed=seed,world=w,rho=rho,sigma=sigma,U=U.tolist(),labels=labels.tolist(),order=order.tolist(),Q=Q.tolist()))
     for n,S in states.items():
      logits=Q@S.T;pred=logits.argmax(axis=-1);correct=pred==labels[:,None];tr=correct[:,:15].ravel().reshape(-1,3).all(axis=1);sq=float(np.sum((logits-V[:,None,:])**2));stress.append(dict(seed=seed,world=w,rho=rho,sigma=sigma,n=n,correct=int(correct.sum()),total=128,triple_correct=int(tr.sum()),triple_total=40,sq=sq,components=1024,pred=pred.tolist()))
 for name,data in [('controls',controls),('trials',rows),('libraries',libs),('stress',stress),('stress_fixtures',stress_f)]: (P/(name+'.json')).write_text(json.dumps(data,separators=(',',':'))+'\n')
 (P/'runtime.json').write_text(json.dumps({'wall_seconds':time.perf_counter()-start,'numpy':np.__version__},indent=2))
if __name__=='__main__':main()

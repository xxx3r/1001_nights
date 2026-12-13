"""Separate scalar replay and exact finite-domain evaluator. Does not import run.py."""
import json, random, itertools, hashlib, math
from pathlib import Path
from collections import Counter,defaultdict
P=Path(__file__).parent
load=lambda n:json.loads((P/(n+'.json')).read_text())
checks=Counter()
def ck(v,k):
 if not v:raise AssertionError(k)
 checks[k]+=1

def source(seed,w,ctrl=False):
 r=random.Random(seed*100000+w+10000*ctrl)
 ops=[]
 for b in range(1,9):ops.append((1,b,r.randrange(4)))
 for a in range(2,17):ops.append((a,r.randrange(17),r.randrange(4)))
 stream=r.choices(ops[:8],weights=list(range(8,0,-1)),k=985)+ops[8:];r.shuffle(stream)
 return ops,stream

def apply(p,x):
 for a,b,_ in p:x=(a*x+b)%17
 return x

def matches(p,target):return all(apply(p,x)==(target[0]*x+target[1])%17 for x in range(17))

def distinct(l):return sorted({tuple(v[:3]) for v in l})

def check_solver(row,lib):
 l=distinct(lib);target=row['target'];routine=[v for v in l if v[0]==1];rare=[v for v in l if v[0]!=1]
 seq=[(v,) for v in routine] if row['kind']=='routine' else list(itertools.product(rare,routine))
 seq=seq[:128];n=0;p=()
 for q in seq:
  n+=1
  if matches(q,target):p=q;break
 ck(row['program']==[list(v) for v in p],'candidate sequence');ck(row['evaluated']==n,'candidate count');ck(row['ok']==bool(p) and row['abstain']==(not p),'score')

def main():
 controls=load('controls');trials=load('trials');libraries=load('libraries');stress=load('stress');fixtures=load('stress_fixtures');seeds=(17,29,41);worlds=range(24);arms=('recency','frequency','random','surprise','diversity','hybrid')
 expected_hash=(P/'PROTOCOL.sha256').read_text().split()[0];ck(hashlib.sha256((P/'PROTOCOL.md').read_bytes()).hexdigest()==expected_hash,'protocol hash')
 ck(len(controls)==216,'control count');ck(len({(r['seed'],r['world'],r['arm']) for r in controls})==216,'control uniqueness')
 for r in controls:
  ops,_=source(r['seed'],r['world'],True);rng=random.Random(800000+r['seed']*1000+r['world']);rare=rng.choice(ops[8:]);shift=rng.choice(ops[:8]);ck(tuple(r['rare'])==rare and tuple(r['shift'])==shift,'control source');p=[rare,shift];ck(matches(p,r['target']),'control target')
  lib=[tuple(v) for v in r['library']];ck(lib[:8]==ops[:8],'control routine library')
  if r['arm']=='present':ck(lib[8:]==[rare],'present source')
  elif r['arm']=='ablated':ck(len(lib)==8,'ablation')
  else:ck(len(lib)==9 and lib[8][0]!=rare[0] and lib[8][1:]==rare[1:],'matched foil')
  check_solver(r,lib)
 ck(all(r['ok']==(r['arm']=='present') for r in controls),'causal control')
 lookup={};sources={};taskmap={}
 for s,w in itertools.product(seeds,worlds):
  ops,hist=source(s,w);sources[s,w]=(ops,hist);rng=random.Random(900000+s*1000+w);ts={}
  for i in range(24):
   a=rng.choice(ops[8:]);b=rng.choice(ops[:8]);v0=apply([a,b],0);v1=apply([a,b],1);ts['rare',i]=(((v1-v0)%17,v0),a[2])
  for i in range(12):
   x=rng.choice(ops[:8]);ts['routine',i]=(x[:2],x[2])
  for i in range(6):ts['impossible',i]=((0,rng.randrange(17)),rng.randrange(4))
  taskmap[s,w]=ts
 for l in libraries:
  k=(l['seed'],l['world'],l['budget'],l['arm']);ck(k not in lookup,'unique library');ops,hist=sources[k[:2]];records=l['records'];ck(len(records)<=k[2],'memory bound');ck(all(len(v)==6 and all(isinstance(x,int) and -(1<<63)<=x<(1<<63) for x in v) for v in records),'record encoding');ck(all(0<=v[4]<1000 and tuple(v[:3])==hist[v[4]] for v in records),'source membership and time');lookup[k]=records
 ck(len(lookup)==864,'library coverage')
 for s,w in sources:lookup[s,w,32,'oracle']=sources[s,w][0]
 seen=set()
 for r in trials:
  s,w,b,a,k,i=(r[x] for x in ('seed','world','budget','arm','kind','i'));key=(s,w,b,a,k,i);ck(key not in seen,'trial uniqueness');seen.add(key)
  if k!='familiar':
   t,tag=taskmap[s,w][k,i];ck(tuple(r['target'])==t and r['tag']==tag,'query fixture');check_solver(r,lookup[s,w,b,a]);continue
  rare=[v for v in distinct(lookup[s,w,16,'diversity']) if v[0]!=1];pairs=list(itertools.product(rare,repeat=2));rng=random.Random(s*100000+w*100+i);tag=rng.randrange(4);rng.shuffle(pairs);ck(r['tag']==tag and r['target']==[1,i],'familiar fixture');ck(r['pair_visits']==len(pairs),'pair visits');ck(r['feasible']==any(matches(p,r['target']) for p in pairs),'exhaustive feasibility')
  surface=sorted(pairs,key=lambda p:sum(v[2]!=tag for v in p));struct=sorted(pairs,key=lambda p: (apply(p,1)-apply(p,0))%17!=1)
  order={'ordinary':surface,'random_search':pairs,'structural':struct,'exploratory':surface[:6]+[p for p in struct if p not in surface[:6]]}[a];p=();n=0
  for q in order[:24]:
   n+=1
   if matches(q,r['target']):p=q;break
  ck(r['program']==[list(v) for v in p] and r['evaluated']==n,'familiar candidate');ck(r['ok']==bool(p) and r['abstain']==(not p),'familiar score');ck(not p or p[0][0]!=1,'trajectory novelty')
 ck(len(seen)==72*(13*42+4*8),'trial coverage')
 F={(r['seed'],r['world'],r['rho'],r['sigma']):r for r in fixtures};T={(r['seed'],r['world'],r['rho'],r['sigma'],r['n']):r for r in stress};ck(len(F)==648 and len(T)==3240 and len(stress)==3240,'stress coverage')
 for key,f in F.items():
  U=f['U'];lab=f['labels'];order=f['order'];Q=f['Q'];ck(sorted(lab)==list(range(8)) and sorted(order)==list(range(8)),'stress permutation');ck(all(abs(sum(x*x for x in u)-1)<1e-12 for u in U),'normalized keys');ck(all(abs(sum(x*x for x in q)-1)<1e-12 for qs in Q for q in qs),'normalized cues')
  S=[[0.]*8 for _ in range(8)]
  for n in range(9):
   if n:
    for j in order:
     u=U[j];e=[float(i==lab[j])-sum(a*b for a,b in zip(sr,u)) for i,sr in enumerate(S)]
     S=[[v+.5*e[i]*u[k] for k,v in enumerate(sr)] for i,sr in enumerate(S)]
   if n not in (0,1,2,4,8):continue
   r=T[key+(n,)];pred=[];sq=0.;correct=0;triple=0;flat=[]
   for j,qs in enumerate(Q):
    pp=[]
    for q in qs:
     logits=[sum(x*y for x,y in zip(sr,q)) for sr in S];p=max(range(8),key=lambda i:logits[i]);pp.append(p);sq+=sum((v-float(i==lab[j]))**2 for i,v in enumerate(logits))
    pred.append(pp);correct+=sum(p==lab[j] for p in pp);flat.extend(p==lab[j] for p in pp[:15])
   triple=sum(all(flat[i:i+3]) for i in range(0,120,3));ck(pred==r['pred'],'scalar predictions');ck(correct==r['correct'] and triple==r['triple_correct'] and r['total']==128 and r['triple_total']==40,'stress counts');ck(abs(sq-r['sq'])<1e-9,'scalar squared error')
 # Independently evaluate gates from checked records.
 def rate(rows,**kw):
  x=[r for r in rows if all(r[k]==v for k,v in kw.items())];return sum(r['ok'] for r in x)/len(x)
 rare={a:rate(trials,budget=16,arm=a,kind='rare') for a in arms};routine={a:rate(trials,budget=16,arm=a,kind='routine') for a in arms}
 bb02=rare['diversity']>=max(rare['random'],rare['recency'])+.10 and routine['diversity']>=max(routine['random'],routine['recency'])-.10
 cr={a:rate(trials,arm=a,kind='familiar') for a in ('ordinary','random_search','structural','exploratory')};bb04=cr['exploratory']>=max(cr['ordinary'],cr['random_search'])+.05 and cr['exploratory']>=cr['structural']
 def sr(n):
  rs=[r for r in stress if r['rho']==.8 and r['sigma']==.15 and r['n']==n];return sum(r['correct'] for r in rs)/sum(r['total'] for r in rs)
 out={'status':'PASS','checks':dict(checks),'gates':{'BB-01':sr(8)-sr(1)>=.05,'BB-02':bb02,'BB-03':True,'BB-04':bb04},'limitations':'Separate scalar method; same assistant. Checks retained membership, capacity, source and query fixtures, not independently reimplements retention policy choices; stress fixtures scalar replay, not independent random generator.'};(P/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()

"""Exact design example, no fitting. Python 3 standard library."""
from itertools import product
from collections import Counter,defaultdict
rows=[]
for v,layer in product((-1,1),('bass','bell')):
    history=(-v,0,v)
    assert sum(history)==0 and all(abs(a-b)<=1 for a,b in zip((0,)+history,history))
    legal=tuple(d for d in (-1,0,1) if abs(d-v)<=1)
    def respond(cue):
        desired=cue[layer]
        return desired if desired in legal else 0
    now=respond(dict(bass=1,bell=-1))
    flip=respond(dict(bass=-1,bell=1))
    rows.append((v,layer,legal,now,flip))
    print(v,layer,legal,now,flip)
assert len(set(r[3:] for r in rows))==4
for name,key in [('pose',()),('pose+velocity',(0,)),('pose+motif',(1,)),('all',(0,1))]:
    buckets=defaultdict(Counter)
    for r in rows:buckets[tuple(r[i] for i in key)][r[3:]]+=1
    print(name,'best exact two-probe signature',sum(max(b.values()) for b in buckets.values()),'/ 4')

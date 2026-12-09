# Separate scalar implementation; does not import run.py.
import csv,json,math,hashlib,collections
from pathlib import Path
import numpy as np
P=Path(__file__).resolve().parent
sessions=json.loads((P/'sessions.json').read_text()); result=json.loads((P/'results.json').read_text())
assert hashlib.sha256((P/'PROTOCOL.md').read_bytes()).hexdigest()==result['protocol_sha256']
assert len(sessions)==192 and len({(s['geometry'],s['seed'],s['session']) for s in sessions})==192
expected={}; previous={}; counts=collections.defaultdict(lambda:[0,0]); rmse=collections.defaultdict(lambda:[0.,0])
def scalar_fit(keys,labels,order):
    mat=[[0.]*8 for _ in range(8)]; snap={0:np.array(mat)}
    for epoch in range(1,9):
        for i in order:
            x=keys[i]
            for j in range(8):
                residual=(j==labels[i])-math.fsum(a*b for a,b in zip(mat[j],x))
                mat[j]=[a+residual*b/2 for a,b in zip(mat[j],x)]
        if epoch in (1,2,4,8): snap[epoch]=np.array(mat)
    return snap
for s in sessions:
    g,seed,k=s['geometry'],s['seed'],s['session']; labels=s['bindings']; order=s['order']; offsets=s['offsets']; pair=(g,seed)
    assert g in ('orthogonal','correlated') and seed in (17,29,41) and 0<=k<32
    assert sorted(labels)==sorted(order)==list(range(8)) and all(len(set(o))==4 and all(1<=x<=16 for x in o) for o in offsets)
    keys=[[float(i==j) if g=='orthogonal' else (math.sqrt(.5)*float(i==j)+(math.sqrt(4.5)-math.sqrt(.5))/8) for j in range(8)] for i in range(8)]
    fits=scalar_fit(keys,labels,order); wrong=scalar_fit(keys,[(x+1)%8 for x in labels],order)[8]
    a,v,b=np.linalg.svd(fits[8],full_matrices=False); patch=(a[:,:4]*v[:4])@b[:4,:]
    old=previous.get(pair)
    if old: assert k==old[0]+1 and all(a!=b for a,b in zip(labels,old[1]))
    else: assert k==0
    for i,key in enumerate(keys):
        q=np.array(key); z=np.zeros(8); z[labels[i]]=1
        m=z if i in order[:2] else np.zeros(8)
        scores={'kv':z,'empty':np.zeros(8),'M':m,'adapter':patch@q,'combined':m if i in order[:2] else (fits[8]+patch)@q/2,'shuffled':wrong@q}
        scores.update({'S'+str(n):fit@q for n,fit in fits.items()})
        if old: scores['stale']=old[2]@q
        for arm,sc in scores.items():
            if arm.startswith('S') and arm[1:].isdigit():
                r=rmse[(g,seed,arm)];r[0]+=sum((sc-z)**2);r[1]+=8
            # Numerical tie at nonunique SVD cut can rotate basis; compare exact outputs for fixed backend except near-ties.
            for off in offsets[i]:
                target=(labels[i]+off)%17; idx=(g,seed,k,arm,i,off); assert idx not in expected
                top=np.max(sc); choices=([(j+off)%17 for j in range(8) if top-sc[j]<=1e-12] if arm in ("adapter","combined") else [(int(np.argmax(sc))+off)%17])
                expected[idx]=(target,choices)
    previous[pair]=(k,labels,fits[8])
seen=set(); ambiguous=0; mismatch=[]
with (P/'trials.csv').open() as f:
    for r in csv.DictReader(f):
        g,seed,k,arm,i,off=r['geometry'],int(r['seed']),int(r['session']),r['arm'],int(r['key']),int(r['offset']);idx=(g,seed,k,arm,i,off)
        assert idx in expected and idx not in seen;seen.add(idx); target,choices=expected[idx];answer=int(r['answer']); correct=int(r['correct']);assert int(r['target'])==target and correct==int(answer==target)
        if len(choices)>1: ambiguous+=1
        if answer not in choices: mismatch.append((idx,answer,choices))
        c=counts[(g,seed,arm)];c[0]+=correct;c[1]+=1
assert seen==set(expected) and len(seen)==result['planned_and_scored'] and result['invalid']==0
for r in result['by_seed']:
    key=(r['geometry'],r['seed'],r['arm']);assert counts[key]==[r['correct'],r['total']]
    if r['vector_rmse'] is not None: assert abs(math.sqrt(rmse[key][0]/rmse[key][1])-r['vector_rmse'])<1e-12
assert len(counts)==len(result['by_seed'])
def pooled(g,a):
    c,n=map(sum,zip(*(v for (gg,_,aa),v in counts.items() if gg==g and aa==a)));return c,n,c/n
s=pooled('correlated','S8');kv=pooled('correlated','kv');e=pooled('correlated','empty');
# Rank-four cutoff can be degenerate, particularly for orthogonal keys; report mismatches separately, do not certify those arms blindly.
assert result['session_payload_bytes']=={'kv':1024,'empty':0,'M':256,'S8':512,'adapter':512,'combined':1280,'S1':512,'S0':512,'S2':512,'S4':512,'shuffled':512,'stale':512}
nonadapter=[m for m in mismatch if m[0][3] not in ('adapter','combined')]
assert not nonadapter
verdict='PASS' if kv[2]-s[2]<=.05 and s[2]-e[2]>=.10 and result['session_payload_bytes']['S8']<=1280 else 'FAIL'
# Any secondary mismatches are disclosed as verification limitations, never used to alter the primary gate.
report={'coverage':len(seen),'near_tie_rows':ambiguous,'secondary_adapter_mismatch_rows':len(mismatch),'mismatch_examples':mismatch[:5],'nonadapter_mismatches':len(nonadapter),'primary':{'S8':s,'KV':kv,'empty':e,'gap_pp':100*(kv[2]-s[2]),'gain_pp':100*(s[2]-e[2])},'primary_verdict':verdict,'method':'Independent scalar replay and oracle, SVD via same NumPy backend; near-ties allowed only for adapter and combined arms; all other discrete predictions checked with strict argmax and counts.'}
(P/'verification.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))

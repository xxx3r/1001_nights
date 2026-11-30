import json, platform, hashlib
from pathlib import Path
import numpy as np
HERE=Path(__file__).resolve().parent
I=np.eye(3); W=np.array([[0,0,1],[1,0,0],[0,1,0]],dtype=float)
D=np.linalg.matrix_power(I+W,3)-I-W
U,S,Vh=np.linalg.svd(D,full_matrices=False)
patches={0:np.zeros_like(D),1:(U[:,:1]*S[:1])@Vh[:1],2:(U[:,:2]*S[:2])@Vh[:2],3:D.copy()}
def oracle(X):
    a,b,c=X.T.copy()
    for _ in range(3): a,b,c=a+c,a+b,b+c
    return np.column_stack([a,b,c])
def eval_raw(X,P):
    y=oracle(X); pred=X+X@(W+P).T
    e=np.linalg.norm(pred-y,axis=1); t=np.linalg.norm(y,axis=1)
    assert np.all(np.isfinite(e)) and np.all(np.isfinite(t))
    return dict(n=len(X),exact=int(np.sum(e<=1e-10*np.maximum(1,t))),sse=float(e@e),sst=float(t@t))
def combine(rows):
    n=sum(r['n'] for r in rows); exact=sum(r['exact'] for r in rows)
    return dict(n=n,exact=exact,relative_l2=float(np.sqrt(sum(r['sse'] for r in rows)/sum(r['sst'] for r in rows))))
seeds=[20261129,20261130,20261201]; records={str(r):{} for r in patches}
for seed in seeds:
    rng=np.random.default_rng(seed)
    uniform=rng.normal(size=(256,1))*np.ones((1,3)); centered=rng.normal(size=(256,3)); centered-=centered.mean(axis=1,keepdims=True); full=rng.normal(size=(256,3))
    for name,X in [('uniform',uniform),('zero_sum',centered),('full',full)]:
        assert np.all(np.linalg.norm(X,axis=1)>0)
        for r,P in patches.items(): records[str(r)].setdefault(name,[]).append(eval_raw(X,P))
summary={}
for r,P in patches.items():
    summary[str(r)]={'actual_rank':int(np.linalg.matrix_rank(P,tol=1e-10)),'patch':P.tolist(),'spectral_error':float(np.linalg.norm(D-P,2)),'basis':eval_raw(I,P),'sets':{n:combine(rows) for n,rows in records[str(r)].items()}}
selected=min(r for r in patches if summary[str(r)]['sets']['uniform']['exact']==768)
full=summary['3']; low=summary['1']; passed=all(v['exact']==768 for v in full['sets'].values()) and full['basis']['exact']==3 and np.max(np.abs((I+W+D)-np.linalg.matrix_power(I+W,3)))<=1e-10
trap=low['sets']['uniform']['exact']==768 and all(low['sets'][n]['exact']<=.05*768 for n in ('zero_sum','full'))
assert all(v['n']==768 for arm in summary.values() for v in arm['sets'].values())
result={'python':platform.python_version(),'numpy':np.__version__,'seeds':seeds,'protocol_sha256':hashlib.sha256((HERE/'PROTOCOL.md').read_bytes()).hexdigest(),'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'singular_values':S.tolist(),'delta':D.tolist(),'arms':summary,'raw_per_seed':records,'selected_rank':selected,'instrument_pass':bool(passed),'narrow_trap':bool(trap),'planned_scored_per_arm':2304,'failed_or_malformed':0}
(HERE/'results.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:v for k,v in result.items() if k!='raw_per_seed'},indent=2))

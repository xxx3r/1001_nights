import csv,json,hashlib,platform
from pathlib import Path
import numpy as np
P=Path(__file__).resolve().parent
SEEDS=(17,29,41); DEPTH=(0,1,2,4,8); D=8
ARMS=('kv','empty','M','S8','adapter','combined','S1','S0','S2','S4','shuffled','stale')
def keys(g):
    return np.eye(D) if g=='orthogonal' else np.sqrt(.5)*np.eye(D)+(np.sqrt(4.5)-np.sqrt(.5))/D*np.ones((D,D))
def write(U,V):
    s=np.zeros((D,D)); states={0:s.copy()}
    for n in range(1,9):
        for u,v in zip(U,V): s+=.5*np.outer(v-s@u,u)
        if n in DEPTH: states[n]=s.copy()
    return states
def read(arm,state,q):
    if arm=='empty': return np.zeros(D)
    if arm in ('kv','M'):
        u,v=state; hits=np.where(np.linalg.norm(u-q,axis=1)<1e-10)[0]
        return v[hits[0]] if len(hits) else np.zeros(D)
    if arm=='adapter': a,b=state; return a@(b@q)
    if arm=='combined':
        m,s,ad=state; v=read('M',m,q)
        return v if np.any(v) else .5*(s@q+read('adapter',ad,q))
    return state@q

def payload(x):
    if x is None: return 0
    if isinstance(x,tuple): return sum(payload(y) for y in x)
    return x.nbytes

def main():
    sessions=[]; rows=[]; summaries={}; errors={}; checks=0; max_bytes={}
    for g in ('orthogonal','correlated'):
        U=keys(g); gram=U@U.T
        assert np.allclose(gram,np.eye(D) if g=='orthogonal' else .5*np.eye(D)+.5*np.ones((D,D)))
        for seed in SEEDS:
            rng=np.random.default_rng(seed); qrng=np.random.default_rng(seed+10000); previous=None; prev_s=None
            for session in range(32):
                v=rng.permutation(D)
                while previous is not None and np.any(v==previous): v=rng.permutation(D)
                order=rng.permutation(D); V=np.eye(D)[v]; X=U[order].copy(); Y=V[order].copy()
                assert np.allclose(np.linalg.solve(U,V).T@U.T,V.T); checks+=1
                states=write(X,Y); s=states[8]; a,sigma,bt=np.linalg.svd(s,full_matrices=False); ad=(a[:,:4]*sigma[:4],bt[:4,:].copy()); m=(X[:2].copy(),Y[:2].copy())
                wrong=write(X,np.eye(D)[(v[order]+1)%D])[8]
                mem={'kv':(X,Y),'empty':None,'M':m,'S8':s,'adapter':ad,'combined':(m,s,ad),'S1':states[1],'S0':states[0],'S2':states[2],'S4':states[4],'shuffled':wrong}
                if prev_s is not None: mem['stale']=prev_s
                for arm,st in mem.items(): max_bytes[arm]=max(max_bytes.get(arm,0),payload(st)); assert payload(st)<=1280
                # Oracle owns v; read() receives only arm-specific state and public key.
                offsets=[qrng.choice(np.arange(1,17),4,replace=False).tolist() for _ in range(D)]
                sessions.append(dict(geometry=g,seed=seed,session=session,bindings=v.tolist(),order=order.tolist(),offsets=offsets))
                for arm,st in mem.items():
                    k=(g,seed,arm); rec=summaries.setdefault(k,[0,0]); err=errors.setdefault(k,[0.,0])
                    for i,q in enumerate(U):
                        score=read(arm,st,q); assert score.shape==(D,) and np.all(np.isfinite(score))
                        if arm.startswith('S') and arm[1:].isdigit(): err[0]+=float(np.sum((score-V[i])**2));err[1]+=D
                        pred=int(np.argmax(score))
                        for off in offsets[i]:
                            target=(int(v[i])+off)%17; answer=(pred+off)%17; correct=int(target==answer);rec[0]+=correct;rec[1]+=1
                            rows.append((g,seed,session,arm,i,off,target,answer,correct))
                previous=v.copy();prev_s=s.copy()
    out={'python':platform.python_version(),'numpy':np.__version__,'protocol_sha256':hashlib.sha256((P/'PROTOCOL.md').read_bytes()).hexdigest(),'qualification_sessions':checks,'session_payload_bytes':max_bytes,'planned_and_scored':len(rows),'invalid':0,'by_seed':[dict(geometry=g,seed=seed,arm=arm,correct=c,total=n,accuracy=c/n,vector_rmse=(errors[(g,seed,arm)][0]/errors[(g,seed,arm)][1])**.5 if errors[(g,seed,arm)][1] else None) for (g,seed,arm),(c,n) in sorted(summaries.items())]}
    (P/'sessions.json').write_text(json.dumps(sessions,indent=2)+'\n');(P/'results.json').write_text(json.dumps(out,indent=2)+'\n')
    with (P/'trials.csv').open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['geometry','seed','session','arm','key','offset','target','answer','correct']);w.writerows(rows)
if __name__=='__main__': main()

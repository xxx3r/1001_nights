import numpy as np, json, time, hashlib, platform, csv
from pathlib import Path
P=Path(__file__).parent; D=8; SEEDS=[17,29,41]; SPECTRA=[.60,.35,.20]; NS=[0,1,2,4,8]; KS=[1,2,4,6]; QNUM=64

def dump(name,x): (P/name).write_text(json.dumps(x,indent=2,allow_nan=False)+'\n')
def inverse(a):
    m=np.concatenate([a.copy(),np.eye(D)],axis=1); ops=swaps=0
    for j in range(D):
        pivot=j+int(np.argmax(abs(m[j:,j])))
        if pivot!=j: m[[j,pivot]]=m[[pivot,j]]; swaps+=1
        div=m[j,j]; m[j]=m[j]/div; ops+=2*D
        for i in range(D):
            if i!=j:
                fac=m[i,j]; m[i]-=fac*m[j]; ops+=4*D
    return m[:,D:],ops,swaps

def awake(a,B,b,K,identity=False):
    x=b.copy() if identity else b@B.T
    for _ in range(1,K):
        r=b-x@a.T
        x=x+(r if identity else r@B.T)
    return x

def cost(N,K): return (N*2048, 136*(K-1) if N==0 else 120+256*(K-1))
def stats(x,y,b,a):
    rel=np.linalg.norm(y-x,axis=1)/np.linalg.norm(x,axis=1)
    res=np.linalg.norm(y@a.T-b,axis=1)/np.linalg.norm(b,axis=1)
    exact=np.all(np.rint(y)==x,axis=1); joint=exact & (rel<=.05)
    assert np.isfinite(y).all() and np.isfinite(rel).all() and np.isfinite(res).all()
    return exact,joint,rel,res

def main():
    t=time.perf_counter(); assert hashlib.sha256((P/'PROTOCOL.md').read_bytes()).hexdigest()==(P/'PROTOCOL.sha256').read_text().split()[0]
    fixtures=[]; summaries=[]
    with (P/'trials.csv').open('w',newline='') as f:
        wr=csv.writer(f);wr.writerow(['seed','spectrum','world','arm','query','exact','joint','relative_error','relative_residual',*[f'y{i}' for i in range(D)]])
        for seed in SEEDS:
            for si,a0 in enumerate(SPECTRA):
                for w in range(6):
                    rng=np.random.default_rng(np.random.SeedSequence([seed,si,w,0])); qrng=np.random.default_rng(np.random.SeedSequence([seed,si,w,1]))
                    U=np.linalg.qr(rng.normal(size=(D,D)))[0]; a=(U*np.linspace(a0,1,D))@U.T
                    V=np.linalg.qr(rng.normal(size=(D,D)))[0]; q=a@V
                    B=np.eye(D); Bs={0:B.copy()}; wrong=np.eye(D); neu=np.eye(D)
                    for n in range(1,9):
                        B=B+(V-B@q)@q.T
                        wrong=wrong+(np.roll(V,1,axis=1)-wrong@q)@q.T
                        neu=neu+np.eye(D)-a@neu
                        if n in NS: Bs[n]=B.copy()
                    inv,ops,swaps=inverse(a); assert np.max(abs(a@inv-np.eye(D)))<1e-12 and np.max(abs(inv@a-np.eye(D)))<1e-12
                    arms={f'N{n}K{k}':(Bs[n],k,n==0,*cost(n,k)) for n in NS for k in KS}
                    arms['N0K5']=(Bs[0],5,True,*cost(0,5));arms['wrong_N8K2']=(wrong,2,False,*cost(8,2));arms['neumann_N8K2']=(neu,2,False,8*1088,376);arms['direct']=(inv,1,False,ops,120)
                    x=qrng.integers(-2,3,size=(QNUM,D));x[np.all(x==0,axis=1),0]=1;b=x@a.T
                    fixtures.append(dict(seed=seed,spectrum=a0,world=w,A=a.tolist(),U=U.tolist(),V=V.tolist(),Q=q.tolist(),x=x.tolist(),b=b.tolist(),inverse_swaps=swaps))
                    for name,(state,k,ident,sleep,per) in arms.items():
                        y=awake(a,state,b,k,ident); exact,joint,rel,res=stats(x,y,b,a)
                        probes=awake(a,state,U.T@a.T,k,ident); pe=np.linalg.norm(probes-U.T,axis=1)
                        summaries.append(dict(seed=seed,spectrum=a0,world=w,arm=name,n=QNUM,exact=int(exact.sum()),joint=int(joint.sum()),mean_rel=float(rel.mean()),mean_res=float(res.mean()),max_probe=float(pe.max()),sleep=sleep,awake=per,state_bytes=0 if ident else 512))
                        for i in range(QNUM): wr.writerow([seed,a0,w,name,i,int(exact[i]),int(joint[i]),float(rel[i]),float(res[i]),*map(float,y[i])])
    dump('fixtures.json',fixtures);dump('worlds.json',summaries)
    agg=[]
    for a0 in SPECTRA:
        names=sorted({r['arm'] for r in summaries})
        for name in names:
            rs=[r for r in summaries if r['spectrum']==a0 and r['arm']==name]; cnt=sum(r['n'] for r in rs)
            agg.append(dict(spectrum=a0,arm=name,n=cnt,exact=sum(r['exact'] for r in rs),joint=sum(r['joint'] for r in rs),mean_rel=sum(r['mean_rel'] for r in rs)/len(rs),mean_res=sum(r['mean_res'] for r in rs)/len(rs),max_probe=max(r['max_probe'] for r in rs),sleep=rs[0]['sleep'],awake=rs[0]['awake'],cost={str(q):rs[0]['sleep']+q*rs[0]['awake'] for q in [1,8,16,64,256]},per_seed={str(s):sum(r['joint'] for r in rs if r['seed']==s)/sum(r['n'] for r in rs if r['seed']==s) for s in SEEDS}))
    primary={r['arm']:r for r in agg if r['spectrum']==.35}; c=primary['N8K2']; base=primary['N1K6']; rate=lambda r:r['joint']/r['n']; kmin={str(n):next((k for k in KS if rate(primary[f'N{n}K{k}'])>=.95),None) for n in NS}
    checks=dict(candidate_floor=rate(c)>=.95,baseline_floor=rate(base)>=.95,noninferiority=rate(c)>=rate(base)-.05,per_seed_floor=min([*c['per_seed'].values(),*base['per_seed'].values()])>=.90,depth_substitution=kmin['8'] is not None and kmin['1'] is not None and kmin['8']<kmin['1'],lifecycle=c['cost']['64']<base['cost']['64'])
    dump('results.json',dict(aggregate=agg,primary_checks=checks,kmin=kmin,provisional_verdict='PASS' if all(checks.values()) else 'FAIL',planned=54*24*64,scored=sum(r['n'] for r in summaries),invalid=0,break_even=(c['sleep']-base['sleep'])/(base['awake']-c['awake'])))
    dump('runtime.json',dict(python=platform.python_version(),numpy=np.__version__,seconds=time.perf_counter()-t,hardware=platform.machine()))
    print('primary',checks,kmin,'scored',sum(r['n'] for r in summaries)); print('primary arms',[(k,round(rate(v)*100,3),v['cost']['64']) for k,v in primary.items()]); print('runtime',time.perf_counter()-t)
if __name__=='__main__':main()

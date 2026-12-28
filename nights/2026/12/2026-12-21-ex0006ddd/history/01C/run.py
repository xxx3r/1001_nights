import os
os.environ['OPENBLAS_NUM_THREADS']='1'
os.environ['OMP_NUM_THREADS']='1'
import numpy as np,sys,subprocess,hashlib,time,json,math
from pathlib import Path
def rng(w,s=0,j=0,p=0):
    return np.random.default_rng(np.random.SeedSequence([w,s,j,p,0]))
def world(w):
    r=rng(w)
    u,t=np.linalg.qr(r.normal(size=(16,16)))
    u=u*np.sign(np.diag(t))
    P=[]
    while len(P)<8:
        a=np.eye(16)[r.permutation(16)]*r.choice([-1,1],(16,1))
        if not any(np.array_equal(a,b) for b in P): P.append(a)
    P=np.array(P)[r.permutation(8)]
    return u,P
clock=time.process_time
def trace(x,A):
    states=[x]
    for _ in range(3):
        x=x+.35*np.tanh(x@A.T)
        states.append(x)
    return np.stack(states,axis=1)
from scipy.optimize import minimize
def panel(w,split,seen):
    out=[]
    for j in range(4):
        r=rng(w,1,j,split)
        n={2:512,3:64,4:256}[split]
        x=np.zeros((n,16))
        x[:n//2]=r.normal(size=(n//2,16))
        for row in x[n//2:]:
            while True:
                row.fill(0)
                row[r.choice(16,4,replace=False)]=2*r.choice([-1,1],4)
                if tuple(row) not in seen[j]:break
            seen[j].add(tuple(row))
        out.append(x)
    return np.array(out)
def step(x,M):return x+.35*np.tanh(x@M)
def rollout(x,M):
    a=step(x,M)
    b=step(a,M)
    return np.stack((a,b,step(b,M)),axis=-2)
def inverse(x,y):
    z=(y-x)/.35
    keep=(abs(z)<1-1e-10).all(1)
    m,_,rank,s=np.linalg.lstsq(x[keep],np.arctanh(z[keep]),rcond=None)
    assert rank==16 and s[0]/s[-1]<1e5
    return m,dict(removed=int(sum(~keep)),rank=int(rank),condition=float(s[0]/s[-1]),peak=float(abs(z).max()))
def objective(M,x,j,y,mid,Q):
    H=M[j]
    path=[x]
    hs=[]
    for _ in range(3):
        h=np.tanh(np.einsum('bi,bij->bj',path[-1],H))
        hs.append(h)
        path.append(path[-1]+.35*h)
    diff=path[-1]-y
    loss=np.mean(diff**2)
    g=2*diff/diff.size
    dm=np.zeros_like(M)
    for k in (2,1,0):
        if k<2 and mid is not None:
            e=path[k+1]-mid[:,k]
            if Q is not None:e=e@Q
            loss+=.5*np.mean(e*e)
            g=g+(e@Q.T if Q is not None else e)/e.size
        v=.35*g*(1-hs[k]**2)
        dm+=np.einsum('bi,bj,bk->ijk',np.eye(4)[j],path[k],v)
        g=g+np.einsum('bj,bij->bi',v,H)
    return loss,dm
def adam(w,a,X,Y,mid):
    x=X.reshape(-1,16)
    y=Y.reshape(-1,16)
    ids=np.repeat(np.arange(4),512)
    Q=None
    if mid is not None:mid=mid.reshape(-1,2,16)
    if a=='E':Q=np.linalg.eigh(np.cov(mid.reshape(-1,16).T))[1][:,-12:]
    M=np.zeros((4,16,16))
    b=np.zeros_like(M)
    c=np.zeros_like(M)
    r=rng(w,9,0,2)
    it=0
    for _ in range(16):
        for ix in r.permutation(len(x)).reshape(-1,64):
            it+=1
            loss,g=objective(M,x[ix],ids[ix],y[ix],None if mid is None else mid[ix],Q)
            b=.9*b+.1*g
            c=.999*c+.001*g*g
            M-=(.01 if a=='G' else .001)*(b/(1-.9**it))/(np.sqrt(c/(1-.999**it))+1e-8)
    return M,Q
def direct(v,x,y):
    M=v.reshape(16,16)
    states=[x]
    h=[]
    for _ in range(3):
        h.append(np.tanh(states[-1]@M))
        states.append(states[-1]+.35*h[-1])
    g=states[-1]-y
    loss=.5*np.mean(g*g)
    dm=np.zeros_like(M)
    for k in (2,1,0):
        r=.35*g*(1-h[k]**2)
        dm+=states[k].T@r
        g=g+r@M.T
    return loss,dm.ravel()/x.size
def multi(v,x,y,dual,rho,details=False):
    M=v[:256].reshape(16,16)
    a,b=16*v[256:].reshape(2,*x.shape)
    h,i,j=[np.tanh(t@M) for t in (x,a,b)]
    r=np.stack([x+.35*h-a,a+.35*i-b])
    e=b+.35*j-y
    if details:return r,e
    val=(.5*np.sum(e**2)+np.sum(dual*r+.5*rho*r*r))/x.size
    u,w=dual+rho*r
    p,q,t=[.35*z*(1-m*m) for z,m in [(u,h),(w,i),(e,j)]]
    dm=x.T@p+a.T@q+b.T@t
    da=w+q@M.T-u
    db=e+t@M.T-w
    return val,np.concatenate([dm.ravel(),16*da.ravel(),16*db.ravel()])/x.size
def solve(a,x,y):
    v=np.zeros(256)
    log=[]
    dual=np.zeros((2,*x.shape))
    if a=='D':v=np.concatenate((v,(((2*x+y)/3)/16).ravel(),(((x+2*y)/3)/16).ravel()))
    for rho in ([1,4,16,64] if a=='D' else [0]):
        result=minimize(multi if rho else direct,v,args=(x,y,dual,rho) if rho else (x,y),method='L-BFGS-B',jac=True,options={'maxiter':25 if rho else 100,'ftol':1e-14,'gtol':1e-10})
        v=result.x
        rec=dict(it=result.nit,calls=result.nfev,status=result.message,objective=result.fun)
        if rho:
            r,e=multi(v,x,y,dual,rho,True)
            dual+=rho*r
            rec.update(continuity=np.sqrt(np.mean(r*r)),relaxed=np.sqrt(np.mean(e*e)),executed=np.sqrt(np.mean((rollout(x,v[:256].reshape(16,16))[:,-1]-y)**2)))
        log.append(rec)
    return v[:256].reshape(16,16),log,v[256:]
from verify import verify
def gradients(w,X,Y):
    r=rng(w,12)
    x=X[:,:8].reshape(-1,16)
    y=Y[:,:8].reshape(-1,3,16)
    j=np.repeat(np.arange(4),8)
    def check(fun,shape):
        p=r.normal(size=shape)*.1
        d=r.normal(size=shape)*.01
        err=abs((fun(p+1e-5*d)[0]-fun(p-1e-5*d)[0])/2e-5-np.sum(d*fun(p)[1]))
        assert err<1e-6
        return err
    dual=r.normal(size=(2,*x.shape))
    errors=[check(lambda v:direct(v,x,y[:,-1]),256),check(lambda v:multi(v,x,y[:,-1],dual,4),256+2*x.size)]
    for mid,Q in [(None,None),(y[:,:2],None),(y[:,:2],np.eye(16)[:,:12])]:
        errors.append(check(lambda v:objective(v,x,j,y[:,-1],mid,Q),(4,16,16)))
    return errors
def experiment(w):
    dev=w<8000
    U,P=world(w)
    M=(U.T@P[:4]@U).transpose(0,2,1)
    seen=[set() for _ in range(4)]
    X=panel(w,2,seen)
    start=clock()
    first=step(X,M)
    cost1=clock()-start
    start=clock()
    Y=rollout(X,M)
    cost3=clock()-start
    f=dict(U=U,P=P,x=X,tr=Y)
    if dev:f['grad']=gradients(w,X,Y)
    rows={}
    for a in 'ABCDEFG':
        start=clock()
        logs=[]
        if a=='A':
            pairs=[inverse(x,y) for x,y in zip(X,first)]
            m=np.stack([p[0] for p in pairs])
            logs=[p[1] for p in pairs]
        elif a in 'DF':
            pairs=[solve(a,x,y) for x,y in zip(X,Y[:,:,-1])]
            m=np.stack([p[0] for p in pairs])
            logs=[p[1] for p in pairs]
            if a=='D':f['shoot']=np.stack([p[2] for p in pairs])
        else:
            m,Q=adam(w,a,X,Y[:,:,-1],Y[:,:,:2] if a in 'CE' else None)
            if a=='E':f['Q']=Q
        rows[a]=dict(fit=clock()-start,labels=cost1 if a=='A' else cost3,log=logs)
        assert np.isfinite(m).all()
        f[a]=m
    test=panel(w,3 if dev else 4,seen)
    truth=rollout(test,M)
    f.update(test=test,true=truth)
    for a,r in rows.items():
        m=f[a]
        pred=rollout(test,m)
        f[a+'pred']=pred
        err=np.linalg.norm(pred-truth,axis=-1)/np.maximum(1,np.linalg.norm(truth,axis=-1))
        hit=err[:,:,-1]<=.15
        f[a+'hits']=hit.sum(1)
        q=test[:,::test.shape[1]//16]
        start=clock()
        for _ in range(20):rollout(q,m)
        r.update(q64=(clock()-start)/20,hits=int(hit.sum()),rules=hit.sum(1).tolist(),families=hit.reshape(4,2,-1).sum((0,2)).tolist(),steps=(err<=.15).sum((0,1)).tolist(),median=np.median(err,axis=(0,1)).tolist(),max_abs=float(abs(pred-truth).max()),matrix=(np.linalg.norm(m-M,axis=(1,2))/4).tolist(),invalid=int((~np.isfinite(err)).sum()))
        if a=='A':assert max(r['matrix'])<=1e-8 and r['max_abs']<=1e-8
    np.savez(f'{w}.npz',**f)
    checks=verify(w)
    for a,r in rows.items():
        r['check']=checks[a]
        r['total']=r['labels']+r['fit']+r['q64']+r['check']
    Path(f'{w}.json').write_text(json.dumps(rows,indent=2))
    print(w,[r['hits'] for r in rows.values()],[round(max(r['matrix']),6) for r in rows.values()],flush=True)
if __name__=='__main__':
    for w in [7101,7102]:experiment(w)
    print('Development PASS',flush=True)
    for w in range(8101,8109):experiment(w)

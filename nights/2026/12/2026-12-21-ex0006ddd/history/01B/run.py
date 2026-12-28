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
def panel(w,u,P,split):
    out=[]
    for j,p in enumerate(P[:4]):
        r=rng(w,1,0,split) if j==0 else rng(w,1,j,split)
        n={2:512,3:64,4:256}[split]
        x=np.zeros((n,16))
        x[:n//2]=r.normal(size=(n//2,16))
        for row in x[n//2:]:row[r.choice(16,4,replace=False)]=2*r.choice([-1,1],4)
        out.append(trace(x,u.T@p@u))
    return np.array(out)
def init(w,a):
    if a=='G':return [np.zeros((4,16,16))]
    z=[]
    for i in range(3 if a=='C' else 1):
        r=rng(w,1,i,6)
        for n,m in [(20,128),(128,128),(128,16)]:
            z.extend([r.uniform(-1,1,(n,m))*math.sqrt(6/(n+m)),np.zeros(m)])
    return z
def model(a,z,x,j,targets=None,Q=None):
    if a=='F':return np.einsum('bi,bij->bj',x,z[0][j])[:,None,:]
    q=np.eye(4)[j]
    qq=np.vstack([q,q])
    path=[]
    cache=[]
    for k in range(1 if a=='A' else 3):
        if a=='G':
            h=np.tanh(np.einsum('bi,bij->bj',x,z[0][j]))
            cache.append((x,h))
            x=x+.35*h
        else:
            off=6*k if a=='C' else 0
            W,b,V,c,T,d=z[off:off+6]
            xx=np.vstack((x,x*0))
            raw=np.tanh(xx@W[:16]+b)
            gain=qq@W[16:]
            h=raw*gain
            t=np.tanh(h@V+c)
            pos,neg=np.split(t@T+d,2)
            cache.append((off,xx,raw,gain,h,t))
            x=x+(pos-neg)
        path.append(x)
    if targets is None:return np.stack(path,axis=1)
    diff=x-targets[:,-1]
    loss=np.mean(diff**2)
    g=2*diff/diff.size
    grads=[np.zeros_like(v) for v in z]
    for k in reversed(range(len(path))):
        if k<2 and a in 'DE':
            err=path[k]-targets[:,k]
            if a=='E':err=err@Q
            loss+=.5*np.mean(err**2)
            g=g+(err@Q.T if a=='E' else err)/err.size
        if a=='G':
            inp,h=cache[k]
            v=g*.35*(1-h*h)
            grads[0]+=np.einsum('bi,bj,bk->ijk',q,inp,v)
            g=g+np.einsum('bj,bij->bi',v,z[0][j])
        else:
            off,xx,raw,gain,h,t=cache[k]
            W,b,V,c,T,d=z[off:off+6]
            u=np.vstack([g,-g])
            v=(u@T.T)*(1-t*t)
            l=v@V.T
            r=l*gain*(1-raw*raw)
            for i,dw in enumerate([np.vstack((xx.T@r,qq.T@(l*raw))),r.sum(0),h.T@v,v.sum(0),t.T@u,u.sum(0)]):
                grads[off+i]+=dw
            if k:g=g+r[:len(g)]@W[:16].T
    return loss,grads
def fit(w,a,x,j,y,dev):
    if a=='F':return [np.stack([np.linalg.lstsq(x[j==i],y[j==i,-1],rcond=None)[0] for i in range(4)])],None,None
    Q=None
    if a=='E':
        h=y[:,:2].reshape(-1,16)
        Q=np.linalg.eigh(np.cov(h.T))[1][:,-12:]
    z=init(w,a)
    ge=None
    if dev:
        d=[rng(w,7,i,6).normal(size=t.shape)*.01 for i,t in enumerate(z)]
        args=x[::32],j[::32],y[::32],Q
        def fun(h):return model(a,[t+h*v for t,v in zip(z,d)],*args)
        ge=abs((fun(1e-5)[0]-fun(-1e-5)[0])/2e-5-sum((p*v).sum() for p,v in zip(fun(0)[1],d)))
        assert ge<1e-6
    m=[np.zeros_like(t) for t in z]
    v=[t.copy() for t in m]
    r=rng(w,9,0,2)
    step=0
    for _ in range(16):
        for ix in r.permutation(len(x)).reshape(-1,64):
            step+=1
            loss,gs=model(a,z,x[ix],j[ix],y[ix],Q)
            for p,b,c,g in zip(z,m,v,gs):
                b*=.9
                b+=.1*g
                c*=.999
                c+=.001*g*g
                p-=.001*(b/(1-.9**step))/(np.sqrt(c/(1-.999**step))+1e-8)
    return z,Q,ge
from verify import verify
def score(p,y):
    err=(np.linalg.norm(p-y,axis=1)/np.maximum(1,np.linalg.norm(y,axis=1))).reshape(4,-1)
    return dict(hits=int((err<=.15).sum()),rule=(err<=.15).sum(1).tolist(),family=(err.reshape(4,2,-1)<=.15).sum((0,2)).tolist(),median=float(np.median(err)),invalid=int((~np.isfinite(err)).sum()))
def experiment(w):
    dev=w<6000
    U,P=world(w)
    start=clock()
    tr=panel(w,U,P,2)
    labels=clock()-start
    test=panel(w,U,P,3 if dev else 4)
    f=dict(U=U,P=P,train=tr,test=test)
    rows={}
    t=tr.reshape(-1,4,16)
    j=np.repeat(np.arange(4),512)
    e=test.reshape(-1,4,16)
    ids=np.repeat(np.arange(4),test.shape[1])
    for a in 'ABCDEFG':
        y=t[:,1:] if a in 'DE' else t[:,3:]
        start=clock()
        z,Q,ge=fit(w,a,t[:,0],j,y,dev)
        cpu=clock()-start
        if Q is not None:f['projection']=Q
        pred=model(a,z,e[:,0],ids)
        assert not np.any(model(a,z,np.zeros((4,16)),np.arange(4)))
        row=score(pred[:,-1],e[:,3])
        assert not row['invalid']
        take=np.arange(64)*(len(e)//64)
        args=(a,z,e[take,0],ids[take])
        tick=clock()
        for _ in range(20):model(*args)
        q64=(clock()-tick)/20
        for k,v in enumerate(z):f[a+str(k)]=v
        f[a+'pred']=pred.reshape(4,-1,pred.shape[1],16)
        f[a+'hits']=row['rule']
        rows[a]=dict(test=row,train=score(model(a,z,t[:,0],j)[:,-1],t[:,3]),steps=[score(pred[:,k],e[:,k+1]) for k in range(2)] if pred.shape[1]==3 else [],parameters=sum(v.size for v in z),grad=ge,fit=cpu,labels=labels,q64=q64)
    np.savez(f'{w}.npz',**f)
    checks=verify(w)
    for a,r in rows.items():
        r['check']=checks[a]
        r['total']=r['labels']+r['fit']+r['q64']+r['check']
    Path(f'{w}.json').write_text(json.dumps(rows,indent=2))
    print(w,[r['test']['hits'] for r in rows.values()],flush=True)
    if dev:
        for a in 'AF':assert rows[a]['test']['hits']>=score(e[:,0],e[:,3])['hits']+13
if __name__=='__main__':
    for w in (5101,5102):experiment(w)
    print('Development PASS',flush=True)
    for w in range(6101,6109):experiment(w)

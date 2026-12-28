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
def init(w):
    r=rng(w,1,0,6)
    U=np.linalg.qr(r.normal(size=(16,16)))[0]
    def mat(a,b):return r.uniform(-1,1,(a,b))*np.sqrt(6/(a+b))
    return [U,U.T.copy(),mat(16,96),mat(4,96),mat(96,16)]
def block(a,z,q,W,G,V):
    if a in 'ACF':
        h=np.tanh(z@W+q@G)
        return z+h@V,(h,None,h)
    h=np.tanh(z@W)
    g=q@G
    return z+(h*g)@V,(h,g,h*g)
def net(a,p,x,q,y=None,tgt=None,rc=1):
    U,L,W,G,V=p
    path=[x@U]
    parts=[]
    for _ in range(3):
        z,part=block(a,path[-1],q,W,G,V)
        path.append(z)
        parts.append(part)
    Z=np.stack(path[1:],axis=1)
    out=Z@L
    if y is None:return out,Z
    err=out[:,-1]-y[:,-1]
    diff=path[0]@L-x
    ort=U.T@U-np.eye(16)
    loss=np.mean(err**2)+rc*np.mean(diff**2)+.01*np.sum(ort**2)/16
    dy=np.zeros_like(out)
    dy[:,-1]=2*err/err.size
    aux=np.zeros_like(Z)
    if a in 'CDS':
        e=Z-tgt
        loss+=np.mean(e*e)
        aux=2*e/e.size
    if a in 'EF':
        e=out[:,:2]-y[:,:2]
        loss+=np.mean(e*e)
        dy[:,:2]=2*e/e.size
    dr=rc*2*diff/diff.size
    dl=path[0].T@dr+Z.reshape(-1,16).T@dy.reshape(-1,16)
    aux+=dy@L.T
    dw,dg,dv=[np.zeros_like(t) for t in p[2:]]
    r=0
    for k in (2,1,0):
        r=aux[:,k]+r
        h,g,t=parts[k]
        dv+=t.T@r
        l=r@V.T
        v=(l if g is None else l*g)*(1-h*h)
        dg+=q.T@(v if g is None else l*h)
        dw+=path[k].T@v
        r=r+v@W.T
    return loss,[x.T@(r+dr@L.T)+.04/16*U@ort,dl,dw,dg,dv]
def tie(m,p):
    if m=='I':p[1]=np.linalg.inv(p[0])
    if m=='O':p[1]=p[0].T.copy()
    return p
def derivative(m,p,g):
    if m=='I':g[0]-=p[1].T@g[1]@p[1].T
    if m=='O':g[0]+=g[1].T
    if m in 'IOP':g[1].fill(0)
    if m=='P':g[0].fill(0)
    return g
def fit(w,code,lr,x,q,y,dev):
    a,meth=code
    rc=int(meth=='H')
    p=init(w)
    if meth=='P':
        p=[np.eye(16),np.eye(16),p[0]@p[2],p[3],p[4]@p[1]]
    tie(meth,p)
    baseline=net(a,init(w),x[:64],q[:64])[0]
    assert np.max(abs(net(a,p,x[:64],q[:64])[0]-baseline))<1e-8
    grad=None
    if dev:
        d=[rng(w,7,i,6).normal(size=t.shape)*.01 for i,t in enumerate(p)]
        args=(x[::32],q[::32],y[::32],y[::32]@p[0])
        if meth=='P':d[0]*=0;d[1]*=0
        def fn(h):
            st=tie(meth,[u+h*v for u,v in zip(p,d)])
            val,g=net(a,st,*args,rc=rc)
            return val,derivative(meth,st,g)
        grad=abs((fn(1e-5)[0]-fn(-1e-5)[0])/2e-5-sum(np.sum(g*v) for g,v in zip(fn(0)[1],d)))
        assert grad<1e-6
    b=[np.zeros_like(t) for t in p]
    c=[t.copy() for t in b]
    r=rng(w,9,0,2)
    it=0
    for _ in range(16):
        for ix in r.permutation(len(x)).reshape(-1,64):
            it+=1
            t=y[ix]
            target=t@p[0] if a in 'CDS' else None
            if a=='S':target=np.roll(target,1,axis=0)
            _,gr=net(a,p,x[ix],q[ix],t,target,rc)
            derivative(meth,p,gr)
            for u,m,v,g in zip(p,b,c,gr):
                m*=.9
                m+=.1*g
                v*=.999
                v+=.001*g*g
                u-=lr*(m/(1-.9**it))/(np.sqrt(v/(1-.999**it))+1e-8)
            if meth=='O':
                left,_,right=np.linalg.svd(p[0])
                p[0]=left@right
            tie(meth,p)
    return p,grad
def health(z):
    s=np.linalg.eigvalsh(np.cov(z.T)).clip(1e-16)
    p=s/s.sum()
    return [float(np.exp(-p@np.log(p))),float(s.mean())]
def score(out,y):
    d=np.linalg.norm(out-y,axis=-1)/np.maximum(1,np.linalg.norm(y,axis=-1))
    hit=d<=.15
    return dict(hits=int(hit[:,-1].sum()),steps=hit.sum(0).tolist(),rules=hit[:,-1].reshape(4,-1).sum(1).tolist(),families=hit[:,-1].reshape(4,2,-1).sum((0,2)).tolist(),invalid=int((~np.isfinite(d)).sum()),median=np.median(d,axis=0).tolist())
from verify import check
arms=[a+m for a in 'BDE' for m in 'HNIOP']+['SI']
rates=[.003,.01]
def run(w,choice=None):
    dev=choice is None
    u,P=world(w)
    M=(u.T@P[:4]@u).transpose(0,2,1)
    seen=[set() for _ in range(4)]
    X=panel(w,2,seen)
    tick=clock()
    Y=rollout(X,M)
    cost=clock()-tick
    x=X.reshape(-1,16)
    y=Y.reshape(-1,3,16)
    q=np.eye(4).repeat(512,axis=0)
    f=dict(u=u,P=P,X=X,Y=Y)
    rows={}
    models={}
    tick=clock()
    ref=np.stack([np.linalg.lstsq(t,np.arctanh((v[:,0]-t)/.35),rcond=None)[0] for t,v in zip(X,Y)])
    rows['R']=dict(fit=clock()-tick,labels=cost)
    f['M']=ref
    for a in arms:
        for i in (range(2) if dev else [choice[a]]):
            name=a+str(i)
            tick=clock()
            p,ge=fit(w,a,rates[i],x,q,y if a[0]!='B' else y[:,-1:],dev)
            rows[name]=dict(fit=clock()-tick,labels=cost,grad=ge)
            models[name]=p
            for k,v in enumerate(p):f[name+str(k)]=v
    test=panel(w,3 if dev else 4,seen)
    truth=rollout(test,M)
    f.update(test=test,truth=truth)
    t=test.reshape(-1,16)
    zq=np.eye(4).repeat(test.shape[1],axis=0)
    for name,r in rows.items():
        if name=='R':
            pred=rollout(test,ref).reshape(-1,3,16)
            subset=test[:,::test.shape[1]//16]
            batch=lambda:rollout(subset,ref)
        else:
            p=models[name]
            pred,z=net(name[0],p,t,zq)
            assert not np.any(net(name[0],p,t[:4]*0,zq[:4])[0])
            if name[1] in 'IOP':assert np.max(abs(p[0]@p[1]-np.eye(16)))<1e-8
            inv=z@np.linalg.inv(p[0])
            r.update(canonical=score(inv,truth.reshape(-1,3,16)),condition=np.linalg.cond(p[0]),roundtrip=np.linalg.norm(p[0]@p[1]-np.eye(16))/4)
            f[name+'swap']=np.array(r['canonical']['rules'])
            f[name+'z']=z.reshape(4,-1,3,16)
            r.update(encoder=health(t@p[0]),latent=health(z[:,-1]),train=score(net(name[0],p,x,q)[0],y))
            take=np.arange(64)*(len(t)//64)
            sub=t[take],zq[take]
            batch=lambda:net(name[0],p,*sub)
            tf=[]
            for k in range(3):
                inp=t if k==0 else truth[:,:,k-1].reshape(-1,16)
                tf.append(block(name[0],inp@p[0],zq,*p[2:])[0]@p[1])
            r['teacher_forced']=score(np.stack(tf,1),truth.reshape(-1,3,16))
        start=clock()
        for _ in range(20):batch()
        r['q64']=(clock()-start)/20
        r.update(score(pred,truth.reshape(-1,3,16)))
        f[name+'pred']=pred.reshape(4,-1,3,16)
        f[name+'hits']=np.array(r['rules'])
    assert rows['R']['hits']==len(t)
    np.savez(f'{w}.npz',**f)
    for name,v in check(w).items():
        r=rows[name]
        r['check']=v
        r['total']=r['fit']+r['labels']+v+r['q64']
    Path(f'{w}.json').write_text(json.dumps(rows,indent=2))
    print(w,{k:r['hits'] for k,r in rows.items()},flush=True)
    return rows
if __name__=='__main__':
    dev=[run(w) for w in (11101,11102)]
    def key(a,i):
        h=[r[a+str(i)]['hits'] for r in dev]
        return min(h),sum(h),-i
    pick={a:max(range(2),key=lambda i:key(a,i)) for a in arms}
    Path('selection.json').write_text(json.dumps(pick))
    print('selected',pick,flush=True)
    for w in range(12101,12109):run(w,pick)

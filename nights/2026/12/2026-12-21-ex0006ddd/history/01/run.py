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
def teacher(x,A):
    for _ in range(3): x=x+.35*np.tanh(x@A.T)
    return x
def panel(w,u,P,split):
    groups=[]
    for j,p in enumerate(P[:4]):
        r=rng(w,1+j//4,j,split)
        n={2:512,3:64,4:256}[split]
        x=np.zeros((n,16))
        x[:n//2]=r.normal(size=(n//2,16))
        for row in x[n//2:]:row[r.choice(16,4,replace=False)]=2*r.choice([-1,1],4)
        y=teacher(x,u.T@p@u)
        groups.append(np.c_[x,y,np.full(n,j)])
    return np.array(groups)
clock=time.process_time
def init(w,a):
    r=rng(w,1,0,6)
    def mat(n,m):return r.uniform(-1,1,(n,m))*math.sqrt(6/(n+m))
    if a in ['C','Ct']:return [mat(16,12),mat(4,12),mat(12,16)]
    if a=='D':return [mat(4,4),mat(4,256)]
    return sum(([mat(272 if a=='Pad' else 16 if a=='E' else 20,128),np.zeros(128),mat(128,128),np.zeros(128),mat(128,16),np.zeros(16)] for _ in range(4 if a=='E' else 1)),[])
def features(x):return np.c_[x,np.tanh(x),np.tanh(2*x)]
def net(a,z,x,j,y=None):
    if a in ['E','F','R','T']:
        out=np.empty_like(x)
        for i in range(4):
            mask=j==i
            if a=='E':out[mask]=net('single',z[i*6:i*6+6],x[mask],j[mask])
            elif a=='T':out[mask]=teacher(x[mask],z[i])
            else:out[mask]=(features(x[mask]) if a=='R' else x[mask])@z[i]
        return out
    q=np.eye(256 if a=='Pad' else 4)[j]
    if a=='D':
        L,H=z
        m=((q@L)@H).reshape(-1,16,16)
        pred=x+np.einsum('bi,bij->bj',x,m)
        if y is None:return pred
        g=np.einsum('bi,bj->bij',x,2*(pred-y)/y.size).reshape(-1,256)
        return [q.T@(g@H.T),(q@L).T@g]
    if a in ['C','Ct']:
        W,G,T=z
        h=x@W
        if a=='Ct':h=np.tanh(h)
        gain=q@G
        pred=x+(h*gain)@T
        if y is None:return pred
        e=2*(pred-y)/y.size
        v=e@T.T
        return [x.T@(v*gain*((1-h*h) if a=='Ct' else 1)),q.T@(v*h),(h*gain).T@e]
    W,b,V,c,T,d=z
    xx=np.vstack((x,x*0))
    qq=np.vstack((q,q))
    if a=='B':
        raw=np.tanh(xx@W[:16]+b)
        gain=qq@W[16:]
        h=raw*gain
    else:
        inp=xx if a=='single' else np.c_[xx,qq]
        h=np.tanh(inp@W+b)
    k=np.tanh(h@V+c)
    pos,neg=np.split(k@T+d,2)
    pred=x+(pos-neg)
    if y is None:return pred
    e=2*(pred-y)/y.size
    g=np.vstack((e,-e))
    v=(g@T.T)*(1-k*k)
    l=v@V.T
    if a=='B':
        t=l*gain*(1-raw*raw)
        dw=np.vstack((xx.T@t,qq.T@(l*raw)))
    else:
        t=l*(1-h*h)
        dw=inp.T@t
    return [dw,t.sum(0),h.T@v,v.sum(0),k.T@g,g.sum(0)]
def train(w,a,tr):
    if a=='F':return [np.linalg.lstsq(t[:,:16],t[:,16:32],rcond=None)[0] for t in tr]
    if a=='R':
        return [np.linalg.solve(x.T@x+.001*np.eye(48),x.T@t[:,16:32]) for t in tr for x in [features(t[:,:16])]]
    z=init(w,a)
    for i in range(4 if a=='E' else 1):
        p=z[i*6:i*6+6] if a=='E' else z
        data=tr[i] if a=='E' else tr.reshape(-1,33)
        r=rng(w,9,i,2)
        m=[np.zeros_like(x) for x in p]
        v=[x.copy() for x in m]
        step=0
        for _ in range(16):
            for indices in r.permutation(len(data)).reshape(-1,64):
                step+=1
                t=data[indices]
                grads=net('single' if a=='E' else a,p,t[:,:16],t[:,32].astype(int),t[:,16:32])
                for param,b,c,g in zip(p,m,v,grads):
                    b*=.9
                    b+=.1*g
                    c*=.999
                    c+=.001*g*g
                    param-=.001*(b/(1-.9**step))/(np.sqrt(c/(1-.999**step))+1e-8)
    return z
def score(y,p):
    d=np.linalg.norm(y-p,axis=1)/np.maximum(1,np.linalg.norm(y,axis=1))
    d=d.reshape(4,-1)
    return dict(hits=int((d<=.15).sum()),rule=(d<=.15).sum(1).tolist(),family=(d.reshape(4,2,-1)<=.15).sum((0,2)).tolist(),median=np.median(d,axis=1).tolist(),invalid=int((~np.isfinite(d)).sum()))
from verify import verify
def experiment(w,dev):
    u,P=world(w)
    tick=clock()
    tr=panel(w,u,P,2)
    cost=clock()-tick
    te=panel(w,u,P,3 if dev else 4)
    f=dict(u=u,P=P,tr=tr,test=te)
    rows={}
    xt=te.reshape(-1,33)
    x,y,j=xt[:,:16],xt[:,16:32],xt[:,32].astype(int)
    data=tr.reshape(-1,33)
    for a in 'A B Pad C Ct D E F R T'.split():
        ge=None
        if dev and a not in ['F','R','T']:
            z=init(w,a)
            k='single' if a=='E' else a
            if a=='E':z=z[:6]
            d=[rng(w,7,i,6).normal(size=t.shape)*.01 for i,t in enumerate(z)]
            args=(x[::8],j[::8])
            def loss(h):return np.mean((net(k,[t+h*v for t,v in zip(z,d)],*args)-y[::8])**2)
            ge=abs((loss(1e-5)-loss(-1e-5))/2e-5-sum((g*v).sum() for g,v in zip(net(k,z,*args,y[::8]),d)))
            assert ge<1e-6
        tick=clock()
        z=[u.T@p@u for p in P[:4]] if a=='T' else train(w,a,tr)
        fit=clock()-tick
        pred=net(a,z,x,j)
        out=score(y,pred)
        assert not out['invalid']
        assert not np.any(net(a,z,x*0,j))
        trainrow=score(data[:,16:32],net(a,z,data[:,:16],data[:,32].astype(int)))
        swap=score(y,net(a,z,x,(j+1)%4))
        h=np.tile(np.eye(16),(4,1))*1e-5
        ids=np.repeat(np.arange(4),16)
        jac=((net(a,z,h,ids)-net(a,z,-h,ids))/2e-5).reshape(4,16,16)
        variation=np.linalg.norm(jac-np.roll(jac,1,axis=0),axis=(1,2)).mean()
        take=np.arange(64)*(len(x)//64)
        q=x[take],j[take]
        tick=clock()
        for _ in range(20):net(a,z,*q)
        batch=(clock()-tick)/20
        for i,t in enumerate(z):f[a+str(i)]=t
        f[a+'out']=pred.reshape(4,-1,16)
        f[a+'hits']=out['hits']
        rows[a]=dict(test=out,train=trainrow,swap=swap['hits'],jac=variation,grad=ge,fit=fit,q64=batch,parameters=sum(t.size for t in z),labels=cost if a!='T' else 0)
    np.savez(f'{w}.npz',**f)
    times=verify(w)
    for a,r in rows.items():
        r['check']=times[a]
        r['total']=r['labels']+r['fit']+times[a]+r['q64']
    Path(f'{w}.json').write_text(json.dumps(rows,indent=2))
    print(w,{a:r['test']['hits'] for a,r in rows.items()},flush=True)
    if dev:
        assert rows['T']['test']['hits']==256
        assert max(r['test']['hits'] for a,r in rows.items() if a!='T')>=score(y,x)['hits']+13
        assert rows['A']['parameters']==rows['B']['parameters']==21264
if __name__=='__main__':
    for w in [3101,3102]:experiment(w,True)
    print('Development PASS',flush=True)
    for w in range(4101,4109):experiment(w,False)

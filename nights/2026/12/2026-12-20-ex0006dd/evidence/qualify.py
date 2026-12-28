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
    for j,p in enumerate(P):
        r=rng(w,1+j//4,j,split)
        n={2:512,3:64}[split]
        x=np.zeros((n,16))
        x[:n//2]=r.normal(size=(n//2,16))
        for row in x[n//2:]:row[r.choice(16,4,replace=False)]=2*r.choice([-1,1],4)
        y=teacher(x,u.T@p@u)
        groups.append(np.c_[x,y,np.full(n,j)])
    return np.array(groups)
def init(w):
    r=rng(w,1,0,6)
    z=[]
    for a,b in [(272,128),(128,128),(128,16)]:
        v=math.sqrt(6/(a+b))
        z.extend([r.uniform(-v,v,(a,b)),np.zeros(b)])
    return z
def forward(z,data,grad=False):
    W,b,V,c,T,d=z
    x=data[:,:16]
    ctx=np.eye(256)[data[:,32].astype(int)]
    a=np.c_[x,ctx]
    a=np.concatenate([a,np.c_[np.zeros_like(x),ctx]])
    h=np.tanh(a@W+b)
    k=np.tanh(h@V+c)
    pos,neg=np.split(k@T+d,2)
    pred=x+(pos-neg)
    if not grad:return pred
    e=(pred-data[:,16:32])*2/pred.size
    g=np.concatenate([e,-e])
    v=(g@T.T)*(1-k*k)
    q=(v@V.T)*(1-h*h)
    return [a.T@q,q.sum(0),h.T@v,v.sum(0),k.T@g,g.sum(0)]
def train(w,s,z,tr):
    r=rng(w,s,0,2)
    def cycle(a,n):
        while True:
            for b in r.permutation(len(a)).reshape(-1,n):yield a[b]
    stream=cycle(tr[:4].reshape(-1,33),64) if s==1 else None
    if s==2:
        old=np.vstack([tr[j,rng(w,s,j,5).choice(512,32,replace=False)] for j in range(4)])
        replay=cycle(old,16)
        fresh=tr[4:].reshape(-1,33)
        def indices():
            while True:yield from r.permutation(2048)
        it=indices()
    m=[np.zeros_like(a) for a in z]
    v=[a.copy() for a in m]
    for i in range(1,513):
        batch=next(stream) if s==1 else np.vstack([fresh[[next(it) for _ in range(48)]],next(replay)])
        for a,b,c,g in zip(z,m,v,forward(z,batch,True)):
            b*=.9
            b+=.1*g
            c*=.999
            c+=.001*g*g
            a-=.001*(b/(1-.9**i))/(np.sqrt(c/(1-.999**i))+1e-8)
def save(path,z):
    with open(path,'wb') as f:np.savez(f,*z)
def load(path):
    with np.load(path) as f:return [f['arr_'+str(i)] for i in range(6)]
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def fit(w,s):
    data=np.load(f'{w}-data.npz')
    z=load(f'{w}-{s-1}.npz')
    train(w,s,z,data['tr'])
    save(f'{w}-{s}.npz',z)
def evaluate(w,s):
    z=load(f'{w}-{s}.npz')
    data=np.load(f'{w}-queries.npy')[:4*s].reshape(-1,33)
    np.save(f'{w}-{s}-pred.npy',forward(z,data))
def main(w):
    u,P=world(w)
    tr,val=[panel(w,u,P,t) for t in (2,3)]
    np.savez(f'{w}-data.npz',u=u,P=P,tr=tr,val=val)
    query=val.copy()
    query[:,:,16:32]=0
    np.save(f'{w}-queries.npy',query)
    z0=init(w)
    save(f'{w}-0.npz',z0)
    # directional derivative of mean squared error
    a=tr[0,:16]
    direction=[rng(w,0,j,6).normal(size=b.shape)*.01 for j,b in enumerate(z0)]
    def loss(h):return np.mean((forward([b+h*d for b,d in zip(z0,direction)],a)-a[:,16:32])**2)
    err=abs((loss(1e-5)-loss(-1e-5))/2e-5-sum((d*g).sum() for d,g in zip(direction,forward(z0,a,True))))
    assert err<1e-7
    rows=[]
    for s in [1,2]:
        procs=[]
        for cmd in ('fit','evaluate'):
            p=subprocess.Popen([sys.executable,__file__,cmd,str(w),str(s)])
            procs.append(p.pid)
            assert p.wait()==0
        path=f'{w}-{s}.npz'
        parent=f'{w}-{s-1}.npz'
        z=load(path)
        data=val[:4*s].reshape(-1,33)
        pred=np.load(f'{w}-{s}-pred.npy')
        assert np.array_equal(pred,forward(z,data))
        assert np.array_equal(pred,forward(z,data[::-1])[::-1])
        zero=data.copy()
        zero[:,:16]=0
        assert not np.any(forward(z,zero))
        active=Path('shadow')
        tmp=Path('staging')
        active.write_bytes(Path(parent).read_bytes())
        tmp.write_bytes(Path(path).read_bytes()[:128])
        assert digest(active)==digest(parent)
        tmp.write_bytes(Path(path).read_bytes())
        tmp.replace(active)
        assert np.array_equal(forward(load(active),data),pred)
        tmp.write_bytes(Path(parent).read_bytes())
        tmp.replace(active)
        assert digest(active)==digest(parent) and np.array_equal(forward(load(active),data),forward(load(parent),data))
        active.unlink()
        def score(y):
            target=data[:,16:32]
            e=np.linalg.norm(y-target,axis=1)/np.maximum(1,np.linalg.norm(target,axis=1))
            return dict(hits=int((e<=.15).sum()),total=len(e),median=float(np.median(e)),per_rule=(e<=.15).reshape(-1,64).sum(1).tolist(),families=(e<=.15).reshape(-1,2,32).sum((0,2)).tolist())
        rows.append(dict(world=w,stage=s,pids=procs,gradient_error=err,initial=score(forward(z0,data)),trained=score(pred),reset_rollback_zero=True,checkpoint=digest(path)))
    return rows
if __name__=='__main__':
    if len(sys.argv)>1:globals()[sys.argv[1]](*map(int,sys.argv[2:]))
    else:
        start=time.monotonic()
        rows=main(701)+main(702)
        print(json.dumps(dict(seconds=time.monotonic()-start,rows=rows)))

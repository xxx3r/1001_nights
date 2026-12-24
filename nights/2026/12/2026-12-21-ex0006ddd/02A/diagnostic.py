"""Post hoc, stored checkpoints only. No fitting. Exact change of coordinates."""
from run import *
for a in ('B1','D1','E1','S0'):
    stats=[]
    for w in range(10101,10109):
        f=np.load(f'{w}.npz')
        U,L,W,G,V=[f[a+str(k)] for k in range(5)]
        X=f['test'].reshape(-1,16)
        y=f['truth'].reshape(-1,3,16)
        q=np.eye(4).repeat(256,axis=0)
        H=np.linalg.inv(U)
        x=X
        one=[]
        for k in range(3):
            x=x+(np.tanh(x@(U@W))*(q@G))@(V@H)
            true=X if k==0 else y[:,k-1]
            z=block(a[0],true@U,q,W,G,V)[0]
            one.append(np.linalg.norm(z@L-y[:,k],axis=1)/np.maximum(1,np.linalg.norm(y[:,k],axis=1)))
        gap=np.max(np.abs(x@(U@L)-f[a+'pred'][:,:,-1].reshape(-1,16)))
        assert gap<1e-8
        e=np.linalg.norm(x-y[:,-1],axis=1)/np.maximum(1,np.linalg.norm(y[:,-1],axis=1))
        stats.append((np.linalg.cond(U),gap,sum(e<=.15),*np.median(one,axis=1)))
    s=np.array(stats)
    print(a,'max condition, gap',s[:,:2].max(0),'hits using inverse decoder',sum(s[:,2]),'median world local errors',np.median(s[:,3:],0))

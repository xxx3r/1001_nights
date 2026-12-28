from previous import *
import hashlib
modes=['expand','cap','sphere']
arms=['DI','EI']
methods=['wait','early','middle','late','scalar','random','trained','shuffle','oracle']
times=np.array([0,2,4,2,4,0,3,3])
rows=[]
def norm(x):return np.sqrt((x*x).sum(1))
def load(w):return dict(np.load(base/f'{w}.npz'))
def start(f,w,test):
    if not test:return f['X'][:,np.r_[0:64,256:320]].reshape(-1,16)
    B=inputs(f,w)[0]
    BB=fresh(f,w,B)
    BBB=panel(f,w,True)[1][0]
    allx=[]
    for i in range(4):
        old=np.vstack([f['X'][i],f['test'][i]]+[np.split(a,4)[i] for a in (B,BB,BBB)])
        seen=set(map(tuple,old))
        r=np.random.default_rng([w,i,404])
        x=r.normal(size=(256,16))
        for a in x[128:]:
            while True:
                a.fill(0);a[r.choice(16,4,replace=False)]=r.choice([-2,2],4)
                if tuple(a) not in seen:break
            seen.add(tuple(a))
        assert len(set(map(tuple,np.vstack([old,x]))))==1792
        allx.append(x)
    return np.vstack(allx)
class Game:
    def __init__(self,w,f,a,mode,x,test):
        self.mode=mode;self.n=len(x);self.n0=norm(x);self.scale=np.maximum(1,self.n0)
        self.j=np.repeat(np.arange(4),len(x)//4)
        self.u,self.l,W,G,V=params(f,a)
        self.W=self.u@W;self.V=G[:,:,None]*(V@self.l)
        self.noise=np.random.default_rng([w,405,int(test)]).normal(0,.2,(49,len(x),8))
        M=(f['u'].T@f['P'][:4]@f['u']).transpose(0,2,1)
        y=[x]
        for t in range(48):
            ids=(self.j+t%2)%4
            v=self.proj(ref(y[-1],M,ids,1))
            other=self.proj(np.vstack([g+.35*np.tanh(g@f['M'][(i+t%2)%4]) for i,g in enumerate(np.split(y[-1],4))]))
            assert abs(v-other).max()<1e-8
            if mode=='cap':assert norm(v).max()<=6.0000001
            if mode=='sphere':assert np.allclose(norm(v),self.n0)
            y.append(v)
        self.y=np.array(y)
    def proj(self,x):
        if self.mode=='expand':return x
        d=norm(x)
        return x*(self.n0/d if self.mode=='sphere' else np.minimum(1,6/d))[:,None]
    def move(self,x,t):
        z=np.tanh(x@self.W)
        return self.proj(x+np.vstack([q@self.V[(i+t%2)%4] for i,q in enumerate(np.split(z,4))]))
    def feat(self,x,b):
        d=self.move(x,0)-x
        h=8*(b%2)
        return np.c_[np.ones(self.n),np.eye(8)[np.full(self.n,b)],np.eye(4)[self.j],
          self.n0,norm(x),norm(d),norm(x[:,h:h+8]),norm(d[:,h:h+8]),(x*d).sum(1)/self.scale,
          abs(x)/self.scale[:,None],abs(d)]
    def window(self,x,b,k):
        E=[]
        h=8*(b%2)
        for l in range(6):
            t=6*b+l+1
            x=self.move(x,l)
            mask=times[k]==l+1
            if mask.any():
                sl=slice(h,h+8)
                obs=self.y[t,mask,sl]+self.noise[t,mask]
                gain=np.where(np.isin(k[mask],[3,4,7]),25/41,1.)
                x[mask,sl]+=gain[:,None]*(obs-x[mask,sl])
                x=self.proj(x)
            E.append(norm(x-self.y[t])/self.scale)
        e=np.stack(E,1)
        assert np.isfinite(e).all()
        loss=(e>.15).mean(1)+.5*np.minimum(e/.30,1).mean(1)+(e.max(1)>.30)+.05*(times[k]>0)
        return x,e,np.where(k==5,1.3,loss)
    def fork(self,x,b):
        return np.stack([self.window(x,b,np.full(self.n,i))[2] for i in range(5)]+[np.full(self.n,1.3)],1)
def calibration(g,w):
    x=g.y[0];X=[];Y=[]
    r=np.random.default_rng([w,406])
    for b in range(8):
        X.append(g.feat(x,b));Y.append(g.fork(x,b))
        k=r.integers(0,5,g.n)
        x,_,loss=g.window(x,b,k)
        assert np.allclose(loss,Y[-1][np.arange(g.n),k])
    X=np.vstack(X);Y=np.vstack(Y)
    return X.T@X,X.T@Y,X.T@Y[r.permutation(len(Y))]
def evaluate(g,w,a,weights,out):
    rng=np.random.default_rng([w,407])
    den=np.maximum(1,np.linalg.norm(g.y[1:],axis=-1)).T
    out['target']=den
    for name in methods:
        x=g.y[0];alive=np.ones(g.n,bool);es=[];ks=[];ls=[]
        for b in range(8):
            if name=='oracle':k=g.fork(x,b).argmin(1)
            elif name in ('trained','shuffle'):
                pred=g.feat(x,b)@weights[int(name=='shuffle')]
                k=pred.argmin(1)
                if name=='trained':
                    out['actual'+str(b)]=g.fork(x,b)
                    out['pred'+str(b)]=pred
            elif name=='random':k=rng.integers(1,3,g.n)
            else:k=np.full(g.n,dict(wait=0,early=1,middle=6,late=2,scalar=7)[name])
            k[~alive]=5
            x,e,loss=g.window(x,b,k)
            if name=='trained':assert np.allclose(loss,out['actual'+str(b)][np.arange(g.n),k])
            alive&=k!=5
            es.append(e);ks.append(k);ls.append(loss)
        E=np.hstack(es);K=np.stack(ks,1);loss=np.stack(ls,1)
        out[name]=E;out[name+'K']=K;out[name+'L']=loss
        valid=np.repeat(K!=5,6,axis=1)
        miss=(E>.15)|~valid
        first=np.where(miss.any(1),miss.argmax(1)+1,0)
        breach=((E>.30)&valid).any(1)
        whole=alive&~miss[:,2]&~miss[:,-1]&(miss.sum(1)<=4)&~breach
        row=dict(world=w,arm=a,mode=g.mode,method=name,whole=whole.sum(),cost=loss.mean(),looks=(times[K]>0).sum(),
          abort=(~alive).sum(),breach=breach.sum(),never=(first==0).sum(),entry=((first>0)&(first<=3)).sum(),balance=((first>=4)&(first<=45)).sum(),landing=(first>45).sum(),recovered=((first>0)&~miss[:,-1]).sum(),time_ok=(~miss).mean(),peak=np.median(E[alive].max(1)) if alive.any() else '')
        for H in (3,12,24,48):
            ab=E[:,H-1]*g.scale
            row['fixed'+str(H)]=(~miss[:,H-1]).sum()
            row['relative'+str(H)]=((ab<=.15*den[:,H-1])&valid[:,H-1]).sum()
            row['abs'+str(H)]=np.median(ab[valid[:,H-1]]) if valid[:,H-1].any() else ''
        rows.append(row)
if __name__=='__main__':
    train={};tic=time.process_time()
    for w in worlds:
        f=load(w);x=start(f,w,False)
        for a in arms:
            for m in modes:train[w,a,m]=calibration(Game(w,f,a,m,x,False),w)
    print('offline',time.process_time()-tic,flush=True)
    for w in worlds:
        f=load(w);x=start(f,w,True)
        for a in arms:
            for m in modes:
                cov,cross,shuf=np.sum([train[v,a,m][0] for v in worlds if v!=w],axis=0),sum(train[v,a,m][1] for v in worlds if v!=w),sum(train[v,a,m][2] for v in worlds if v!=w)
                weights=np.stack([np.linalg.solve(cov+np.eye(len(cov)),c) for c in (cross,shuf)])
                out=dict(weights=weights,x=x)
                evaluate(Game(w,f,a,m,x,True),w,a,weights,out)
                np.savez(f'{w}_{a}_{m}.npz',**out)
        print(w,time.process_time()-tic,flush=True)
    with open('results.csv','w') as f:
        writer=csv.DictWriter(f,list(rows[0]));writer.writeheader();writer.writerows(rows)

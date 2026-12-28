from instrument import *
import pandas as pd
def split(w):
    f,tr,te=panels(w)
    history=[f['X'].reshape(-1,16),f['test'].reshape(-1,16),inputs(f,w)[0],fresh(f,w,inputs(f,w)[0]),panel(f,w,True)[1][0],start(f,w,True),fixtures(w)[1],tr,te]
    batches=[]
    for i in range(4):
        seen=set(map(tuple,np.vstack([np.split(z,4)[i] for z in history])))
        assert len(seen)==2368
        r=np.random.default_rng([w,707,i]);x=r.normal(size=(320,16))
        for v in x[160:]:
            while True:
                v.fill(0);v[r.choice(16,4,False)]=r.choice([-2,2],4)
                if tuple(v) not in seen:break
            seen.add(tuple(v))
        batches.append(np.vstack([x[:32],x[160:192],x[32:160],x[192:]]))
        assert len(set(map(tuple,x)))==320
    return f,te,np.vstack([v[:64] for v in batches]),np.vstack([v[64:] for v in batches])
def preds(x,s,a):
    n=norm(x);u=np.c_[np.ones(len(x)),n-4,(n-4)**2,(x==0).sum(1)/12,np.repeat(np.eye(4),len(x)//4,0),abs(x)*.2]
    return np.clip(u@s[a+'uniform'],0,1).reshape(16,len(x),5,2)
def choose(p):
    ok=(p[...,0]>=.80)&(p[...,1]<=.05)
    return (p[...,0]-.00001*p[...,1]+2*ok).argmax(-1),ok.any(-1)
def bounded(p,n):
    z=1.96
    return (p+z*z/(2*n)+np.array([-1,1])*z*np.sqrt(p*(1-p)/n+z*z/(4*n*n)))/(1+z*z/n)
schedules=[(8,list(range(3,49,3))),(8,list(range(1,13))+[21,30,39,48]),(16,list(range(6,49,6))),(4,[i for i in range(1,49) if i%3!=1]),(8,list(range(1,49))),(16,list(range(2,49,2)))]
def paths(g,N,k,which):
    out=[]
    gain=np.array([0,1,.25,.5,25/41])[k,None]
    for ix in which:
        width,ts=schedules[ix];x=g.y[0];e=[]
        for t in range(1,49):
            x=g.move(x,t-1)
            if t in ts:
                h=ts.index(t)*width%16;j=slice(h,h+width)
                x[:,j]+=gain*(g.y[t,:,j]+.2*N[t,:,j]-x[:,j]);x=g.proj(x)
            e.append(norm(x-g.y[t])/g.scale)
        out.append(np.stack(e,1))
    E=np.stack(out,1);assert np.isfinite(E).all()
    return E
def events(E):
    return np.stack([(E<=.15).sum(-1)>=44,E[...,2]<=.15,E[...,-1]<=.15,E.max(-1)>.30],-1)
def whole(v):return v[...,:3].all(-1)&~v[...,3]
def repeated(w,f,a,x,idx,k,seed):
    # balanced rule groups padded and dropped after replay
    if len(idx)==0:return np.empty((0,64,2,48))
    labels=idx//256;b=max(np.bincount(labels));z=np.zeros((4,b),int);order=[]
    for i in range(4):
        u=idx[labels==i];z[i,:len(u)]=u;order.extend(range(i*b,i*b+len(u)))
    r=np.repeat(z.flatten(),64);g=Game(w,f,a,'sphere',x[r],True)
    N=noise(w,len(r),seed)
    return paths(g,N,k[r],[0,4]).reshape(-1,64,2,48)[order]
def process(w):
    f,old,cal,test=split(w);s=np.load(f'school{w}.npz')
    out=dict(cal=cal,test=test)
    for a in arms:
        assert np.array_equal(np.column_stack(choose(preds(old,s,a)[6])),s[a+'6decision'][:,:2])
        for j,x in enumerate([cal,test]):
            N=noise(w,len(x),710+j);p=preds(x,s,a);k,go=choose(p[6])
            name=a+str(j);Y=[]
            for m in ['sphere','cap']:
                g=Game(w,f,a,m,x,True)
                if m=='sphere':
                    E=paths(g,N,k,range(6));out[name+'E']=E.astype('f4');out[name+'V']=events(E)
                for mm,d,b,sd in grid:
                    if m==mm:Y.append(np.stack([label(rollout(g,N,d,b,sd,u)[0]) for u in fixed],1))
            y=np.stack(Y);v=events(E)[:,0]
            assert np.array_equal(whole(v),y[6,np.arange(len(x)),k,0])
            out[name+'Y']=y
        for tag,x,seed in [('dev',old,712),('new',test,713)]:
            k,go=choose(preds(x,s,a)[6]);idx=np.flatnonzero(go)
            e=repeated(w,f,a,x,idx,k,seed)
            out[a+tag]=events(e);out[a+tag+'ids']=idx;out[a+tag+'err']=e.astype('f4')
    np.savez_compressed(f'panel{w}.npz',**out);print(w,flush=True)
if __name__=='__main__':
    with mp.Pool(4) as pool:pool.map(process,worlds)

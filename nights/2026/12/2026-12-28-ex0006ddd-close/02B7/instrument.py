from surf import *
from itertools import product
grid=list(product(['sphere','cap'],[1,3],[16,8],[.2,.05]))
fixed=['wait','hard','quarter','half','variance']
methods6=fixed+['scalar','diagonal','context']
def panels(w):
    f,old5=fixtures(w)
    old=inputs(f,w)[0];older=[old,fresh(f,w,old),panel(f,w,True)[1][0],start(f,w,True),old5]
    train=[];test=[]
    for i in range(4):
        prev=np.vstack([f['X'][i],f['test'][i]]+[np.split(a,4)[i] for a in older])
        seen=set(map(tuple,prev))
        for n,arr in [(64,train),(256,test)]:
            r=np.random.default_rng([w,606,i,n])
            x=r.normal(size=(n,16))
            for v in x[n//2:]:
                while True:
                    v.fill(0);v[r.choice(16,4,replace=False)]=r.choice([-2,2],4)
                    if tuple(v) not in seen:break
                seen.add(tuple(v))
            arr.append(x)
        assert len(set(map(tuple,np.vstack([prev,train[-1],test[-1]]))))==2368
    return f,np.vstack(train),np.vstack(test)
def noise(w,n,tape):
    return np.random.default_rng([w,607,tape]).normal(size=(49,n,16))
def gain(g,x,ix,r):
    err=g.y[r[0]]-x
    I=r[1]
    s=np.clip((I*err[:,ix]).sum()/np.square(I).sum(),0,1)
    diag=np.clip((I*err[:,ix]).sum(0)/np.square(I).sum(0),0,1)
    prior=s*np.eye(16)[ix]
    def fit(d,e):
        return prior+np.linalg.solve(d.T@d+np.eye(d.shape[1]),d.T@(e-d@prior))
    return s,diag,np.stack([fit(d,e) for d,e in zip(np.split(I,4),np.split(err,4))])
def rollout(g,N,d,width,sd,name,G=None):
    x=g.y[0];es=[];fitted=[]
    for t in range(1,49):
        x=g.move(x,t-1)
        if t%d==0 and name!='wait':
            h=0 if width==16 else 8*((t//d-1)%2)
            ix=slice(h,h+width)
            residual=g.y[t,:,ix]+sd*N[t,:,ix]-x[:,ix]
            if name=='fit':fitted.append(gain(g,x,ix,(t,residual)))
            if name=='context':
                x+=np.vstack([v@B for v,B in zip(np.split(residual,4),G[t//d-1][2])])
            else:
                alpha=G[t//d-1][int(name=='diagonal')] if name in ('scalar','diagonal') else {'fit':.25,'hard':1,'quarter':.25,'half':.5,'variance':.0625/(.0625+sd**2)}[name]
                x[:,ix]+=alpha*residual
            x=g.proj(x)
        es.append(norm(x-g.y[t])/g.scale)
    e=np.stack(es,1);assert np.isfinite(e).all()
    return e,fitted
def label(e):
    return np.stack([qualify(e),e.max(1)>.30],1)
def work(w):
    f,tr,te=panels(w)
    out={'tr':tr,'te':te};rows=[];tic=time.process_time()
    for a in arms:
        for split,x,tape in [('tr',tr,0),('te',te,1)]:
            N=noise(w,len(x),tape)
            sims={m:Game(w,f,a,m,x,False) for m in ['cap','sphere']}
            table=[]
            for i,(m,d,width,sd) in enumerate(grid):
                g=sims[m]
                if split=='tr':
                    q,G=rollout(g,N,d,width,sd,'fit')
                    for k in range(3):out[f'{a}{i}fit{k}']=np.stack([v[k] for v in G])
                else:G=list(zip(*[out[f'{a}{i}fit{k}'] for k in range(3)]))
                stack=[]
                for name in (fixed if split=='tr' else methods6):
                    e=q if split=='tr' and name=='quarter' else rollout(g,N,d,width,sd,name,G)[0]
                    stack.append(label(e))
                    if split=='te':
                        rows.append(dict(world=w,arm=a,regime=i,geometry=m,period=d,width=width,sd=sd,method=name,bytes=0 if name=='wait' else width*8*(48//d),**metrics(e)))
                        if i in [0,8]:out[f'{a}_{i}_{name}']=e
                table.append(np.stack(stack,1))
            out[a+split]=np.stack(table)
        print(w,a,time.process_time()-tic,flush=True)
    save(f'instrument{w}.csv',rows);np.savez_compressed(f'bank{w}.npz',**out)
if __name__=='__main__':
    with mp.Pool(4) as pool:pool.map(work,worlds)

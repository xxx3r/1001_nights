"""Continuous diagnostic, fixed early time. Penalized multiple shooting, not PALM."""
from surf import *
def solve(g,i,multi):
    ids=slice(i*256,i*256+16)
    n=g.n0[ids];scale=g.scale[ids]
    T=g.y[:,ids]
    W=g.W;V=g.V
    y=T[1:].reshape(8,6,16,16)
    obs=np.zeros((8,16,16));mask=np.zeros_like(obs)
    for b in range(8):
        sl=slice(8*(b%2),8*(b%2)+8)
        obs[b,:,sl]=T[6*b+2,:,sl]+g.noise[6*b+2,ids]
        mask[b,:,sl]=1
    def proj(x):
        d=np.linalg.norm(x,axis=-1)
        c=(n/d if g.mode=='sphere' else np.minimum(1,6/d))[...,None]
        unit=x/d[...,None]
        active=1 if g.mode=='sphere' else (d>6)[...,None]
        return x*c,lambda v:c*(v-active*unit*(unit*v).sum(-1,keepdims=True))
    def rollout(q,z=None):
        xp=[T[0]];cache=[];errors=[]
        for b in range(8):
            x=xp[b] if z is None or b==0 else z[b-1]
            for j in range(6):
                v=V[(i+j%2)%4]
                h=np.tanh(x@W);x,p=proj(x+h@v)
                if j==1:
                    delta=(obs[b]-x)*mask[b]
                    x,r=proj(x+q[b,:,None]*delta)
                else:r=delta=None
                cache.append((p,h,v,delta,r))
                errors.append(x-y[b,j])
            xp.append(x)
        return np.stack(errors),np.stack(xp[1:]),cache
    def objective(q,z,rho):
        e,last,cache=rollout(q,z)
        loss=(e**2).sum()
        link=last[:-1]-(last[:-1] if z is None else z)
        loss+=rho*(link**2).sum()
        dq=np.zeros_like(q);dz=np.zeros_like(link)
        carry=np.zeros_like(T[0])
        for b in reversed(range(8)):
            if z is not None:carry=0 if b==7 else rho*link[b]
            for j in reversed(range(6)):
                p,h,v,delta,r=cache[6*b+j]
                carry=carry+e[6*b+j]
                if j==1:
                    carry=r(carry)
                    dq[b]=(carry*delta).sum(1)
                    carry=carry*(1-mask[b]*q[b,:,None])
                carry=p(carry)
                carry=carry+((carry@v.T)*(1-h*h))@W.T
            if b:dz[b-1]=carry-rho*link[b-1]
        return loss/2,dq,dz
    low=25/41
    q=np.full((8,16),(1+low)/2)
    z=rollout(q)[1][:-1] if multi else None
    if i==0:
        rng=np.random.default_rng(94)
        aq=rng.normal(size=q.shape);az=rng.normal(size=(7,16,16))
        def obj(d):return objective(q+d*aq,None if z is None else z+d*az,2)[0]
        _,dq,dz=objective(q,z,2)
        assert np.isclose((obj(1e-6)-obj(-1e-6))/2e-6,(aq*dq).sum()+multi*(az*dz).sum(),rtol=1e-5,atol=1e-5)
    mom=[0,0];var=[0,0]
    for it in range(1,33):
        _,dq,dz=objective(q,z,2 if it<=16 else 20)
        for j,(p,grad) in enumerate([(q,dq),(z,dz)]):
            if p is None:continue
            mom[j]=.9*mom[j]+.1*grad;var[j]=.999*var[j]+.001*grad**2
            p-=.025*(mom[j]/(1-.9**it))/(np.sqrt(var[j]/(1-.999**it))+1e-8)
        np.clip(q,low,1,out=q)
    err,last,_=rollout(q,z)
    gap=0 if z is None else np.linalg.norm(last[:-1]-z,axis=2).mean()
    snapped=np.where(q>(1+low)/2,1,low)
    def errors(q):return np.linalg.norm(rollout(q)[0],axis=-1).T/scale[:,None]
    e=errors(snapped)
    return gap,qualify(errors(q)).sum(),qualify(e).sum(),e.mean(),np.where(snapped==1,1,3)
def shoot(w):
    f,x=fixtures(w);rows=[]
    for a in arms:
        for m in ('sphere','cap'):
            g=game(w,f,a,m,x)
            for multi in (False,True):
                start_at=time.process_time()
                for i in range(4):
                    gap,cont,hits,avg,actions=solve(g,i,multi)
                    z=g.y[0];es=[]
                    for b in range(8):
                        ix=slice(256*i,256*i+16)
                        k=np.ones(g.n,int);k[ix]=actions[b]
                        z,e,_=g.window(z,b,k);es.append(e[ix])
                    assert hits==qualify(np.hstack(es)).sum()
                    rows.append(dict(world=w,arm=a,mode=m,source=i,multi=multi,gap=gap,relaxed=cont,whole=hits,avg=avg,cpu=time.process_time()-start_at))
                    start_at=time.process_time()
    save(f'shoot{w}.csv',rows)
if __name__=='__main__':
    with mp.Pool(4) as pool:pool.map(shoot,worlds)

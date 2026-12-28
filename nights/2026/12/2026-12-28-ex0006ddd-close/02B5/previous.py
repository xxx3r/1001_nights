from original import *
import csv
from scipy.stats import rankdata
from collections import defaultdict
logs=defaultdict(list)
def fresh(f,w,old):
    xs=[]
    for i in range(4):
        rng=np.random.default_rng([w,20261224,i,202])
        seen=set(map(tuple,np.vstack([f['X'][i],f['test'][i],old[i*256:(i+1)*256]])))
        x=np.zeros((256,16))
        x[:128]=rng.normal(size=(128,16))
        for row in x[128:]:
            while True:
                row.fill(0)
                row[rng.choice(16,4,replace=False)]=rng.choice([-2,2],4)
                if tuple(row) not in seen:break
            seen.add(tuple(row))
        assert len(set(map(tuple,np.vstack([f['X'][i],f['test'][i],old[i*256:(i+1)*256],x]))))==1280
        xs.append(x)
    return np.vstack(xs)
def panel(f,w,test):
    if test:
        old=inputs(f,w)[0].reshape(4,256,16)
        prior=fresh(f,w,old.reshape(-1,16)).reshape(4,256,16)
        blocks=[]
        for i in range(4):
            r=np.random.default_rng([w,i,303])
            seen=set(map(tuple,np.vstack([f['X'][i],f['test'][i],old[i],prior[i]])))
            x=r.normal(size=(256,16))
            for a in x[128:]:
                while True:
                    a.fill(0);a[r.choice(16,4,replace=False)]=r.choice([-2,2],4)
                    if tuple(a) not in seen:break
                seen.add(tuple(a))
            assert len(set(map(tuple,np.vstack([f['X'][i],f['test'][i],old[i],prior[i],x]))))==1536
            blocks.append(x)
        x=np.vstack(blocks)
    else:x=f['X'][:,np.r_[0:64,256:320]].reshape(-1,16)
    j=np.repeat(np.arange(4),len(x)//4)
    M=(f['u'].T@f['P'][:4]@f['u']).transpose(0,2,1)
    y=[x]
    for t in range(48):y.append(ref(y[-1],M,(j+t%2)%4,1))
    r=np.random.default_rng([w,304,int(test)])
    return j,np.array(y),r.normal(0,.2,(49,len(x),16)),r.choice([2,4],(8,len(x)))
def ridge(x,y):
    return np.linalg.solve(x.T@x+np.eye(x.shape[1]),x.T@y)
def features(p,z,j):
    x=z@p[1];d=(step(p,z,j)-z)@p[1]
    return np.c_[np.ones(len(x)),np.eye(4)[j],x,d,abs(x),abs(d),np.linalg.norm(x,axis=1),np.linalg.norm(d,axis=1)]
def sim(p,data,z,b,sensor,choice,action,g=None,fit=False):
    j,y,noise,_=data
    U,L=p[:2]
    idx=np.arange(16) if sensor!='half' else np.arange(8)+8*(b%2)
    err=[];bad=[];fixed=[]
    for i in range(1,7):
        t=6*b+i
        z=step(p,z,(j+(i-1)%2)%4)
        m=np.flatnonzero(choice==i)
        if len(m):
            prior=z[m]@L
            obs=y[t,m][:,idx].copy()
            if sensor!='exact':obs+=noise[t,m][:,idx]
            innov=obs-prior[:,idx]
            if fit:g=ridge(innov,y[t,m]-prior)
            if action=='trained':correction=innov@g
            else:
                weight={'hard':1.,'blend':.5,'scalar':1 if sensor=='exact' else .25**2/(.25**2+.2**2)}[action]
                correction=np.zeros_like(prior);correction[:,idx]=weight*innov
            z[m]=(prior+correction)@U
            bad.append(hit(prior,y[t,m])>.15);fixed.append(hit(z[m]@L,y[t,m])>.15)
        err.append(hit(z@L,y[t]))
    return z,np.stack(err,1),g,bad,fixed
def logpath(hdr,key,H,E,R,D,N):
    failed=E>.15
    first=np.where(failed.any(1),failed.argmax(1)+1,0)
    success=~failed[:,-1]
    logs['scores'].append(dict(**hdr,sensor=key[0],method=key[1],H=H,hits=success.sum(),
        first_third=((first>0)&(first<=H//3)).sum(),middle=((first>H//3)&(first<=2*H//3)).sum(),
        late=(first>2*H//3).sum(),never=(first==0).sum(),recovered=((first>0)&success).sum(),
        median=np.median(E[:,-1]),peak=np.median(E.max(1)),repair=R,damage=D,early=N))
def run(w):
    f=dict(np.load(base/f'{w}.npz'))
    dev=panel(f,w,False);test=panel(f,w,True)
    jt,yt,_,rt=dev;j,y,_,random=test
    records=dict(x=y[0])
    for arm in ['DI','EI']:
        hdr=dict(world=w,arm=arm)
        p=params(f,arm);U=p[0]
        def initial(data):return data[1][0]@U
        def const(data,k):return np.full(len(data[0]),k)
        def save(sensor,method,errs,choices,R,D):
            E=np.hstack(errs);C=np.vstack(choices)
            assert np.isfinite(E).all()
            tag=arm+'_'+sensor+'_'+method
            records[tag]=E;records[tag+'_look']=C
            for H in (12,24,48):
                n=H//6
                logpath(hdr,(sensor,method),H,E[:,:H],sum(R[:n]),sum(D[:n]),(C[:n]==2).sum())
        zt,z=initial(dev),initial(test)
        errs=[];probs=[]
        for b in range(8):
            A=features(p,zt,jt);B=features(p,z,j)
            zt,et,*_=sim(p,dev,zt,b,'none',const(dev,0),'none')
            label=(et[:,-1]>.15).astype(float)
            prob=np.clip(B@ridge(A,label),0,1)
            z,e,*_=sim(p,test,z,b,'none',const(test,0),'none')
            miss=(e[:,-1]>.15).astype(float)
            n=miss.sum()
            auc=(rankdata(prob)@miss-n*(n+1)/2)/(n*(len(j)-n)) if 0<n<len(j) else ''
            logs['risk'].append(dict(**hdr,H=6*(b+1),prior=label.mean(),actual=miss.mean(),
               base=np.mean((miss-label.mean())**2),brier=np.mean((miss-prob)**2),auc=auc))
            errs.append(e);probs.append(prob)
        records[arm+'_risk']=np.array(probs)
        save('none','none',errs,[const(test,0)]*8,[0]*8,[0]*8)
        for sensor in ['half','noisy','exact']:
            gains=[];policies=[]
            zt=initial(dev);u=zt.copy()
            for b in range(8):
                zt,_,g,*_=sim(p,dev,zt,b,sensor,const(dev,3),'trained',fit=True)
                gains.append(g)
                A=features(p,u,jt)
                candidates=[sim(p,dev,u,b,sensor,const(dev,k),'trained',g) for k in (2,4)]
                policies.append(ridge(A,np.stack([v[1][:,-1] for v in candidates],1)))
                u=np.where((rt[b]==2)[:,None],candidates[0][0],candidates[1][0])
            records[arm+'_'+sensor+'_g']=np.stack(gains)
            records[arm+'_'+sensor+'_weights']=np.stack(policies)
            for method in ('hard','blend','scalar','trained','two','four','random','policy','oracle'):
                z=initial(test);errs=[];choices=[];R=[];D=[]
                for b in range(8):
                    if method=='oracle':
                        es=[sim(p,test,z,b,sensor,const(test,k),'trained',gains[b])[1][:,-1] for k in (2,4)]
                        choice=np.where(es[0]<es[1],2,4)
                    elif method=='policy':
                        scores=features(p,z,j)@policies[b]
                        choice=np.where(scores[:,0]<scores[:,1],2,4)
                    elif method=='random':choice=random[b]
                    else:choice=const(test,dict(two=2,four=4).get(method,3))
                    act=method if method in ('hard','blend','scalar') else 'trained'
                    z,e,_,before,after=sim(p,test,z,b,sensor,choice,act,gains[b])
                    a,c=np.concatenate(before),np.concatenate(after)
                    assert len(a)==1024
                    R.append((a&~c).sum());D.append((~a&c).sum())
                    errs.append(e);choices.append(choice)
                save(sensor,method,errs,choices,R,D)
    np.savez(f'{w}.npz',**records)
    print(w,flush=True)
if __name__=='__main__':
    for w in worlds:run(w)
    for key,rows in logs.items():
        with open(key+'.csv','w') as f:
            writer=csv.DictWriter(f,list(rows[0]));writer.writeheader();writer.writerows(rows)

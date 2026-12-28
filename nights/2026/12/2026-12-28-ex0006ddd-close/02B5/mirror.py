from surf import *
def sample(g,weights,seed):
    # time-zero history is immutable, the alternative observations occur within the simulation
    source=g.y[0].copy();n=g.n
    xs=[];cost=[];acts=[];values=[];branches=[]
    for k in (0,1,4):
        x,e,l=g.window(source.copy(),0,np.full(n,k))
        X=g.feat(x,1)
        choice=(X@weights[0]).argmin(1)
        other=(X@weights[1]).argmin(1)
        scores=g.fork(x,1)
        _,_,direct=g.window(x.copy(),1,choice)
        assert np.allclose(direct,scores[np.arange(n),choice])
        cost.append(l+direct);acts.append(choice)
        xs.append(np.c_[X,np.full(n,k==1),np.full(n,k==4)])
        values.append(np.c_[choice,other,scores[:,0]-direct,scores[:,0]-scores.min(1),scores[np.arange(n),choice]-scores.min(1)])
        branches.append(x)
    assert np.array_equal(source,g.y[0])
    # Independent literal policy rerun from the start, with no live-state mutation
    for i,k in enumerate((0,1,4)):
        replay=g.window(source.copy(),0,np.full(n,k))[0]
        assert np.array_equal((g.feat(replay,1)@weights[0].copy()).argmin(1),acts[i])
    best=np.argmin(np.array(cost),axis=0)
    A=np.stack(xs[1:],1)
    z=np.random.default_rng(seed).normal(size=(n,2,64))
    inputs=np.concatenate([A,z],2)
    label=np.stack(values[1:],1)
    y=np.concatenate([np.eye(6)[label[:,:,0].astype(int)],label[:,:,2:3],np.repeat(np.eye(3)[best,None,:],2,axis=1)],2)
    return inputs,label,y,acts[0],best,np.array(cost)
def fit(train,kind,seed):
    X,L,Y,*_=train
    rng=np.random.default_rng(seed)
    # each group has 64 paired starts; sample 32 per round
    queues=[list(rng.permutation(i*64+np.arange(64))) for i in range(8)]
    seen=[];error=np.zeros(8);progress=np.zeros(8);gap=np.zeros(8)
    used=[]
    for t in range(8):
        score={'uniform':np.zeros(8),'error':error,'progress':progress,'gap':gap}[kind]
        pick=np.array([min(2,len(q)) for q in queues])
        # 16 balanced, remaining mass allocated by rank with capacity cap
        for j in range(16):
            priority=score if t and kind!='uniform' else np.zeros(8)
            candidates=np.flatnonzero(pick<np.array(list(map(len,queues))))
            weights=priority[candidates]
            if weights.std()>1e-9:
                prob=np.exp(np.clip((weights-weights.mean())/weights.std(),-2,2))
            else:prob=np.ones(len(candidates))
            pick[rng.choice(candidates,p=prob/prob.sum())]+=1
        used.append(pick)
        for i in range(8):seen.extend([queues[i].pop() for _ in range(pick[i])])
        assert len(set(seen))==32*(t+1)
        if t==0:coef=np.zeros((53,10))
        for i in range(8):
            ix=[j for j in seen if j//64==i][-pick[i]:]
            if pick[i]:
                risk=np.mean((X[ix,:,:53]@coef-Y[ix])**2)
                progress[i]=max(0,error[i]-risk)
                error[i]=risk;gap[i]=np.mean(L[ix,:,4])
        coef=ridge(X[seen,:,:53].reshape(-1,53),Y[seen].reshape(-1,10))
    return seen,coef,np.array(used)
def solve(w):
    rows=[];out={};f,x=fixtures(w)
    for a in arms:
        W=np.load(f'policies/{w}_{a}_sphere.npy')
        train=sample(game(w,f,a,'sphere',start(f,w,False),False),W,[w,508,0])
        fits={}
        for kind in ['uniform','error','progress','gap']:
            ix,coef,used=fit(train,kind,[w,509]);out[a+kind+'counts']=used
            fits[kind]=coef
            if kind=='uniform':
                z=train[0][ix];y=train[2][ix]
                fits['sham']=ridge(z[:,:,:53].reshape(-1,53),y[np.random.default_rng(w).permutation(len(y))].reshape(-1,10))
                fits['distracted']=ridge(z.reshape(-1,117),y.reshape(-1,10))
                prior=y.mean((0,1))
                fits['prior']=np.zeros_like(coef);fits['prior'][0]=prior
        X,L,Y,actual,best,cost=sample(game(w,f,a,'sphere',x,True),W,[w,508,1])
        out[a+'labels']=L;out[a+'actual']=actual;out[a+'best']=best;out[a+'cost']=cost
        true=L[:,:,0].astype(int);other=L[:,:,1].astype(int)
        changed=true!=actual[:,None]
        for k,coef in fits.items():
            P=X[:,:,:len(coef)]@coef
            out[a+k]=P
            p=P[:,:,:6].clip(1e-9,1);p/=p.sum(2,keepdims=True)
            hitp=p.argmax(2)==true
            earlier=P[:,:,7:].mean(1).argmax(1)
            brier=((p-Y[:,:,:6])**2).sum(2)
            # groups per rule x dense/sparse are 128 starts each
            rows.append(dict(world=w,arm=a,kind=k,hits=hitp.sum(),changed=changed.sum(),changed_hits=(hitp&changed).sum(),
              unchanged=(~changed).sum(),other_hits=(true==other).sum(),other_forecast=(P[:,:,:6].argmax(2)==other).sum(),
              brier=brier.mean(),worst=brier.reshape(8,256).mean(1).max(),gain=((P[:,:,6]>0)==(L[:,:,2]>0)).sum(),
              gain_positive=(L[:,:,2]>0).sum(),gain_mae=abs(P[:,:,6]-L[:,:,2]).mean(),earlier=(best==earlier).sum(),
              regret=(cost[earlier,np.arange(len(best))]-cost.min(0)).mean()))
    save(f'mirror{w}.csv',rows);np.savez(f'mirror{w}.npz',**out)
if __name__=='__main__':
    for w in worlds:solve(w);print(w,flush=True)

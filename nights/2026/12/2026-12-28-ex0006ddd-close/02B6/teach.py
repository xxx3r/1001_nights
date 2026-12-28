from repeats import *
curricula=['uniform','error','progress','gap','boundary','disagreement']
def features(x):
    n=norm(x)
    rule=np.repeat(np.eye(4),len(x)//4,axis=0)
    return np.c_[np.ones(len(x)),n-4,(n-4)**2,(x==0).sum(1)/12,rule,abs(x)*.2]
def train(X,Y,kind,w):
    # independent per-regime heads with 24 features and ten outputs
    rng=np.random.default_rng([w,610])
    pool=np.array([rng.permutation(len(X)) for i in grid])
    used=np.zeros(16,int);history=[];score=np.zeros(16);last=np.zeros(16)
    B=np.zeros((16,X.shape[1],10))
    for t in range(8):
        batch=np.full(16,4 if not t or kind=='uniform' else 2)
        if batch.sum()<64:
            p=np.exp(np.clip((score-score.mean())/max(score.std(),1e-8),-2,2))
            for _ in range(32):
                q=p*(used+batch<len(X))
                batch[rng.choice(16,p=q/q.sum())]+=1
        assert (batch+used<=len(X)).all()
        for i,num in enumerate(batch):
            ids=pool[i,used[i]:used[i]+num];z=Y[i,ids]
            pre=np.clip(X[ids]@B[i],0,1).reshape(-1,5,2)
            err=((pre-z)**2).mean()
            pr=max(0,last[i]-err)
            last[i]=err
            used[i]+=num;known=pool[i,:used[i]];y=Y[i,known].reshape(-1,10)
            B[i]=ridge(X[known],y)
            if kind=='disagreement':
                heads=[ridge(X[known[j::2]],y[j::2]) for j in (0,1)]
                spread=((X@(heads[0]-heads[1]))**2).mean()
            else:spread=0
            val=dict(uniform=0,error=err,progress=pr,gap=(z[:,:,0].max(1)-z[:,:,0].mean(1)).mean(),boundary=(z[:,:,0].sum(1)==1).mean(),disagreement=spread)[kind]
            score[i]=val if not t else .5*(score[i]+val)
        history.append(batch)
    assert sum(used)==512
    return B,np.stack(history),pool
def decide(P):
    # best forecast among eligible strategies, otherwise record unconstrained selection
    ok=(P[:,:,0]>=.80)&(P[:,:,1]<=.05)
    rank=P[:,:,0]-.00001*P[:,:,1]
    return (rank+2*ok).argmax(1),ok.any(1)
def run_school(w):
    bank=dict(np.load(f'bank{w}.npz'));rep=dict(np.load(f'repeat{w}.npz'))
    X=features(bank['tr']);T=features(bank['te'])
    out={};curr=[];brave=[];bins=[]
    for a in arms:
        Y=bank[a+'tr'].astype(float);Z=bank[a+'te'][:,:,:5,:].astype(float)
        for kind in curricula:
            B,batches,pool=train(X,Y,kind,w)
            P=np.clip(T@B,0,1).reshape(16,1024,5,2)
            out[a+kind]=B;out[a+kind+'batch']=batches
            for i in range(16):
                choice=(P[i,:,:,0]-.00001*P[i,:,:,1]).argmax(1)
                z=Z[i,np.arange(1024),choice]
                b=((Z[i]-P[i])**2).mean((0,1))
                curr.append(dict(world=w,arm=a,kind=kind,regime=i,samples=batches[:,i].sum(),brier=b[0],risk_brier=b[1],hits=z[:,0].sum(),severe=z[:,1].sum()))
            if kind!='uniform':continue
            F=np.broadcast_to(np.array([Y[i,pool[i,:32]].mean(0) for i in range(16)])[:,None],P.shape)
            out['order']=pool;out[a+'prior']=F[:,0]
            for tape,answers in [(1,Z)]+[(k,rep[a+str(k)].astype(float)) for k in range(2,6)]:
                inds=np.arange(1024) if tape==1 else ix
                for i in range(16):
                    z=answers[i];n=len(inds);r=np.arange(n)
                    options=z[:,:,0].sum(1)
                    upgrade=answers[8*(i//8)+1,:,:,0].max(1)
                    p=P[i,inds]
                    k,go=decide(p);j,take=decide(F[i,inds])
                    for policy,plan,admit in [('learned',k,go),('forced',k,np.ones(n,bool)),('frequency',j,take),('stop',k,np.zeros(n,bool))]:
                        success=z[r,plan,0];danger=z[r,plan,1]
                        brave.append(dict(world=w,arm=a,tape=tape,regime=i,policy=policy,n=n,attempt=admit.sum(),hits=success[admit].sum(),severe=danger[admit].sum(),
                         forgone=success[~admit].sum(),other=((success==0)&(options>0)).sum(),alternative_on_attempt=((success==0)&(options>0)&admit).sum(),zero=(options==0).sum(),one=(options==1).sum(),many=(options>1).sum(),upgrade=((options==0)&(upgrade==1)).sum(),
                         forecast_success=p[r,k,0][admit].sum() if policy=='learned' else '',forecast_severe=p[r,k,1][admit].sum() if policy=='learned' else ''))
                    if tape==1:
                        out[a+str(i)+'decision']=np.c_[k,go,p[r,k,0],p[r,k,1]]
    for name,data in [('curr',curr),('brave',brave)]:save(f'{name}{w}.csv',data)
    np.savez_compressed(f'school{w}.npz',**out)
if __name__=='__main__':
    with mp.Pool(4) as pool:pool.map(run_school,worlds)

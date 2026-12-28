from trick import *
import pandas as pd
s=pd.read_csv('results.csv')
assert len(s)==432
checks=[];cases=[]
for w in worlds:
    f=load(w)
    noise=np.random.default_rng([w,405,1]).normal(0,.2,(49,1024,8))
    for a in arms:
        U,L,W,G,V=params(f,a)
        for m in modes:
            with np.load(f'{w}_{a}_{m}.npz') as d:
                r=s[(s.world==w)&(s.arm==a)&(s['mode']==m)]
                for name in methods:
                    row=r[r.method==name].iloc[0]
                    E=d[name];K=d[name+'K'];loss=d[name+'L']
                    active=np.repeat(K!=5,6,1)
                    good=(E<=.15)&active
                    hitall=good[:,2]&good[:,-1]&(good.sum(1)>=44)&(E.max(1)<=.30)
                    assert hitall.sum()==row.whole
                    assert np.isclose(loss.mean(),row.cost)
                    assert np.all((K==5).astype(int).astype(bool)==np.maximum.accumulate(K==5,axis=1))
                    assert np.allclose(row.looks,np.count_nonzero(times[K]))
                    recomputed=(E>.15).reshape(-1,8,6).mean(2)+np.minimum(E,.3).reshape(-1,8,6).mean(2)/.6+(E.reshape(-1,8,6).max(2)>.3)+.05*(times[K]!=0)
                    assert np.allclose(loss,np.where(K==5,1.3,recomputed))
                E=d['trained'];K=d['trainedK'];loss=d['trainedL']
                for b in range(8):
                    pred=d['pred'+str(b)];actual=d['actual'+str(b)]
                    eligible=np.ones(1024,bool) if b==0 else K[:,b-1]!=5
                    assert np.array_equal(K[eligible,b],pred[eligible].argmin(1))
                    assert np.allclose(actual.min(1)[eligible],np.minimum(actual[:,:5].min(1),1.3)[eligible])
                    best=actual.argmin(1)
                    for i in np.flatnonzero(eligible):
                        k=K[i,b]
                        checks.append((w,a,m,b,i,k,best[i],loss[i,b]-actual[i,best[i]],actual[i,0]-actual[i,2],pred[i,0]-pred[i,2]))
                for i in range(4):
                    ix=slice(i*256,(i+1)*256)
                    x=d['x'][ix];y=x.copy();n=np.linalg.norm(x,axis=1)
                    def project(v):
                        if m=='expand':return v
                        radius=np.linalg.norm(v,axis=1)
                        return v*(np.minimum(6,radius) if m=='cap' else n)[:,None]/radius[:,None]
                    for t in range(48):
                        j=(i+t%2)%4
                        y=project(y+.35*np.tanh(y@f['M'][j]))
                        z=x@U
                        x=project((z+np.tanh(z@W)*G[j]@V)@L)
                        b=t//6;k=K[ix,b]
                        mask=times[k]==t%6+1
                        if mask.any():
                            sl=slice(8*(b%2),8*(b%2)+8)
                            alpha=np.where(k[mask]<=2,1,25/41)[:,None]
                            x[mask,sl]=(1-alpha)*x[mask,sl]+alpha*(y[mask,sl]+noise[t+1,ix][mask])
                            x=project(x)
                        assert np.allclose(np.linalg.norm(x-y,axis=1)/np.maximum(1,n),E[ix,t],atol=1e-7,rtol=0)
                for i,e in enumerate(E):
                    valid=np.repeat(K[i]!=5,6);bad=(e>.15)&valid
                    cases.append([w,a,m,i,int(K[i,-1]==5),bad.argmax()+1 if bad.any() else 0,bad.sum(),(bad[:-1]&~bad[1:]&valid[1:]).sum(),e[valid].max() if valid.any() else None,.15-e[-1] if valid.all() else None])
    print(w,'checked',flush=True)
pd.DataFrame(cases,columns='world arm env case stopped first duration returns peak margin'.split()).to_csv('stages.csv',index=False)
q=pd.DataFrame(checks,columns='world arm env window case action best regret gain pred'.split())
q.to_csv('forks.csv.gz',index=False,compression=dict(method='gzip',mtime=0))
q['correct']=(q.gain>0)==(q.pred>0);q['match']=q.action==q.best
print(q.groupby('env')[['correct','match','regret','gain','pred']].mean())
print(pd.crosstab(q.env,q.action))
print(pd.crosstab(q.env,q.best))
for m in modes:
    u=s[s['mode']==m]
    print(m)
    print(u.groupby('method')[['whole','fixed3','fixed12','fixed24','fixed48','relative48','never','breach','abort','looks','cost','time_ok','abs48']].mean().round(4).to_string())
    print('minima',u.groupby('method')[['whole','fixed3','fixed48']].min().T.to_string())
    print(u[u.method=='trained'][['whole','recovered','entry','balance','landing']].sum())

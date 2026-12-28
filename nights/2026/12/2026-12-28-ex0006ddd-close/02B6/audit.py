from teach import *
import pandas as pd
from report import s,r,c,b
def check(w):
    f,tr,te=panels(w)
    bank=dict(np.load(f'bank{w}.npz'));rep=dict(np.load(f'repeat{w}.npz'))
    heads=dict(np.load(f'school{w}.npz'));mask=dict(np.load(f'mask{w}.npz'))
    assert np.array_equal(bank['te'],te) and np.array_equal(rep['ix'],ix)
    rows=[];details=[]
    for a in arms:
        U,L,W,G,V=params(f,a)
        def subset(df):return df[(df.world==w)&(df.arm==a)]
        for regime,(m,d,width,sd) in enumerate(grid):
            table=bank[a+'te'][regime]
            ri=subset(s);ri=ri[ri.regime==regime].set_index('method').loc[methods6]
            assert np.array_equal(table.sum(0),ri[['whole','severe']].values)
            decision=heads[a+str(regime)+'decision'];k=decision[:,0].astype(int);go=decision[:,1].astype(bool)
            def features2(x):
                return np.column_stack([np.ones(len(x)),np.linalg.norm(x,axis=1)-4,(np.linalg.norm(x,axis=1)-4)**2,np.mean(x==0,axis=1)*4/3,np.repeat(np.eye(4),len(x)//4,0),np.abs(x)/5])
            ids=heads['order'][regime,:32]
            design=features2(tr)[ids]
            weights=np.linalg.lstsq(np.vstack([design,np.eye(24)]),np.vstack([bank[a+'tr'][regime,ids].reshape(32,10),np.zeros((24,10))]),rcond=None)[0]
            forecasts=np.clip(features2(te)@weights,0,1).reshape(-1,5,2)
            assert np.allclose(forecasts[np.arange(1024),k],decision[:,2:],atol=1e-9)
            assert np.array_equal(go,((forecasts[:,:,0]>=.8)&(forecasts[:,:,1]<=.05)).any(1))
            for tape in range(1,6):
                answers=table[:,:5] if tape==1 else rep[a+str(tape)][regime]
                I=np.arange(1024) if tape==1 else ix
                op=answers[np.arange(len(I)),k[I]]
                use=go[I]
                solved=answers[:,:,0].any(1)
                assert not (answers[:,:,0]&answers[:,:,1]).any()
                rb=subset(b);row=rb[(rb.regime==regime)&(rb.tape==tape)&(rb.policy=='learned')].iloc[0]
                wins,damage=op[use].sum(0)
                assert row.hits==wins and row.severe==damage and row.attempt==use.sum()
                # exact expected results of uniformly permuting the admission mask within group, keeping choices
                hits0,harm0=use.mean()*op.sum(0)
                # exchange both admission and selected strategy
                both=np.bincount(k[I][use],minlength=5)@answers.mean(0)
                rows.append(dict(world=w,arm=a,regime=regime,tape=tape,n=len(use),yes=use.sum(),wins=wins,damage=damage,shuffle_wins=hits0,shuffle_damage=harm0,joint_wins=both[0],joint_damage=both[1],possible=solved.sum(),possible_declined=(solved&~use).sum()))
                if tape==1:
                    for ii in np.flatnonzero(use&op[:,1]):
                        details.append(dict(world=w,arm=a,regime=regime,index=ii,choice=fixed[k[ii]],success_est=decision[ii,2],risk_est=decision[ii,3],options='|'.join(np.array(fixed)[answers[ii,:,0]])))
        for m,regime in [('sphere',0),('cap',8)]:
            assert np.array_equal(mask[m+a+'learned'],mask[m+a+'oracle'])
            assert np.array_equal(np.unpackbits(mask[m+a+'learned']),bank[a+'te'][regime,:,2,0])
            assert np.array_equal(np.unpackbits(mask[m+a+'alternating']),bank[a+'te'][regime+2,:,2,0])
            for method in ('quarter','hard','context'):
                errors=bank[f'{a}_{regime}_{method}']
                for i in range(4):
                    q=slice(256*i,256*(i+1))
                    init=te[q];scale=np.linalg.norm(init,axis=1);y=init
                    z=init@U
                    N=noise(w,1024,1)[:,q]
                    def project(v):
                        size=np.linalg.norm(v,axis=1)
                        return v*((scale if m=='sphere' else np.minimum(size,6))/size)[:,None]
                    for t in range(1,49):
                        j=(i+(t-1)%2)%4
                        y=project(y+.35*np.tanh(y@f['M'][j]))
                        h=project((z+np.tanh(z@W)*G[j]@V)@L)
                        err=y+.2*N[t]-h
                        correction=err@bank[f'{a}{regime}fit2'][t-1,i] if method=='context' else err*(.25 if method=='quarter' else 1)
                        h=project(h+correction);z=h@U
                        assert np.max(np.abs(errors[q,t-1]-np.linalg.norm(h-y,axis=1)/np.maximum(1,scale)))<1e-7
    print(w,'checked',flush=True)
    return rows,details
if __name__=='__main__':
    with mp.Pool(4) as pool:out=pool.map(check,worlds)
    df=pd.DataFrame(sum((x[0] for x in out),[]));df.to_csv('audit.csv',index=False)
    pd.DataFrame(sum((x[1] for x in out),[])).to_csv('warnings.csv',index=False)
    for T in [df[df.tape==1],df[df.tape>1]]:
        print(T.sum())
        z=T.groupby(['world','arm']).sum()
        print((z.wins>z.shuffle_wins).sum(),(z.damage<z.shuffle_damage).sum())

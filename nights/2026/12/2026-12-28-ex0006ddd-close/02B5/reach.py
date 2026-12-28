"""Alternate traversal. Recheck all unresolved and excluded paths through latent states."""
from surf import *
import pandas as pd
def explore(w):
    f,x=fixtures(w)
    rows=pd.read_csv(f'cert{w}.csv')
    rows['final']=rows.status
    rows['nodes']=0
    plan=dict(np.load(f'plan{w}.npz'))
    for a in arms:
        U,L,W,G,V=params(f,a)
        for m in ['sphere','cap']:
            g=game(w,f,a,m,x)
            for i in range(4):
                idx=rows[(rows.arm==a)&(rows.env==m)&(rows['index']//256==i)].index
                cases=rows.loc[idx,'index'].to_numpy()
                solved=np.zeros(1024,bool);codes=np.full(1024,-1,int);count=np.zeros(1024,int)
                for key in plan:
                    if key.startswith(a+'_'+m+'_') and key.endswith('hits'):
                        h=np.unpackbits(plan[key])>0
                        codes[h]=plan[key[:-4]][h]@(5**np.arange(7,-1,-1))
                        solved[h]=True
                def group(ids,z,miss,paths,b):
                    if not len(ids):return
                    if len(ids)>600:
                        for start0 in range(0,len(ids),600):
                            q=slice(start0,start0+600);group(ids[q],z[q],miss[q],paths[q],b)
                        return
                    pools=[]
                    for k in [3,4,0,1,2]:
                        q=~solved[ids];j=ids[q]
                        if not len(j):break
                        np.add.at(count,j,1)
                        v=z[q];num=miss[q].copy()
                        alive=np.ones(len(j),bool)
                        for t in range(6):
                            step=6*b+t+1
                            u=(v+(np.tanh(v@W)*G[(i+t%2)%4])@V)@L
                            def proj(u):
                                r=np.linalg.norm(u,axis=1)
                                return u/r[:,None]*(np.minimum(r,6) if m=='cap' else g.n0[j])[:,None]
                            u=proj(u)
                            if times[k]==t+1:
                                sl=slice(8*(b%2),8*(b%2)+8)
                                u[:,sl]+=(1 if k<3 else 25/41)*(g.y[step,j,sl]+g.noise[step,j]-u[:,sl])
                                u=proj(u)
                            v=u@U
                            d=np.linalg.norm(u-g.y[step,j],axis=1)/g.scale[j]
                            assert np.isfinite(d).all() and min(abs(d-.15).min(),abs(d-.30).min())>1e-11
                            num+=d>.15
                            alive&=(d<=(.15 if step in [3,48] else .30))&(num<=4)
                            if not alive.any():break
                        if alive.any():
                            new=paths[q][alive]*5+k
                            if b==7:solved[j[alive]]=True;codes[j[alive]]=new
                            else:pools.append((j[alive],v[alive],num[alive],new))
                    if pools:group(*[np.concatenate(p) for p in zip(*pools)],b+1)
                ids=cases[~solved[cases]]
                group(ids,x[ids]@U,np.zeros(len(ids),int),np.zeros(len(ids),int),0)
                for r,h in zip(idx,cases):
                    status=rows.loc[r,'status']
                    assert status=='unresolved' or (status!='excluded')==solved[h]
                    rows.loc[r,['final','base5','nodes']]=['yes' if solved[h] else 'no',codes[h],count[h]]
            actions=rows[(rows.arm==a)&(rows.env==m)].sort_values('index').base5.to_numpy()
            state=x.copy();errors=[]
            for b in range(8):
                state,e,_=g.window(state,b,(actions//(5**(7-b)))%5);errors.append(e)
            assert (qualify(np.hstack(errors))[actions>=0]).all()
            print(w,a,m,(actions>=0).sum(),flush=True)
    rows.to_csv(f'reach{w}.csv',index=False)
if __name__=='__main__':
    with mp.Pool(4) as pool:pool.map(explore,worlds)

from instrument import *
import pandas as pd
q=pd.read_csv('stress.csv')
for w in q.world.unique():
    f,_,x=panels(int(w))
    for row in q[q.world==w].itertuples():
        U,L,W,G,V=params(f,row.arm)
        N=np.random.default_rng([int(w),704,int(row.index)]).normal(size=(49,256,16))
        v=np.repeat(x[row.index:row.index+1],256,axis=0)
        y=v.copy();z=v@U;r=norm(v)
        def project(x):return x*(r/norm(x))[:,None]
        e=[]
        for t in range(48):
            i=(row.index//256+t%2)%4
            y=project(y+.35*np.tanh(y@f['M'][i]))
            v=project((z+(np.tanh(z@W)*G[i])@V)@L)
            if t%3==2:
                h=8*((t//3)%2);sl=slice(h,h+8)
                alpha=dict(hard=1,variance=25/41,quarter=.25,half=.5,wait=0)[row.choice]
                v[:,sl]=(1-alpha)*v[:,sl]+alpha*(y[:,sl]+.2*N[t+1,:,sl])
                v=project(v)
            z=v@U
            e.append(norm(v-y)/np.maximum(1,r))
        e=np.stack(e,1)
        assert (e.max(1)>.30).sum()==row.severe and qualify(e).sum()==row.whole
print('Replayed all',len(q),'selected starts.')

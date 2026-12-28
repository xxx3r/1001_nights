"""Post hoc only: 256 new draws for each first-panel admission in sphere d=3, width=8, sd=.2."""
from instrument import *
import pandas as pd
def stress(w):
    f,tr,te=panels(w)
    out=[]
    for arm in arms:
        P=np.load(f'school{w}.npz')[arm+'6decision']
        for idx in np.flatnonzero(P[:,1]):
            # Override the default rule groups with the original source for this start
            i=idx//256;X=np.repeat(te[[idx]],256,axis=0)
            g=Game(w,f,arm,'sphere',X,True)
            j=np.full(256,i,dtype=int)
            M=(f['u'].T@f['P'][:4]@f['u']).transpose(0,2,1)
            for t in range(48):
                g.y[t+1]=g.proj(ref(g.y[t],M,(j+t%2)%4,1))
            g.move=lambda x,t:g.proj(x+np.tanh(x@g.W)@g.V[(i+t%2)%4])
            N=np.random.default_rng([w,704,int(idx)]).normal(size=(49,256,16))
            k=int(P[idx,0]);e=rollout(g,N,3,8,.2,fixed[k])[0]
            out.append(dict(world=w,arm=arm,index=idx,initial_norm=norm(X)[0],choice=fixed[k],forecast=P[idx,2],risk=P[idx,3],n=256,**metrics(e)))
    return out
if __name__=='__main__':
    with mp.Pool(4) as pool:rows=sum(pool.map(stress,worlds),[])
    save('stress.csv',rows)
    df=pd.DataFrame(rows);print(df.groupby(['world','arm']).agg(dict(n='sum',whole='sum',severe='sum',forecast='mean',risk='mean',initial_norm='mean')).to_string())
    print(df[['n','whole','severe']].sum())

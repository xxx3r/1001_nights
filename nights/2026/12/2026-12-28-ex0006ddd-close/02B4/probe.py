"""Post hoc synthetic sensitivity analysis only. No real safety control is changed."""
from trick import *
import pandas as pd
measure=[]
for w in worlds:
    f=load(w)
    for a in arms:
        for m in modes:
            with np.load(f'{w}_{a}_{m}.npz') as d:
                g=Game(w,f,a,m,d['x'],True)
                for case in ('trained','oracle'):
                    x=g.y[0];es=[];cost=[];looks=0
                    for b in range(8):
                        scores=g.feat(x,b)@d['weights'][0] if case=='trained' else g.fork(x,b)
                        k=scores[:,:5].argmin(1)
                        x,e,l=g.window(x,b,k)
                        es.append(e);cost.append(l);looks+=(k>0).sum()
                    E=np.hstack(es);bad=E>.15
                    breach=(E>.30).any(1)
                    whole=(~bad[:,2])&(~bad[:,-1])&(bad.sum(1)<=4)&~breach
                    measure.append([w,a,m,case,whole.sum(),breach.sum(),(~bad[:,-1]).sum(),(~bad).mean(),looks,np.mean(cost)])
df=pd.DataFrame(measure,columns='world arm env case whole breach endpoint time_ok looks cost'.split())
df.to_csv('sensitivity.csv',index=False)
print(df.groupby(['env','case']).agg(dict(whole='sum',breach='sum',endpoint='sum',time_ok='mean',looks='sum',cost='mean')).to_string())

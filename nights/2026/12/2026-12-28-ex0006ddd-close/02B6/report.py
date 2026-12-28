import pandas as pd
import numpy as np
from glob import glob
def read(tag):
    files=sorted(glob(tag+'12*.csv'))
    assert len(files)==8
    return pd.concat(map(pd.read_csv,files),ignore_index=True)
s,r,c,b=map(read,['instrument','mask','curr','brave'])
assert [len(z) for z in [s,r,c,b]]==[2048,224,1536,5120]
def report():
    print('01 whole hits, worst')
    print(s.groupby(['regime','method']).whole.sum().unstack().to_string())
    print(s.groupby(['regime','method']).whole.min().unstack().to_string())
    print('02')
    q=c.groupby(['kind','world','arm']).agg(hits=('hits','sum'),severe=('severe','sum'),worst=('brier','max'),brier=('brier','mean'),risk=('risk_brier','mean'),budget=('samples','sum'))
    assert (q.budget==512).all()
    print(q.groupby('kind').mean().to_string())
    for k in q.index.get_level_values(0).unique():
        d=q.loc[k]-q.loc['uniform']
        print(k,'pooled change, wins on hits/worst/both criteria',d.hits.sum(),(d.hits>0).sum(),(d.worst<0).sum(),((d.worst<0)&(d.hits>=328)).sum())
    print('03')
    print(r.groupby(['geometry','method']).agg({'whole':['min','sum'],'correct':'mean','severe':'sum'}))
    print('04')
    for T in [b[b.tape==1],b[b.tape>1]]:
        v=T.groupby(['policy','world','arm']).sum(numeric_only=True)
        print(v.groupby('policy')[['n','attempt','hits','severe','forgone','other','zero','one','many','upgrade','forecast_success','forecast_severe']].sum().to_string())
        x=v.loc['learned']
        print(pd.DataFrame(dict(coverage=x.attempt/x.n,accuracy=x.hits/x.attempt,risk=x.severe/x.attempt)).agg(['min','max']))
        print('pass',((x.attempt>=.25*x.n)&(x.hits>=.8*x.attempt)&(x.severe<=.05*x.attempt)).sum())
        z=T[T.policy=='learned'].groupby('regime').sum(numeric_only=True)
        print(z[['n','attempt','hits','severe','forgone','zero','one','many','upgrade']].to_string())
if __name__=='__main__':report()

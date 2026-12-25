import pandas as pd
e,c,m=[pd.read_csv(p+'.csv') for p in ['echo','change','codec']]
assert len(e)==8*2*3*7*4 and len(c)==128 and len(m)==256
for df in [e,c,m]:assert not df.isna().any().any()
v=e.groupby(['H','arm','world','mode'])[['live','reset','absolute','clean','dot']].mean()
print(v.groupby(['H','mode']).mean().round(5))
d=v.xs('switch',level='mode')-v.xs('stay',level='mode')
print('lower after switch', (d<0).groupby('H').sum())
print('directed worlds',d.loc[12].round(4))
for a in [c,m]:
    print(a.groupby('method')[['stay','switch','both','delta']].sum())
    print(a.groupby('method')[['stay','switch','both','delta']].min())
    print(a.groupby('method')[['absdelta','cos']].mean())
print(m.groupby('method')[['lost','gain','saturation']].sum())
for df,x,y in [(c,'joint','endpoint'),(m,'protected','foil'),(m,'mixed','pca'),(m,'mixed','identity')]:
    pivot=df.set_index(['method','world','arm','k'])[['stay','switch','both','delta']]
    diff=pivot.loc[x]-pivot.loc[y]
    print(x,y,diff.agg(['min','max','sum']),(diff>0).sum())

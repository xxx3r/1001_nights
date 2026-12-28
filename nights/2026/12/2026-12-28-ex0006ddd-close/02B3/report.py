import pandas as pd
r=pd.read_csv('risk.csv')
s=pd.read_csv('scores.csv')
assert len(r)==128 and len(s)==1344
assert (s.never+s.recovered==s.hits).all()
assert (s.never+s.first_third+s.middle+s.late==1024).all()
q=r.groupby(['arm','world'])[['base','brier']].mean()
print(q, (q.brier<q.base).sum())
print(r.groupby('H').mean(numeric_only=True),r.mean(numeric_only=True))
print('pooled percent')
print((s.groupby(['sensor','method','H']).hits.mean().unstack()/10.24).round(3))
print('worst')
print(s.groupby(['sensor','method','H']).hits.min().unstack())
h=s[s.sensor=='half']
print(h[h.H==48].groupby('method').sum(numeric_only=True).T.to_string())
for a,b in [('trained','hard'),('trained','scalar'),('policy','two'),('policy','four'),('policy','trained'),('policy','random')]:
    tab=h.pivot(index=['world','arm','H'],columns='method',values='hits')
    diff=tab[a]-tab[b]
    print(a,b,diff.min(),diff.max(),(diff>=52).sum())

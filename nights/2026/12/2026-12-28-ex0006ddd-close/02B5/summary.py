import pandas as pd,numpy as np
from glob import glob
def read(name):
    files=sorted(glob(name+'12*.csv'))
    assert len(files)==8
    return pd.concat(map(pd.read_csv,files),ignore_index=True)
s=read('sense');p=read('plan');v=read('version');u=read('mirror');c=read('blend');d=read('shoot')
assert len(s)==1952 and len(p)==256 and len(u)==112 and len(c)==768 and len(d)==256
assert (s[(s.d==1)&(s.width==16)&(s.noisy==0)].whole==1024).all()
print(s.groupby(['env','width','noisy','d']).agg({'whole':['min','sum'],'before':'sum','bytes':'mean'}).to_string())
print(c.groupby(['env','d','sd','alpha']).whole.agg(['min','sum']).to_string())
print(p.groupby(['env','depth','rnd']).agg({'whole':['min','sum'],'severe':'sum','stop':'sum','cost':'mean','visits':'mean','cpu':'sum'}).to_string())
print(d.groupby(['mode','multi']).agg({'whole':'sum','relaxed':'sum','gap':'mean','avg':'mean','cpu':'sum'}))
print(v.sum())
print(u.groupby('kind').agg({'hits':['sum','min'],'changed':'sum','changed_hits':'sum','other_hits':'sum','brier':'mean','worst':'mean','gain':'sum','gain_positive':'sum','earlier':'sum','regret':'mean'}).to_string())
for col in ['hits','brier','worst']:
    t=u.pivot(index=['world','arm'],columns='kind',values=col)
    print(col,((t.sub(t.uniform,axis=0))*(1 if col=='hits' else -1)>0).sum().to_dict())
r=read('reach')
assert len(r)==32768 and set(r.final)=={'yes','no'}
print(pd.crosstab([r.env,r.status],r.final))
print(pd.crosstab([r.env,r.world,r.arm],r.final))
print('nodes',r.groupby('env').nodes.sum())
for w in range(12101,12109):
    h=np.load(f'plan{w}.npz')
    for row in p[p.world==w].itertuples():
        flags=np.unpackbits(h[f'{row.arm}_{row.env}_{row.depth}_{row.rnd}hits'])>0
        truth=r[(r.env==row.env)&(r.world==w)&(r.arm==row.arm)].sort_values('index').final.to_numpy()=='yes'
        assert not (flags&~truth).any() and flags.sum()==row.whole
    f=np.load(f'mirror{w}.npz')
    for a in ('DI','EI'):
        label=f[a+'labels'][:,:,0];actual=f[a+'actual']
        assert (label!=actual[:,None]).sum()==u[(u.arm==a)&(u.world==w)&(u.kind=='uniform')].changed.item()

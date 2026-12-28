# Post hoc descriptive comparisons only, no parameter changes.
import numpy as np
arms='ABCDEFG'
ds={a:[] for a in arms}
masks=[]
matrix=[]
for w in range(6101,6109):
    f=np.load(str(w)+'.npz')
    tr=f['train'];te=f['test']
    u=f['U']
    for i in range(4):
        seen={tuple(x) for x in tr[i,:,0]}
        masks.extend([tuple(x) in seen for x in te[i,:,0]])
        true=(u.T@f['P'][i]@u).T
        matrix.append(np.linalg.norm(f['G0'][i]-true)/np.linalg.norm(true))
    for a in arms:
        p=f[a+'pred']
        y=te[:,:,-p.shape[2]:]
        err=np.linalg.norm(p-y,axis=-1)/np.maximum(1,np.linalg.norm(y,axis=-1))
        ds[a].append(err.reshape(-1,p.shape[2]))
mask=np.array(masks)
print('Repeated train inputs on test panel with identical rule',sum(mask),'of',len(mask))
print('Relative G matrix error: min, median, max',np.percentile(matrix,[0,50,100]))
for a in arms:
    ds[a]=np.vstack(ds[a])
    e=ds[a]
    print(a,'step median',np.median(e,axis=0),'unseen hits',sum(e[~mask,-1]<=.15),'of',sum(~mask),'all steps hit',sum((e<=.15).all(1)))
for a in 'CDE':
    print(a,'lower errors than B',np.sum(ds[a]<ds['B'],axis=0),'both correct, B only, candidate only, neither',np.bincount(2*(ds['B'][:,-1]>.15)+(ds[a][:,-1]>.15)))

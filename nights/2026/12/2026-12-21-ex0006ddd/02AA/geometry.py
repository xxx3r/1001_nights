"""Post hoc identity checks on saved predictions. Does not change gates."""
import numpy as np,json
p=json.load(open('selection.json'))
for a in ('DO','EO','BO','DI','EI'):
    gaps=[]
    ort=[]
    for w in range(12101,12109):
        f=np.load(f'{w}.npz')
        k=a+str(p[a])
        u=f[k+'0']
        r=f[k+'z']-f['truth']@u
        e=f[k+'pred']-f['truth']
        gaps.append(np.max(np.abs((r**2).sum(-1)-(e**2).sum(-1))))
        ort.append(np.max(np.abs(u.T@u-np.eye(16))))
    print(a,'maximum component orthogonality gap',max(ort),'max squared-error discrepancy',max(gaps))
    if a.endswith('O'): assert max(gaps)<1e-9

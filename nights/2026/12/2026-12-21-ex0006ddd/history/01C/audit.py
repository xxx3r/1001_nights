import numpy as np,json
for w in range(7101,7103):
    assert max(np.load(f'{w}.npz')['grad'])<1e-6
for w in range(8101,8109):
    f=np.load(f'{w}.npz')
    rows=json.load(open(f'{w}.json'))
    for a in 'ABCDEFG':
        for i,m in enumerate(f[a]):
            u=f['U']
            ref=u.T@f['P'][i].T@u
            err=np.sqrt(np.sum((m-ref)**2)/np.sum(ref**2))
            assert abs(rows[a]['matrix'][i]-err)<1e-12
            assert (err<=.01)==(a in 'ADFG')
    assert rows['G']['hits']-rows['B']['hits']>=52
    assert all(rows[a]['hits']==1024 for a in 'ADFG')
    print(w,'PASS, 28 parameter errors checked, 4 qualifying arms')

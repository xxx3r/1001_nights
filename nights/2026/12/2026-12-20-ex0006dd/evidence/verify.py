import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,math,json
rows=json.load(open('results.json'))['rows']
assert [(r['world'],r['stage']) for r in rows]==[(701,1),(701,2),(702,1),(702,2)]
def mv(m,x):return [sum(a*b for a,b in zip(row,x)) for row in m]
def teacher(x,u,p):
    for _ in range(3):
        t=mv(u,x)
        y=mv(u.T,[t[i]*sign for i,sign in p])
        x=[v+.35*math.tanh(z) for v,z in zip(x,y)]
    return x
def predict(w,s,x,j):
    f=np.load(f'{w}-{s}.npz')
    W,b,V,c,T,d=[f[k] for k in f.files]
    def net(x):
        h=np.tanh(W[:16].T@x.T+W[16+j][:,None]+b[:,None])
        return T.T@np.tanh(V.T@h+c[:,None])+d[:,None]
    return x+(net(x)-net(x*0)).T
passed=True
for row in rows:
    w,s=row['world'],row['stage']
    f=np.load(f'{w}-data.npz')
    u=f['u']
    val=f['val'][:4*s]
    if s==2:
        for j,m in enumerate(f['P']):
            p=[(abs(a).argmax(),int(a.sum())) for a in m]
            for a in val[j]:
                assert max(abs(a[16:32]-teacher(a[:16],u,p)))<1e-10
    for key,t in [('initial',0),('trained',s)]:
        y=np.array([predict(w,t,a[:,:16],j) for j,a in enumerate(val)])
        if t:assert abs(y.reshape(-1,16)-np.load(f'{w}-{s}-pred.npy')).max()<1e-8
        target=val[:,:,16:32]
        e=((y-target)**2).sum(2)/np.maximum(1,(target**2).sum(2))
        assert np.isfinite(e).all()
        counts=(e<=.15**2).sum(1)
        assert counts.tolist()==row[key]['per_rule'] and sum(counts)==row[key]['hits']
        passed &= bool(e.size*.8<=sum(counts) if t else sum(counts)<=e.size*.5)
        print(w,s,key,counts.tolist(),sum(counts),e.size,'median',round(np.median(np.sqrt(e)),4))
print('Replay verified. DD-00 accuracy gate',passed)

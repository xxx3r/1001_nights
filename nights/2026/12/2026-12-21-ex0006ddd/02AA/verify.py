import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,time,sys
def check(w):
    f=np.load(f'{w}.npz')
    u=f['u']
    for i in range(4):
        assert len(set(map(tuple,np.vstack([f['X'][i],f['test'][i]]))))==len(f['X'][i])+len(f['test'][i])
        for name,label in [('X','Y'),('test','truth')]:
            x=f[name][i]
            for k in range(3):
                x=x+.35*np.tanh((x@u.T@f['P'][i].T)@u)
                assert abs(x-f[label][i,:,k]).max()<1e-8
    times={}
    for key in f.files:
        if not key.endswith('pred'):continue
        start=time.process_time()
        a=key[:-4]
        hits=[]
        for i in range(4):
            x=f['test'][i].T
            if a!='R':
                U,L,W,G,V=[f[a+str(k)] for k in range(5)]
                z=U.T@x
            for k in range(3):
                if a=='R':x=x+.35*np.tanh(f['M'][i].T@x)
                else:
                    h=W.T@z
                    g=G[i,:,None]
                    z=z+V.T@(np.tanh(h+g) if a[0] in 'ACF' else np.tanh(h)*g)
                    x=L.T@z
                    assert np.max(abs(z.T-f[a+'z'][i,:,k]))<1e-8
                assert np.max(abs(x.T-f[key][i,:,k]))<1e-8
            y=f['truth'][i,:,-1]
            hits.append(int((((x.T-y)**2).sum(1)<=.0225*np.maximum(1,(y*y).sum(1))).sum()))
            if a!='R':
                restored=np.linalg.solve(U.T,z).T
                assert int((((restored-y)**2).sum(1)<=.0225*np.maximum(1,(y*y).sum(1))).sum())==f[a+'swap'][i]
                assert np.max(abs(restored@U-z.T))<1e-8
        assert np.array_equal(hits,f[a+'hits'])
        times[a]=time.process_time()-start
    return times
if __name__=='__main__':
    for w in sys.argv[1:]:print(w,check(w))

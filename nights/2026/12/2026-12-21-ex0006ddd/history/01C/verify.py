import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,time,sys
def verify(w):
    f=np.load(f'{w}.npz')
    U=f['U']
    times={}
    for j in range(4):
        assert len(set(map(tuple,np.vstack([f['x'][j],f['test'][j]]))))==len(f['x'][j])+len(f['test'][j])
        for key,states in [('x','tr'),('test','true')]:
            x=f[key][j]
            for k in range(3):
                x=x+.35*np.tanh(((x@U.T)@f['P'][j].T)@U)
                assert np.max(abs(x-f[states][j,:,k]))<1e-8
    for arm in 'ABCDEFG':
        start=time.process_time()
        hits=[]
        for j,m in enumerate(f[arm]):
            x=f['test'][j].T
            for k in range(3):
                x=x+.35*np.tanh(m.T@x)
                assert np.max(abs(x.T-f[arm+'pred'][j,:,k]))<1e-8
            y=f['true'][j,:,-1]
            hits.append(int((((x.T-y)**2).sum(1)<=.0225*np.maximum(1,(y*y).sum(1))).sum()))
        assert np.array_equal(hits,f[arm+'hits'])
        times[arm]=time.process_time()-start
    return times
if __name__=='__main__':
    for w in sys.argv[1:]:print(w,verify(w))

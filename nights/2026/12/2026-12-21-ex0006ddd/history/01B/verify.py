import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import time,numpy as np,sys
def verify(w):
    f=np.load(f'{w}.npz')
    U=f['U']
    for key in ('train','test'):
        for i,t in enumerate(f[key]):
            x=t[:,0]
            for k in range(3):
                x=x+.35*np.tanh(((x@U.T)@f['P'][i].T)@U)
                assert np.max(abs(t[:,k+1]-x))<1e-8
    times={}
    for a in 'ABCDEFG':
        start=time.process_time()
        hits=[]
        for i,t in enumerate(f['test']):
            x=t[:,0]
            for k in range(1 if a in 'AF' else 3):
                if a=='G':x=x+.35*np.tanh(x@f['G0'][i])
                elif a=='F':x=x@f['F0'][i]
                else:
                    W,b,V,c,T,d=[f[a+str(n+(6*k if a=='C' else 0))] for n in range(6)]
                    def hidden(h):return np.tanh((np.tanh(h@W[:16]+b)*W[16+i])@V+c)
                    x=x+(hidden(x)-hidden(np.zeros((1,16))))@T
                assert np.max(abs(f[a+'pred'][i,:,k]-x))<1e-8
            target=t[:,-1]
            hits.append(int((((x-target)**2).sum(1)<=.0225*np.maximum(1,(target**2).sum(1))).sum()))
        assert np.array_equal(hits,f[a+'hits'])
        times[a]=time.process_time()-start
    return times
if __name__=='__main__':
    for w in sys.argv[1:]: print(w,verify(w))

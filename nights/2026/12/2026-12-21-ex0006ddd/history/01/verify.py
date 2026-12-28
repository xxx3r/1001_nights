import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np,time,sys,json
def verify(w):
    f=np.load(f'{w}.npz')
    u=f['u']
    res={}
    for a in 'A B Pad C Ct D E F R T'.split():
        start=time.process_time()
        n=0
        for i,t in enumerate(f['test']):
            x=t[:,:16]
            y=t[:,16:32]
            if a=='T':
                p=x.copy()
                for _ in range(3):p=p+.35*np.tanh(((p@u.T)@f['P'][i].T)@u)
                assert abs(p-y).max()<1e-8
            elif a in ('R','F'):
                h=np.hstack([x,np.tanh(x),np.tanh(x+x)]) if a=='R' else x
                p=h@f[a+str(i)]
            elif a=='D':
                mat=sum(f['D0'][i,k]*f['D1'][k].reshape(16,16) for k in range(4))
                p=x+x@mat
                flat=np.kron(np.eye(4)[i:i+1],x)@(f['D0']@f['D1']).reshape(64,16)
                assert np.max(abs(flat+x-p))<1e-8
            elif a in ('C','Ct'):
                h=x@f[a+'0']
                if a=='Ct':h=np.tanh(h)
                p=x+h@(np.diag(f[a+'1'][i])@f[a+'2'])
            else:
                off=6*i if a=='E' else 0
                W,b,V,c,T,d=[f[a+str(off+k)] for k in range(6)]
                def hidden(z):
                    h=z@W[:16]+b
                    if a=='B':h=np.tanh(h)*W[16+i]
                    elif a=='E':h=np.tanh(h)
                    else:h=np.tanh(h+W[16+i])
                    return np.tanh(h@V+c)
                p=x+(hidden(x)-hidden(np.zeros((1,16))))@T
            assert abs(p-f[a+'out'][i]).max()<1e-8
            n+=int((((y-p)**2).sum(1)<=.0225*np.maximum(1,(y*y).sum(1))).sum())
        assert n==int(f[a+'hits'])
        res[a]=time.process_time()-start
    return res
if __name__=='__main__':
    for w in sys.argv[1:]:print(w,verify(w))

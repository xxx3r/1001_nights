# Secondary post hoc squared-error decomposition. No fitting or new examples.
from report import *
for a in ['BH','DH','EH']:
    total=np.zeros(5)
    for w in worlds:
        f=np.load(str(w)+'.npz')
        name=cell(a)
        U,L=f[name+'0'],f[name+'1']
        target=f['truth'][:,:,-1]
        z=f[name+'z'][:,:,-1]
        pred=f[name+'pred'][:,:,-1]
        read=z@np.linalg.inv(U)
        scale=np.maximum(1,np.linalg.norm(target,axis=-1,keepdims=True))
        err=(read-target)/scale
        offset=(pred-read)/scale
        cross=2*np.sum(err*offset,axis=-1)
        extra=np.sum(offset**2,axis=-1)
        old=np.linalg.norm((pred-target)/scale,axis=-1)
        new=np.linalg.norm(err,axis=-1)
        assert np.max(abs(old**2-new**2-extra-cross))<1e-10
        total+=np.array([np.sum((old>.15)&(new<=.15)),np.sum((old<=.15)&(new>.15)),np.sum(new<old),extra.sum(),cross.sum()])
    print(a,'gained/lost/lower error',total[:3],'mean offset power & cross',total[3:]/8192)

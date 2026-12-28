# Descriptive only, no fitting or new queries
from qualify import *
for w in [701,702]:
    f=np.load(f'{w}-data.npz')
    for s in [1,2]:
        for group in range(s):
            for name in ['tr','val']:
                data=f[name][4*group:4*group+4].reshape(-1,33)
                y=data[:,16:32]
                e=np.linalg.norm(forward(load(f'{w}-{s}.npz'),data)-y,axis=1)/np.maximum(1,np.linalg.norm(y,axis=1))
                print(w,s,['old','new'][group],name,int(sum(e<=.15)),len(e),round(float(np.median(e)),4))
                if name=='val' and group==0:
                    if s==1:old=e
                    else:print('old errors increased',int(sum(e>old)),'of',len(e),'hits retained',int(sum((old<=.15)&(e<=.15))))

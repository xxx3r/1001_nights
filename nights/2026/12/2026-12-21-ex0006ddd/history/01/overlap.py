import numpy as np
a=[]
for w in range(4101,4109):
 f=np.load(str(w)+'.npz')
 y=f['test'][:,:,16:32]
 e=[np.linalg.norm(f[k+'out']-y,axis=2)/np.maximum(1,np.linalg.norm(y,axis=2)) for k in ['B','F','A']]
 a.append(e)
b,l,c=np.array(a).transpose(1,0,2,3).reshape(3,-1)
print('hit overlap B and F, B only, F only, neither',np.bincount(2*(b>.15)+(l>.15)))
print('median normalized errors B,F,A',np.median([b,l,c],axis=1))
print('error correlation',np.corrcoef(b,l)[0,1])

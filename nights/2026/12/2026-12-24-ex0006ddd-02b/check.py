from run import *
def count(p,y):
    return int((((p-y)**2).sum(1)<=.0225*np.maximum(1,(y*y).sum(1))).sum())
for w in worlds:
    f=dict(np.load(f'{w}.npz'));r=json.load(open(f'{w}.json'))
    old=np.load(base/f'{w}.npz')
    for i in range(4):
        ids=slice(i*256,(i+1)*256)
        x=f['x'][ids];d=f['d'][ids];u=f['u']
        assert len(set(map(tuple,np.vstack([x,old['X'][i],old['test'][i]]))))==1024
        assert np.allclose(np.linalg.norm(d,axis=1),1)
        def teacher(z,j,n):
            for _ in range(n):z=z+.35*np.tanh(z@u.T@f['P'][j].T@u)
            return z
        def delete(z):
            c=z.copy();c[:,0]=0
            return c
        s=(i+1)%4
        for k in [1,2]:
            n=3-k;t=teacher(x,i,k)
            targets=[teacher(t,i,n),teacher(t,s,n),teacher(t+d,i,n),teacher(t+d,i,n),teacher(t,i,n),teacher(delete(t),s,n)]
            for a in names:
                tag=a+str(k)
                if a=='R':
                    def calc(z,j,n):
                        for _ in range(n):z=z+.35*np.tanh(z@f['analytic'][j])
                        return z
                    decode=lambda z:z
                else:
                    U,L,W,G,V=[f[a+'p'+str(m)] for m in range(5)]
                    H=np.linalg.inv(U)
                    def calc(z,j,n):
                        for _ in range(n):z=z+np.tanh(z@(U@W))@(G[j,:,None]*V@H)
                        return z
                    decode=lambda z:z@(U@L)
                p=calc(x,i,k)
                for b,Y,start,rule in zip(['stay','switch','reset','live','clean','project'],targets,[p,p,t+d,p+d,t,delete(p)],[i,s,i,i,i,s]):
                    pred=decode(calc(start,rule,n))
                    assert np.max(abs(pred-f[tag+b][ids]))<1e-8
                    assert np.max(abs(Y-f[str(k)+b][ids]))<1e-8
                    assert count(pred,Y)==r[tag][b]['rule'][i]
    print(w,'verified')

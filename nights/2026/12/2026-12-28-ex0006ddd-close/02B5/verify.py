from surf import *
import pandas as pd
def check(w):
    f=load(w)
    with np.load('sense%d.npz'%w) as data:
        x=data['x']
        assert np.array_equal(x,fixtures(w)[1])
        for a in arms:
            U,L,W,G,V=params(f,a)
            for m in ('cap','sphere'):
                g=game(w,f,a,m,x)
                for d,width,noise,alpha in [(6,16,0,1),(3,8,0,1),(2,8,0,1),(3,16,0,1),(1,16,1,1),(1,16,1,.25)]:
                    good=[]
                    for i in range(4):
                        sl=slice(i*256,(i+1)*256);z=x[sl]@U
                        def proj(u):
                            r=np.linalg.norm(u,axis=1)
                            return u*((g.n0[sl] if m=='sphere' else np.minimum(6,r))/r)[:,None]
                        mask=[]
                        for t in range(1,49):
                            j=(i+(t-1)%2)%4
                            v=proj((z+np.tanh(z@W)*G[j]@V)@L)
                            if t%d==0:
                                h=(t//d-1)%2*(16-width)
                                sub=slice(h,h+width)
                                v[:,sub]=(1-alpha)*v[:,sub]+alpha*(g.y[t,sl,sub]+noise*g.full[t,sl,sub])
                                v=proj(v)
                            z=v@U
                            mask.append(((v-g.y[t,sl])**2).sum(1)/(g.scale[sl]**2))
                        q=np.stack(mask,1)
                        good.extend((q[:,2]<=.0225)&(q[:,-1]<=.0225)&(q.max(1)<=.09)&((q>.0225).sum(1)<=4))
                    if alpha==1:assert np.array_equal(np.packbits(good),data[a+m+f'{d}_{width}_{noise}'])
                    else:
                        table=pd.read_csv(f'blend{w}.csv')
                        assert sum(good)==table[(table.env==m)&(table.arm==a)&(table.sd==.2)&(table.d==1)&(table.alpha==.25)].whole.item()
    print(w,'verified',flush=True)
if __name__=='__main__':
    with mp.Pool(4) as pool:pool.map(check,worlds)

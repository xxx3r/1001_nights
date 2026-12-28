from run import *
def independent(f,a,x,rule,N,k,period,mult=1):
    U,L,W,G,V=params(f,a)
    scale=np.linalg.norm(x,axis=1,keepdims=True)
    def proj(y):return y*(scale/np.linalg.norm(y,axis=1,keepdims=True))
    y=z=x;tr=[]
    for t in range(48):
        j=(rule+t%2)%4
        y=proj(y+.35*np.tanh(y@f['M'][j]))
        z=proj(z+((np.tanh((z@U)@W)*G[j])@V)@L)
        if (t+1)%period==0:
            h=((t+1)//period+1)%2*8
            gain=np.take([0.,1.,.25,.5,25/41],k)*mult
            z[:,h:h+8]+=(y+.2*N[t+1]-z)[:,h:h+8]*gain[:,None]
            z=proj(z)
        tr.append(np.linalg.norm(z-y,axis=1)/scale.ravel())
    return np.array(tr).T
def verify(w):
    z=np.load(f'panel{w}.npz');f=load(w);s=np.load(f'school{w}.npz')
    results=[];diff=0
    for a in arms:
        x=z['test'];k,go=choose(preds(x,s,a)[6]);E=z[a+'1E'];N=noise(w,len(x),711)
        assert np.array_equal(np.flatnonzero(go),z[a+'newids'])
        for i in range(4):
            sl=slice(256*i,256*i+256)
            for period,col in [(1,4),(3,0)]:
                e=independent(f,a,x[sl],i,N[:,sl],k[sl],period)
                diff=max(diff,abs(E[sl,col]-e).max())
                assert np.array_equal(qualify(e),whole(z[a+'1V'][sl,col]))
        for ww,aa,j in [(12103,'DI',610),(12108,'EI',72)]:
            if (w,a)!=(ww,aa):continue
            xx=np.repeat(x[[j]],1024,axis=0);kk=np.repeat(k[j],1024);nn=noise(w,1024,714)
            for period in [3,1]:
                for mult in [1,.75,.5,.25]:
                    e=independent(f,a,xx,j//256,nn,kk,period,mult)
                    results.append(dict(w=w,a=a,j=j,plan=fixed[k[j]],period=period,mult=mult,wins=qualify(e).sum(),entry=(e[:,2]<=.15).sum(),landing=(e[:,-1]<=.15).sum(),severe=(e.max(1)>.3).sum()))
    assert diff<1e-6
    print(w,diff,flush=True)
    return results
if __name__=='__main__':
    with mp.Pool(4) as pool:rows=sum(pool.map(verify,worlds),[])
    df=pd.DataFrame(rows);print(df.to_string());df.to_csv('examples.csv',index=False)
    old=pd.read_csv('stress.csv');new=pd.read_csv('stress7.csv')
    assert len(old.merge(new[new.group=='dev'],left_on=['world','arm','index'],right_on=['world','arm','idx'],validate='1:1'))==53

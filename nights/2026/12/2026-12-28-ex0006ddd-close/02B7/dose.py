from check import *
def stress_gain(w):
    z=np.load(f'panel{w}.npz');f=load(w);s=np.load(f'school{w}.npz');rows=[]
    for a in arms:
        x=z['test'];k,go=choose(preds(x,s,a)[6]);ids=np.flatnonzero(go)
        if len(ids)==0:continue
        labels=ids//256;b=max(np.bincount(labels));N=noise(w,4*b*64,713)
        for i in np.unique(labels):
            idx=ids[labels==i];u=np.repeat(idx,64);nn=N[:,64*b*i:64*b*i+len(u)]
            for period in [3,1]:
                for mult in [1,.75,.5,.25]:
                    E=independent(f,a,x[u],i,nn,k[u],period,mult)
                    for j,e in zip(idx,E.reshape(-1,64,48)):
                        v=z[a+'new'][np.searchsorted(ids,j)]
                        base=whole(v[:,0]);t=qualify(e)
                        if mult==1:assert np.array_equal(t,whole(v[:,int(period==1)]))
                        rows.append(dict(w=w,a=a,j=j,period=period,mult=mult,wins=t.sum(),entrylost=(v[:,0,1]&(e[:,2]>.15)).sum(),landlost=(v[:,0,2]&(e[:,-1]>.15)).sum(),lost=(base&~t).sum(),rescued=(~base&t).sum(),bad=(e.max(1)>.3).sum()))
    return rows
if __name__=='__main__':
    df=pd.DataFrame(sum(map(stress_gain,worlds),[]));df.to_csv('dose.csv',index=False)
    print(df.groupby(['period','mult']).sum(numeric_only=True).to_string())

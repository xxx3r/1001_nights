from instrument import *
def exercise(w):
    f,tr,te=panels(w)
    r=np.random.default_rng([w,608])
    # two channels per coordinate, independent fixed shuffle per pair
    truth=r.integers(0,2,16);arbitrary=r.integers(0,2,16)
    rows=[];out=dict(truth=truth,arbitrary=arbitrary)
    for m in ('sphere','cap'):
        cal=Game(w,f,'DI',m,tr,False)
        target=cal.y[1]
        signal=target+.2*noise(w,len(tr),0)[1]
        distract=signal[r.permutation(len(tr))]
        bank=np.where((np.arange(2)[:,None]==truth)[:,None,:],signal,distract)
        corr=np.array([[np.corrcoef(target[:,i],bank[k,:,i])[0,1] for i in range(16)] for k in range(2)])
        learned=corr.argmax(0)
        out[m+'corr']=corr
        # independent held-out permutation of sensor rows, nuisance matched in marginal distribution
        perm=r.permutation(len(te))
        out[m+'perm']=perm
        for a in arms:
            g=Game(w,f,a,m,te,True)
            sensed=g.y+.2*noise(w,len(te),1)
            for name in ['oracle','learned','arbitrary','all','active','alternating','random']:
                rng=np.random.default_rng([w,609]);age=np.zeros_like(te);z=te;es=[];used=[]
                width=32 if name=='all' else 8 if name in ('active','alternating','random') else 16
                selected={'arbitrary':arbitrary,'oracle':truth}.get(name,learned)
                for t in range(1,49):
                    old=z;z=g.move(z,t-1);age+=1
                    if name=='alternating':indices=np.broadcast_to(np.arange(8)+8*((t-1)%2),(len(z),8))
                    elif name in ('active','random'):
                        priority=age+4*abs(z-old) if name=='active' else rng.random(z.shape)
                        indices=np.argsort(-priority,axis=1)[:,:8]
                    else:indices=np.broadcast_to(np.arange(16),z.shape)
                    j=np.arange(len(z))[:,None]
                    donor=np.where(selected[indices]==truth[indices],j,perm[j])
                    obs=sensed[t,donor,indices] if name!='all' else (sensed[t]+sensed[t,perm])/2
                    z[j,indices]+=.25*(obs-z[j,indices])
                    z=g.proj(z);age[j,indices]=0
                    if name=='active':used.append(indices.astype('u1'))
                    es.append(norm(z-g.y[t])/g.scale)
                e=np.stack(es,1)
                if name=='active':out[m+a+'query']=np.stack(used)
                out[m+a+name]=np.packbits(qualify(e))
                rows.append(dict(world=w,arm=a,geometry=m,method=name,width=width,bytes=48*8*width,correct=(selected==truth).sum() if name!='all' else '',**metrics(e)))
    np.savez_compressed(f'mask{w}.npz',**out);save(f'mask{w}.csv',rows)
if __name__=='__main__':
    with mp.Pool(4) as pool:pool.map(exercise,worlds)

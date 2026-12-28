from mirror import *
def control(w):
    f,x=fixtures(w);rows=[];ver=[]
    for a in arms:
        weights=np.load(f'policies/{w}_{a}_sphere.npy')
        A=sample(game(w,f,a,'sphere',start(f,w,False),False),weights,[w,508,0])
        B=sample(game(w,f,a,'sphere',x,True),weights,[w,508,1])
        ix,_,_=fit(A,'uniform',[w,509])
        same=lambda data:(data[1][:,:,0]!=data[1][:,:,1])
        train=same(A)[ix].flatten().astype(float)
        target=same(B).flatten()
        forecast=np.clip(B[0][:,:,:53].reshape(-1,53)@ridge(A[0][ix,:,:53].reshape(-1,53),train),0,1)
        ver.append(dict(world=w,arm=a,shift=target.sum(),hit=((forecast>.5)==target).sum(),base=((train.mean()>.5)==target).sum(),brier=((target-forecast)**2).mean(),prior=((target-train.mean())**2).mean()))
        for m in ('cap','sphere'):
            g=game(w,f,a,m,x)
            for d in [1,3,6]:
                for alpha in [1,.25,.5,25/41]:
                    for sd in [.20,.05]:
                        z=x;es=[]
                        for t in range(1,49):
                            z=g.move(z,t-1)
                            if t%d==0:z=g.proj(z+alpha*(g.y[t]+g.full[t]*(sd/.20)-z))
                            es.append(norm(z-g.y[t])/g.scale)
                        rows.append(dict(world=w,arm=a,env=m,d=d,alpha=alpha,sd=sd,**metrics(np.stack(es,1))))
    save(f'blend{w}.csv',rows);save(f'version{w}.csv',ver)
if __name__=='__main__':
    with mp.Pool(4) as pool:pool.map(control,worlds)

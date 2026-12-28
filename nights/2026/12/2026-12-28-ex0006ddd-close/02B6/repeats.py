from instrument import *
# equal 16 starts from each rule and type; tape 1 is the untouched primary test
ix=np.arange(1024).reshape(8,128)[:,:16].flatten()
def replay(w):
    f,_,x=panels(w);x=x[ix]
    rec=dict(ix=ix)
    for a in arms:
        sims={m:Game(w,f,a,m,x,True) for m in ('sphere','cap')}
        for tape in range(2,6):
            N=noise(w,len(x),tape)
            rec[a+str(tape)]=np.array([[label(rollout(sims[m],N,d,width,sd,name)[0]) for name in fixed] for m,d,width,sd in grid]).transpose(0,2,1,3)
    np.savez_compressed(f'repeat{w}.npz',**rec)
if __name__=='__main__':
    with mp.Pool(4) as pool:pool.map(replay,worlds)

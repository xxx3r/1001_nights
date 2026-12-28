from instrument import *
w=12107
f,_,x=panels(w)
g=Game(w,f,'DI','sphere',np.repeat(x[[84]],1024,0),True)
N=np.random.default_rng([w,704,84]).normal(size=(49,256,16))
N=np.concatenate([N]*4,axis=1)
rows=[]
for d,width,sd in [(3,8,.20),(1,8,.20),(3,16,.20),(1,16,.20),(3,8,.05),(1,16,.05)]:
    for name in fixed:
        e=rollout(g,N,d,width,sd,name)[0][:256]
        rows.append(dict(d=d,width=width,sd=sd,strategy=name,**metrics(e)))
        if (d,width,sd,name)==(3,8,.2,'variance'):
            assert qualify(e).sum()==0 and (e.max(1)>.30).sum()==142
            np.save('witness.npy',e)
save('witness.csv',rows)

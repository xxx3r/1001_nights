from surf import *
def expand(g,x,b):
    h=8*(b%2);sl=slice(h,h+8)
    first=[]
    for l in (0,1):
        x=g.move(x,l)
        first.append(norm(x-g.y[6*b+l+1])/g.scale)
    def correct(v,l,alpha):
        t=6*b+l+1
        u=v.copy()
        u[:,sl]+=alpha*(g.y[t,:,sl]+g.noise[t]-u[:,sl])
        return g.proj(u)
    def finish(v,e,l,look=True):
        for t in range(l,6):
            v=g.move(v,t)
            e.append(norm(v-g.y[6*b+t+1])/g.scale)
        e=np.stack(e,1)
        return v,e,(e>.15).mean(1)+.5*np.minimum(e/.30,1).mean(1)+(e.max(1)>.30)+.05*look
    early=[]
    for alpha in (1.,25/41):
        v=correct(x,1,alpha)
        early.append(finish(v,[first[0],norm(v-g.y[6*b+2])/g.scale],2))
    wait=finish(x,first.copy(),2,False)
    v=g.move(x,2);first.append(norm(v-g.y[6*b+3])/g.scale);v=g.move(v,3)
    late=[]
    for alpha in (1.,25/41):
        u=correct(v,3,alpha)
        late.append(finish(u,first+[norm(u-g.y[6*b+4])/g.scale],4))
    return [wait,early[0],late[0],early[1],late[1]]
def search(g,depth,random,w):
    n=g.n;rng=np.random.default_rng([w,depth,507])
    live=[(g.y[0],np.zeros((n,0)),np.zeros(n),np.empty((n,0),int))]
    visits=0
    for b in range(8):
        candidates=[]
        for x,past,value,history in live:
            for i,(u,e,loss) in enumerate(expand(g,x,b)):
                candidates.append((u,np.c_[past,e],value+loss,np.c_[history,np.full(n,i)]));visits+=1
        X,E,V,H=[np.stack(z) for z in zip(*candidates)]
        end=(b+1)%depth==0
        dead=(E[:,:,2]>.15)|((E>.15).sum(2)>4)|(E.max(2)>.30)
        if b==7:dead|=E[:,:,-1]>.15
        score=rng.random(V.shape) if random and not end else 100*dead+V
        live=[tuple(arr[idx,np.arange(n)] for arr in (X,E,V,H)) for idx in score.argsort(axis=0,kind='stable')[:1 if end else 3]]
    _,e,v,k=live[0]
    return e,v,k,visits
def work(w):
    f,x=fixtures(w);rows=[];out={}
    for a in arms:
        for m in ['cap','sphere']:
            g=game(w,f,a,m,x)
            for depth in [0,1,2,4,8]:
                for rnd in range(1+(depth>1)):
                    c=time.process_time()
                    if depth:
                        e,v,k,vis=search(g,depth,rnd,w)
                    else:
                        z=x;hist=[];alive=np.ones(len(x),bool)
                        for b in range(8):
                            choice=g.fork(z,b).argmin(1);choice[~alive]=5;alive&=choice!=5
                            z=g.window(z,b,choice)[0];hist.append(choice)
                        k=np.stack(hist,1);vis=40
                    z=x;errors=[];cost=0
                    for b in range(8):
                        z,t,l=g.window(z,b,k[:,b]);errors.append(t);cost=cost+l
                    replay=np.hstack(errors)
                    if depth:
                        assert abs(replay-e).max()<1e-8 and np.allclose(cost,v)
                    e=replay;valid=np.repeat(k!=5,6,1)
                    tag=f'{a}_{m}_{depth}_{rnd}'
                    out[tag]=k.astype('i1');out[tag+'hits']=np.packbits(qualify(e)&valid[:,-1])
                    rows.append(dict(world=w,arm=a,env=m,depth=depth,rnd=rnd,visits=vis,cpu=time.process_time()-c,
                      whole=(qualify(e)&valid[:,-1]).sum(),severe=((e>.30)&valid).any(1).sum(),stop=(~valid[:,-1]).sum(),cost=cost.mean()/8,looks=(times[k]>0).sum()))
            print(w,a,m,flush=True)
    save(f'plan{w}.csv',rows);np.savez(f'plan{w}.npz',**out)
if __name__=='__main__':
    with mp.Pool(4) as pool:pool.map(work,worlds)

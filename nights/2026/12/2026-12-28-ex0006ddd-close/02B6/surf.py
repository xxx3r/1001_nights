from trick import *
import multiprocessing as mp
def fixtures(w):
    f=load(w)
    B=inputs(f,w)[0];BB=fresh(f,w,B);BBB=panel(f,w,True)[1][0];whole=start(f,w,True)
    blocks=[]
    for i in range(4):
        old=np.vstack([f['X'][i],f['test'][i]]+[np.split(v,4)[i] for v in (B,BB,BBB,whole)])
        seen=set(map(tuple,old));r=np.random.default_rng([w,i,505]);x=r.normal(size=(256,16))
        for v in x[128:]:
            while True:
                v.fill(0);v[r.choice(16,4,replace=False)]=r.choice([-2,2],4)
                if tuple(v) not in seen:break
            seen.add(tuple(v))
        assert len(set(map(tuple,np.vstack([old,x]))))==2048
        blocks.append(x)
    return f,np.vstack(blocks)
def game(w,f,a,m,x,test=True):
    g=Game(w,f,a,m,x,test)
    g.full=np.random.default_rng([w,506,int(test)]).normal(0,.2,g.y.shape)
    for b in range(8):
        h=8*(b%2);g.full[6*b+1:6*b+7,:,h:h+8]=g.noise[6*b+1:6*b+7]
    return g
def qualify(e):
    bad=e>.15
    return (bad.sum(1)<=4)&(~bad[:,2])&(~bad[:,-1])&(e.max(1)<=.30)
def metrics(e):
    assert np.isfinite(e).all()
    return dict(whole=int(qualify(e).sum()),landing=int((e[:,-1]<=.15).sum()),severe=int((e.max(1)>.30).sum()),within=float((e<=.15).mean()))
def save(path,rows):
    with open(path,'w') as f:
        wr=csv.DictWriter(f,list(rows[0]));wr.writeheader();wr.writerows(rows)
def sensor(g,w,a,m):
    result=[];out={}
    for d in [0,*range(1,13),16,24,48]:
        for width,noisy in ([(0,0)] if not d else [(16,0),(16,1),(8,0),(8,1)]):
            x=g.y[0];before=[];after=[]
            for t in range(1,49):
                x=g.move(x,t-1)
                before.append(norm(x-g.y[t])/g.scale)
                if d and t%d==0:
                    h=0 if width==16 else 8*((t//d-1)%2)
                    sl=slice(h,h+width)
                    x[:,sl]=g.y[t,:,sl]+noisy*g.full[t,:,sl]
                    x=g.proj(x)
                after.append(norm(x-g.y[t])/g.scale)
            e=np.stack(after,1);hits=qualify(e)
            if d==1 and width==16 and not noisy:assert hits.all()
            out[f'{d}_{width}_{noisy}']=np.packbits(hits)
            result.append(dict(world=w,arm=a,env=m,d=d,width=width,noisy=noisy,looks=48//d if d else 0,bytes=8*width*(48//d if d else 0),before=qualify(np.stack(before,1)).sum(),**metrics(e)))
    return result,out
def sweep(w):
    tic=time.process_time();f,x=fixtures(w);rows=[];log=dict(x=x)
    for a in arms:
        for m in ['cap','sphere']:
            r,o=sensor(game(w,f,a,m,x),w,a,m);rows+=r;log.update({a+m+k:v for k,v in o.items()})
    save(f'sense{w}.csv',rows);np.savez(f'sense{w}.npz',**log)
    return w,time.process_time()-tic
if __name__=='__main__':
    with mp.Pool(4) as pool:
        for r in pool.imap(sweep,worlds):print(r,flush=True)

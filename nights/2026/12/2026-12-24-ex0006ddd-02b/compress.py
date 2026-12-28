from run import *
def evaluate(w):
    f=dict(np.load(f'{w}.npz'));parent=np.load(base/f'{w}.npz')
    j=f['j'];s=(j+1)%4
    rows={};out={}
    for a in names[:2]:
        p=params(parent,a)
        u=p[0]
        h=parent['X'].reshape(-1,16)@u
        train=[]
        for _ in range(2):
            h=step(p,h,np.repeat(np.arange(4),512));train.append(h)
        basis=np.linalg.eigh(np.vstack(train).T@np.vstack(train))[1][:,::-1]
        rnd=np.linalg.qr(np.random.default_rng([w,44]).normal(size=(16,16)))[0]
        for method,Q in [('pca',basis),('random',rnd)]:
            out[a+method]=Q
            for m in [16,15,12,8]:
                key=a+method+str(m);B=Q[:,:m]
                for k in [1,2]:
                    tag=a+str(k)
                    z=f[tag+'prefix']
                    code=z@B
                    projected=code@B.T
                    row={};flags=[]
                    for b,ids in [('stay',j),('switch',s)]:
                        y=f[str(k)+b];native=f[tag+b]
                        pred=end(p,projected,ids,3-k)
                        out[key+str(k)+b]=pred
                        if m==16:assert np.max(abs(pred-native))<1e-8
                        old=hit(native,y)<=.15;new=hit(pred,y)<=.15
                        flags.extend([old,new])
                        row[b]=dict(h=int(new.sum()),lost=int(sum(old&~new)),gain=int(sum(new&~old)),median=float(np.median(hit(pred,y))))
                    before,after,sw,now=flags
                    selective=before&after&sw&~now
                    row.update(selective=int(sum(selective)),den=int(sum(before&sw)),first=int(np.argmax(selective)) if any(selective) else None)
                    rows[key+str(k)]=row
                if m<16:
                    v=Q[:,m]@np.linalg.inv(u);v=v/np.linalg.norm(v)
                    x=np.vstack([v,-v]);z=x@u
                    gap=float(abs((z@B)[0]-(z@B)[1]).max())
                    assert gap<1e-10
                    out[key+'witness']=x
                    for i in range(4):
                        ids=np.array([i,i])
                        y=ref(x,f['M'],ids,1)
                        err=hit(end(p,z,ids,1),y)
                        margin=np.linalg.norm(y[0]-y[1])-.15*np.maximum(1,np.linalg.norm(y,axis=1)).sum()
                        rows[key+'w'+str(i)]=dict(gap=gap,margin=margin,raw=err.tolist(),valid=bool(margin>0 and max(err)<=.15))
    np.savez(f'c{w}.npz',**out)
    Path(f'c{w}.json').write_text(json.dumps(rows,indent=1))
    print(w,'compressed')
if __name__=='__main__':
    for w in worlds:evaluate(w)

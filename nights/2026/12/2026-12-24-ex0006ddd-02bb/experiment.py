from original import *
import csv
from collections import defaultdict
logs=defaultdict(list)
witness=list(csv.DictReader(open('selective.csv')))
norm=lambda x:np.linalg.norm(x,axis=1)
def fresh(f,w,old):
    xs=[]
    for i in range(4):
        rng=np.random.default_rng([w,20261224,i,202])
        seen=set(map(tuple,np.vstack([f['X'][i],f['test'][i],old[i*256:(i+1)*256]])))
        x=np.zeros((256,16))
        x[:128]=rng.normal(size=(128,16))
        for row in x[128:]:
            while True:
                row.fill(0)
                row[rng.choice(16,4,replace=False)]=rng.choice([-2,2],4)
                if tuple(row) not in seen:break
            seen.add(tuple(row))
        assert len(set(map(tuple,np.vstack([f['X'][i],f['test'][i],old[i*256:(i+1)*256],x]))))==1280
        xs.append(x)
    return np.vstack(xs)
def eigen(x):
    return np.linalg.eigh(x)[1][:,::-1]
def stats2(b,s,y,q):
    a=hit(b,y)<=.15
    c=hit(s,q)<=.15
    d=s-b
    t=q-y
    assert np.isfinite([b,s,y,q]).all()
    return dict(stay=a.sum(),switch=c.sum(),both=(a&c).sum(),delta=(hit(d,t)<=.15).sum(),
                absdelta=norm(d-t).mean(),cos=np.mean((d*t).sum(1)/(norm(d)*norm(t))))
def run_world(w):
    f=dict(np.load(base/f'{w}.npz'))
    M=(f['u'].T@f['P'][:4]@f['u']).transpose(0,2,1)
    assert np.max(abs(M-f['M']))<1e-10
    old=inputs(f,w)[0]
    x=fresh(f,w,old)
    train=f['X'].reshape(-1,16)
    j=np.repeat(np.arange(4),256)
    jt=np.repeat(np.arange(4),512)
    for a in ['DI','EI']:
        p=params(f,a)
        U,L=p[:2]
        def prefix(X,J,k):
            z=X@U
            for _ in range(k):z=step(p,z,J)
            return z
        for H in (3,6,12):
            k=H//2
            for shift in range(4):
                for alt in range(1+(shift>0)):
                    z=x@U
                    y=x.copy()
                    for t in range(H):
                        ids=(j+shift*(t%2 if alt else int(t>=k)))%4
                        if t==k:
                            reset=y@U
                            e=z@L-y
                        z=step(p,z,ids)
                        y=ref(y,M,ids,1)
                        if t>=k:reset=step(p,reset,ids)
                    b=z@L
                    r=reset@L
                    assert np.isfinite([b,r,y]).all()
                    for i in range(4):
                        m=j==i
                        logs['echo'].append(dict(world=w,arm=a,H=H,source=i,dest=(i+shift)%4,
                            mode='alternate' if alt else ('switch' if shift else 'stay'),
                            live=(hit(b[m],y[m])<=.15).sum(),reset=(hit(r[m],y[m])<=.15).sum(),
                            absolute=norm(b[m]-y[m]).mean(),clean=norm(r[m]-y[m]).mean(),
                            dot=(e[m]*(b[m]-y[m]-e[m])).sum(1).mean()))
        for k in (1,2):
            hdr=dict(world=w,arm=a,k=k)
            def pair(X,J):
                Z=prefix(X,J,k)
                Y=ref(X,M,J,k)
                return Z,np.hstack([end(p,Z,(J+i)%4,3-k) for i in (0,1)]),np.hstack([ref(Y,M,(J+i)%4,3-k) for i in (0,1)])
            Z,A,T=pair(train,jt)
            z,B,Y=pair(x,j)
            y,q=np.hsplit(Y,2)
            logs['change'].append(dict(**hdr,method='raw',**stats2(*np.hsplit(B,2),y,q)))
            R=T-A
            for mode,weights in [('endpoint',(1,1)),('joint',(1,3)),('difference',(0,2))]:
                start=time.process_time()
                C=B.copy()
                for i in range(4):
                    D=A[jt==i]
                    l,r=np.hsplit(R[jt==i],2)
                    def solve(target,weight):
                        return np.linalg.solve(weight*(D.T@D)+np.eye(32),weight*D.T@target)
                    avg=solve((l+r)/2,weights[0])
                    dif=solve((r-l)/2,weights[1])
                    C[j==i]+=B[j==i]@np.hstack([avg-dif,avg+dif])
                logs['change'].append(dict(**hdr,method=mode,**stats2(*np.hsplit(C,2),y,q)))
            ix=[int(v['index']) for v in witness if int(v['world'])==w and v['student']==a and int(v['fork'])==k]
            P=prefix(old[ix],j[ix],k)
            foil=Z.reshape(4,512,16).transpose(1,0,2).reshape(-1,16)[:len(P)]
            cov=Z.T@Z/len(Z)
            cross=Z.T@T
            pc=eigen(cov)
            rnd=np.linalg.qr(np.random.default_rng([w,k,77]).normal(size=(16,16)))[0]
            bases={'full':np.eye(16),'random':rnd,'pca':pc,'supervised':eigen(cross@cross.T),
                'protected':eigen(cov+P.T@P/len(P)),'foil':eigen(cov+foil.T@foil/len(foil)),
                'mixed':pc,'identity':np.eye(16)}
            for name,V in bases.items():
                sat=0
                if name=='full':
                    h=z
                    size=128
                elif name in ('mixed','identity'):
                    code=z@V
                    main=code[:,:8].astype('f4')
                    tail=np.rint(code[:,8:]*1024)
                    sat=((tail>32767)|(tail< -32768)).sum()
                    tail=tail.clip(-32768,32767).astype('i2')
                    size=(main.nbytes+tail.nbytes)//len(z)
                    h=np.hstack([main.astype(float),tail.astype(float)/1024])@V.T
                else:
                    code=(z@V[:,:12]).astype('f4')
                    h=code.astype(float)@V[:,:12].T
                    size=code.nbytes//len(z)
                assert size==(128 if name=='full' else 48)
                b=end(p,h,j,3-k)
                s=end(p,h,(j+1)%4,3-k)
                before=(hit(B[:,:16],y)<=.15)&(hit(B[:,16:],q)<=.15)
                after=(hit(b,y)<=.15)&(hit(s,q)<=.15)
                logs['codec'].append(dict(**hdr,method=name,bytes=size,saturation=sat,old_pairs=len(P),
                    lost=(before&~after).sum(),gain=(~before&after).sum(),**stats2(b,s,y,q)))
if __name__=='__main__':
    for w in worlds:
        run_world(w)
    for key,rows in logs.items():
        with open(key+'.csv','w') as f:
            writer=csv.DictWriter(f,list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)

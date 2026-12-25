from experiment import *
import pandas as pd
e,c,m=[pd.read_csv(file+'.csv') for file in ['echo','change','codec']]
receipt=[]
for w in worlds:
    f=dict(np.load(base/f'{w}.npz'))
    x=fresh(f,w,inputs(f,w)[0])
    for a in ['DI','EI']:
        U,L,W,G,V=params(f,a)
        assert np.allclose(U@L,np.eye(16))
        def move(h,i):
            return h+np.tanh(h@W)@(G[i,:,None]*V)
        def law(y,i):
            return y+.35*np.tanh(y@f['M'][i])
        def good(p,t):
            return ((p-t)**2).sum(1)<=.0225*np.maximum(1,(t*t).sum(1))
        for row in e[(e.world==w)&(e.arm==a)].itertuples():
            i=row.source
            y=x[i*256:(i+1)*256]
            h=y@U
            for t in range(row.H):
                if t==row.H//2:
                    clean=y@U
                    err=h@L-y
                dest=row.dest if (t%2 if row.mode=='alternate' else t>=row.H//2) else i
                h=move(h,dest)
                y=law(y,dest)
                if t>=row.H//2:clean=move(clean,dest)
            assert good(h@L,y).sum()==row.live and good(clean@L,y).sum()==row.reset
            assert np.isclose(norm(h@L-y).mean(),row.absolute)
            assert np.isclose(np.sum(err*(h@L-y-err))/256,row.dot)
        for k in [1,2]:
            def data(X,i):
                h=X@U
                y=X
                for _ in range(k):h,y=move(h,i),law(y,i)
                b=[];t=[]
                for dest in (i,(i+1)%4):
                    v,r=h,y
                    for _ in range(3-k):v,r=move(v,dest),law(r,dest)
                    b.append(v@L);t.append(r)
                return h,np.hstack(b),np.hstack(t)
            train=[data(f['X'][i],i) for i in range(4)]
            test=[data(x[i*256:(i+1)*256],i) for i in range(4)]
            Z,A,T=map(np.vstack,zip(*train))
            z,B,Y=map(np.vstack,zip(*test))
            y,q=np.hsplit(Y,2)
            def flags(D):
                b,s=np.hsplit(D,2)
                return good(b,y)&good(s,q),good(s-b,q-y)
            for row in c[(c.world==w)&(c.arm==a)&(c.k==k)].itertuples():
                predictions=[]
                for (_,d,t),(_,b,_) in zip(train,test):
                    if row.method=='raw':predictions.append(b);continue
                    a1,a2={'endpoint':(1,0),'joint':(1,1),'difference':(0,1)}[row.method]
                    Q=a1*np.eye(2)+a2*np.array([[1,-1],[-1,1]])
                    val,rot=np.linalg.eigh(Q)
                    R=np.kron(rot,np.eye(16))
                    A1=(t-d)@R
                    coef=[]
                    for j,block in enumerate(np.hsplit(A1,2)):
                        D=np.vstack([np.sqrt(val[j])*d,np.eye(32)])
                        coef.append(np.linalg.lstsq(D,np.vstack([np.sqrt(val[j])*block,np.zeros((32,16))]),rcond=None)[0])
                    predictions.append(b+b@np.hstack(coef)@R.T)
                both,delta=flags(np.vstack(predictions))
                assert both.sum()==row.both and delta.sum()==row.delta
            for method in ['mixed','identity','pca']:
                pc=eigen(Z.T@Z/len(Z)) if method!='identity' else np.eye(16)
                code=z@pc
                if method=='pca':
                    wire=code[:,:12].astype('<f4').tobytes()
                    h=np.frombuffer(wire,'<f4').reshape(-1,12)@pc[:,:12].T
                else:
                    dtype=np.dtype([('head','<f4',8),('tail','<i2',8)])
                    buf=np.empty(1024,dtype=dtype)
                    buf['head']=code[:,:8]
                    tail=np.round(code[:,8:]*1024)
                    assert abs(tail).max()<32767
                    buf['tail']=tail
                    wire=buf.tobytes()
                    read=np.frombuffer(wire,dtype)
                    h=np.c_[read['head'],read['tail']/1024]@pc.T
                assert len(wire)==48*1024
                result=[]
                for i,part in enumerate(np.split(h,4)):
                    ends=[]
                    for dest in [i,(i+1)%4]:
                        v=part
                        for _ in range(3-k):v=move(v,dest)
                        ends.append(v@L)
                    result.append(np.hstack(ends))
                D=np.vstack(result)
                before=flags(B)[0]
                after,delta=flags(D)
                row=m[(m.world==w)&(m.arm==a)&(m.k==k)&(m.method==method)].iloc[0]
                assert after.sum()==row.both and delta.sum()==row.delta
                assert (before&~after).sum()==row.lost and (~before&after).sum()==row.gain
                if method=='mixed':
                    for ix in np.flatnonzero(before!=after):
                        receipt.append([w,a,k,ix,'lost' if before[ix] else 'gain',*[hit(P,T)[ix] for P,T in zip([*np.hsplit(B,2),*np.hsplit(D,2)],[y,q,y,q])]])
    print(w,'verified')
pd.DataFrame(receipt,columns='world arm k index effect stay switch packedStay packedSwitch'.split()).to_csv('flips.csv',index=False)

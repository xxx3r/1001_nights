from run import *
import pandas as pd
s=pd.read_csv('scores.csv');risk=pd.read_csv('risk.csv')
for w in worlds:
    f=dict(np.load(base/f'{w}.npz'))
    j,Y,N,R=panel(f,w,True)
    with np.load(str(w)+'.npz') as d:
        assert np.array_equal(Y[0],d['x'])
        for a in ('DI','EI'):
            U,L,W,G,V=params(f,a)
            out=defaultdict(list)
            for i in range(4):
                ix=slice(i*256,(i+1)*256)
                y=Y[0,ix]
                for t in range(48):
                    y=y+.35*np.tanh(y@f['M'][(i+t%2)%4])
                    assert np.allclose(y,Y[t+1,ix],atol=1e-9,rtol=0)
            for row in s[(s.world==w)&(s.arm==a)&(s.H==48)].itertuples():
                method=row.method; sensor=row.sensor
                key=a+'_'+sensor+'_'+method
                looks=d[key+'_look']
                assert looks.shape==(8,1024)
                if method=='random':assert np.array_equal(looks,R)
                if method in ('policy','oracle'):assert np.isin(looks,[2,4]).all()
                else:
                    if method!='random':assert np.all(looks=={'two':2,'four':4,'none':0}.get(method,3))
                for h in (12,24,48):
                    b=d[key][:,h-1]
                    assert (b<=.15).sum()==s[(s.world==w)&(s.arm==a)&(s.H==h)&(s.method==method)&(s.sensor==sensor)].hits.item()
                if method=='none':
                    v=d[a+'_risk']
                    for b in range(8):
                        assert np.isclose(np.mean((v[b]-(d[key][:,6*b+5]>.15))**2),risk[(risk.world==w)&(risk.arm==a)&(risk.H==6*b+6)].brier.item())
                if sensor!='half' and method not in ('none','hard','policy','trained'):continue
                if sensor!='none':g=d[a+'_'+sensor+'_g']
                if method=='policy':P=d[a+'_'+sensor+'_weights']
                for i in range(4):
                    ix=slice(i*256,(i+1)*256)
                    x=Y[0,ix]
                    for t in range(48):
                        b=t//6
                        dx=np.tanh(x@(U@W))@((G[(i+t%2)%4,:,None]*V)@L)
                        if method=='policy' and t%6==0:
                            X=np.c_[np.ones(256),np.eye(4)[j[ix]],x,dx,abs(x),abs(dx),np.linalg.norm(x,axis=1),np.linalg.norm(dx,axis=1)]
                            assert np.array_equal(2+2*np.argmin(X@P[b],axis=1),looks[b,ix])
                        x=x+dx
                        m=looks[b,ix]==t%6+1
                        if m.any():
                            sl=slice(8*(b%2),8*(b%2)+8) if sensor=='half' else slice(None)
                            delta=Y[t+1,ix][m,sl]-x[m,sl]
                            if sensor!='exact':delta+=N[t+1,ix][m,sl]
                            if method in ['hard','blend','scalar']:
                                x[m,sl]+=delta*{'hard':1,'blend':.5,'scalar':25/41}[method]
                            else:x[m]+=delta@g[b]
                        err=hit(x,Y[t+1,ix])
                        assert abs(err-d[key][ix,t]).max()<1e-7,(key,t)
    print(w,'verified',flush=True)

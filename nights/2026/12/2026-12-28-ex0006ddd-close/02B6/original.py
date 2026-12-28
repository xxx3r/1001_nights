import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, json,time,sys
from pathlib import Path
base=Path(sys.argv[1] if len(sys.argv)>1 else '../interpreter')
worlds=range(12101,12109)
names=['DI','EI','DO','EO','DH','DH*','EH','EH*','BI','R']
pick=json.load(open('selection.json'))
def step(p,z,j):
    U,L,W,G,V=p
    return z+(np.tanh(z@W)*G[j])@V
def end(p,z,j,n):
    for _ in range(n):z=step(p,z,j)
    return z@p[1]
def ref(x,M,j,n):
    for _ in range(n):x=x+.35*np.tanh(np.einsum('bi,bij->bj',x,M[j]))
    return x
def hit(x,y):
    return np.linalg.norm(x-y,axis=1)/np.maximum(1,np.linalg.norm(y,axis=1))
def stats(x,y):
    e=hit(x,y)
    b=e<=.15
    return dict(h=int(sum(b)),med=float(np.median(e)),rule=b.reshape(4,-1).sum(1).tolist(),invalid=int(sum(~np.isfinite(e))))
def params(f,name):
    a=name[:2]+str(pick[name[:2]])
    p=[f[a+str(i)] for i in range(5)]
    if name.endswith('*'):p[1]=np.linalg.inv(p[0])
    return p
def inputs(f,w):
    xx=[];dd=[]
    for i in range(4):
        r=np.random.default_rng([w,20261224,i])
        seen=set(map(tuple,np.vstack([f['X'][i],f['test'][i]])))
        x=np.zeros((256,16));x[:128]=r.normal(size=(128,16))
        for t in x[128:]:
            while True:
                t.fill(0);t[r.choice(16,4,replace=False)]=r.choice([2,-2],4)
                if tuple(t) not in seen:break
            seen.add(tuple(t))
        d=r.normal(size=x.shape)
        xx.append(x);dd.append(d/np.linalg.norm(d,axis=1,keepdims=True))
    return np.vstack(xx),np.vstack(dd)
def run(w):
    f=np.load(base/f'{w}.npz')
    x,d=inputs(f,w)
    U=f['u'];M=(U.T@f['P'][:4]@U).transpose(0,2,1)
    j=np.repeat(np.arange(4),256);s=(j+1)%4
    J=np.eye(16);J[0,0]=0
    Q=np.linalg.qr(np.random.default_rng([w,33]).normal(size=(16,16)))[0]
    store=dict(x=x,d=d,M=M,Q=Q,j=j,analytic=f['M'],u=U,P=f['P'])
    rows={}
    for k in [1,2]:
        n=3-k
        t=ref(x,M,j,k)
        truth=dict(stay=ref(t,M,j,n),switch=ref(t,M,s,n),reset=ref(t+d,M,j,n),project=ref(t@J,M,s,n))
        truth.update(live=truth['reset'],clean=truth['stay'],naive=truth['project'])
        for b,v in truth.items():store[str(k)+b]=v
        for a in names:
            start=time.process_time()
            tag=a+str(k)
            if a=='R':
                tr=ref(x,f['M'],j,k)
                go=lambda z,i:ref(z,f['M'],i,n)
                out=dict(stay=go(tr,j),switch=go(tr,s),reset=go(t+d,j),clean=go(t,j),live=go(tr+d,j),project=go(tr@J,s))
                gap=0
            else:
                p=params(f,a)
                for i,v in enumerate(p):store[a+'p'+str(i)]=v
                u,l,W,G,V=p
                inv=np.linalg.inv(u)
                z=x@u
                for _ in range(k):z=step(p,z,j)
                store[tag+'prefix']=z
                go=lambda v,i:end(p,v,i,n)
                A=inv@J@u
                out=dict(stay=go(z,j),switch=go(z,s),reset=go((t+d)@u,j),clean=go(t@u,j),live=go(z+d@u,j),project=go(z@A,s),naive=go(z@J,s))
                rot=[u@Q,Q.T@l,Q.T@W,G,V@Q]
                tests=[(go(z@inv@J@u,s),out['project']),(end(rot,z@Q@(Q.T@A@Q),s,n),out['project']),(go(z@A+z@(np.eye(16)-A),s),out['switch']),(go(z@Q@Q.T,s),out['switch'])]
                gap=max(float(abs(left-right).max()) for left,right in tests)
            row={b:stats(v,truth[b]) for b,v in out.items()}
            for b,v in out.items():store[tag+b]=v
            row.update(ignore=stats(out['stay'],truth['switch']),response=stats(out['switch']-out['stay'],truth['switch']-truth['stay']),gap=gap,cpu=time.process_time()-start)
            if a!='R':row['naivegap']=float(np.median(np.linalg.norm(out['naive']-out['project'],axis=1)))
            assert gap<1e-8
            if a=='R':assert all(row[b]['h']==1024 for b in out)
            rows[tag]=row
    np.savez(f'{w}.npz',**store)
    Path(f'{w}.json').write_text(json.dumps(rows,indent=1))
    print(w,[[rows[a+str(k)][b]['h'] for b in truth] for a in names[:2] for k in [1,2]],flush=True)
if __name__=='__main__':
    for w in worlds:run(w)

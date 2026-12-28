"""Post hoc reachability diagnostic. Keep all viable prefixes or mark unresolved."""
from surf import *
def certify(w):
    f,x=fixtures(w);plan=dict(np.load(f'plan{w}.npz'));rows=[]
    for a in arms:
        for m in ('cap','sphere'):
            g=game(w,f,a,m,x)
            known=np.zeros(len(x),bool)
            for key in plan:
                if key.startswith(a+'_'+m+'_') and key.endswith('hits'):known |= np.unpackbits(plan[key])>0
            for i in range(4):
                ids=np.flatnonzero((~known)&(g.j==i))
                pos=x[ids];miss=np.zeros(len(ids),int);code=np.zeros(len(ids),int)
                for b in range(8):
                    if not len(ids):break
                    old=np.unique(ids)
                    valid=[]
                    for left in range(0,len(ids),1500):
                        s=slice(left,left+1500)
                        ix=np.repeat(ids[s],5);k=np.tile(np.arange(5),len(ids[s]))
                        v=np.repeat(pos[s],5,axis=0)
                        count=np.repeat(miss[s],5);keep=np.ones(len(ix),bool)
                        sl=slice(8*(b%2),8*(b%2)+8)
                        def project(z):
                            r=norm(z)
                            return z*(g.n0[ix]/r if m=='sphere' else np.minimum(1,6/r))[:,None]
                        for t in range(6):
                            j=(i+t%2)%4
                            v=project(v+np.tanh(v@g.W)@g.V[j])
                            step=6*b+t+1
                            if t in (1,3):
                                sel=times[k]==t+1
                                ob=g.y[step,ix[sel],sl]+g.noise[step,ix[sel]]
                                v[sel,sl]+=np.where(k[sel]<=2,1,25/41)[:,None]*(ob-v[sel,sl])
                                v=project(v)
                            err=norm(v-g.y[step,ix])/g.scale[ix]
                            assert np.isfinite(err).all()
                            # Fail closed on near-boundary numerical uncertainty
                            assert np.min(np.minimum(abs(err-.15),abs(err-.3)))>1e-11
                            count+=err>.15
                            keep&=(err<=(.15 if step in (3,48) else .30))&(count<=4)
                            if not keep.any():break
                        valid.append((ix[keep],v[keep],count[keep],(np.repeat(code[s],5)*5+k)[keep]))
                    ids,pos,miss,code=[np.concatenate(y) for y in zip(*valid)]
                    unique,index,counts=np.unique(ids,return_index=True,return_counts=True)
                    for h in np.setdiff1d(old,unique):rows.append([w,a,m,h,'excluded',b+1,-1])
                    if b==7:
                        for h,c in zip(unique,code[index]):rows.append([w,a,m,h,'extra',8,c])
                    else:
                        over=unique[counts>1000]
                        for h in over:rows.append([w,a,m,h,'unresolved',b+1,-1])
                        keep=~np.isin(ids,over)
                        ids,pos,miss,code=ids[keep],pos[keep],miss[keep],code[keep]
                for h in np.flatnonzero(known&(g.j==i)):rows.append([w,a,m,h,'witness',8,-1])
            print(w,a,m,len(rows),flush=True)
    assert len(rows)==4096
    with open(f'cert{w}.csv','w') as f:
        wr=csv.writer(f);wr.writerow(['world','arm','env','index','status','window','base5']);wr.writerows(rows)
if __name__=='__main__':
    with mp.Pool(4) as pool:pool.map(certify,worlds)

from run import *
A=[];B=[];C=[];R=[];D=[]
def transition(v):
    b,r=v[:,0],v[:,1];u,t=whole(b),whole(r)
    return dict(n=len(v),base=u.sum(),after=t.sum(),rescued=(~u&t).sum(),lost=(u&~t).sum(),entry0=b[:,1].sum(),entry1=r[:,1].sum(),entrylost=(b[:,1]&~r[:,1]).sum(),land0=b[:,2].sum(),land1=r[:,2].sum(),landlost=(b[:,2]&~r[:,2]).sum(),bad0=b[:,3].sum(),bad1=r[:,3].sum(),newbad=(~b[:,3]&r[:,3]).sum())
for w in worlds:
    z=dict(np.load(f'panel{w}.npz'));s=np.load(f'school{w}.npz')
    for a in arms:
        h=dict(world=w,arm=a);p=preds(z['test'],s,a);f=s[a+'prior'][:,None];Y=z[a+'1Y'];F=z[a+'0Y'].mean(1,keepdims=True)
        for tag,q,r in [('ridge',p,p),('freq',f,f),('half',(f+p)/2,(f+p)/2),('bound32',f,bounded(f,32)),('freq256',F,F),('bound256',F,bounded(F,256))]:
            k,g=choose(np.broadcast_to(r,p.shape))
            for i in range(16):
                b=Y[i,np.arange(1024),k[i]];yes=g[i];n=yes.sum();wins,risk=b[yes].sum(0)
                est=np.broadcast_to(q,p.shape)[i,np.arange(1024),k[i]]
                err=((q[i]-Y[i])**2).mean((0,1))
                A.append(dict(**h,method=tag,regime=i,n=n,wins=wins,risk=risk,forgone=b[~yes,0].sum(),bs=err[0],br=err[1],pred=est[yes,0].sum(),danger=est[yes,1].sum(),small=0<n<32,fail=n>0 and (wins<.8*n or risk>.05*n)))
        def menu(j):
            x=z[['cal','test'][j]];k,go=choose(preds(x,s,a)[6]);v=z[a+str(j)+'V'];pay=(k!=0)[:,None]*np.array([1,1,1,1,3,3])
            utility=whole(v).astype(float)-v[:,:,3]-.1*pay
            return v,np.c_[np.zeros(len(x)),utility[:,[0,4]]],pay,k,go
        _,u,_,_,_=menu(0);v,t,pay,k,go=menu(1)
        for i in range(6):
            b=v[:,i];B.append(dict(**h,plan=i,wins=whole(b).sum(),bad=b[:,3].sum(),entry=b[:,1].sum(),land=b[:,2].sum(),units=pay[:,i].sum()))
        for tag,j in [('stop',0),('base',1),('ask',2),('constant',u.mean(0).argmax()),('conditional',np.repeat(u.reshape(8,32,3).mean(1).argmax(1),128))]:
            j=np.broadcast_to(j,1024);idx=np.arange(1024);b=v[idx,4*(j==2)]
            C.append(dict(**h,policy=tag,value=t[idx,j].sum(),base=(j==1).sum(),ask=(j==2).sum(),whole=(whole(b)&(j>0)).sum(),bad=(b[:,3]&(j>0)).sum(),units=(np.array([0,1,3])[j]*(k!=0)).sum()))
        for tag,sel in [('admit',go),('all',np.ones(len(v),bool)),('declined',~go)]:
            R.append(dict(**h,group=tag,**transition(v[sel][:,[0,4]])))
        for tag in ['dev','new']:
            for i,b in zip(z[a+tag+'ids'],z[a+tag]):
                D.append(dict(**h,group=tag,idx=i,**transition(b)))
for name,L in zip(['screen','timing','policy','repair','stress7'],[A,B,C,R,D]):pd.DataFrame(L).to_csv(name+'.csv',index=False)
A,B,C,R,D=map(pd.DataFrame,[A,B,C,R,D])
assert len(D[D.group=='dev'])==53
m=A.groupby(['world','arm','method']);v=m.bs.max().unstack();print('worst Brier',v.mean(),((v.half<v.freq)&(v.half<v.ridge)).sum())
print(A.groupby('method')[['n','wins','risk','forgone','pred','danger','fail','small']].sum().round(2));print('min coverage',m.n.sum().groupby('method').min()/16384)
print(A[A.method=='ridge'].groupby('regime')[['n','wins','risk','pred','danger','small','fail']].sum().round(2))
print(B.groupby('plan').sum(numeric_only=True));print(C.groupby('policy').sum(numeric_only=True))
v=C.pivot(index=['world','arm'],columns='policy',values='value');print((v.conditional-v.constant)/1024)
for d in [R,D]:print(d.groupby('group').sum(numeric_only=True).to_string())
print(D[(D.world==12107)&(D.idx==84)].to_string())

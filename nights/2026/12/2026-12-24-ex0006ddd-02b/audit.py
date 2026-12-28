from run import *
from collections import defaultdict
vals=defaultdict(list)
cases=[]
count=0
for w in worlds:
    f=dict(np.load(f'{w}.npz'));o=dict(np.load(f'c{w}.npz'))
    r=json.load(open(f'c{w}.json'))
    for a in names[:2]:
        U,L,W,G,V=[f[a+'p'+str(i)] for i in range(5)]
        for k in [1,2]:
            t=a+str(k);n=3-k
            y=f[str(k)+'stay'];q=f[str(k)+'switch']
            b=f[t+'stay'];s=f[t+'switch']
            d=q-y;pred=s-b
            norm=lambda x:np.linalg.norm(x,axis=-1)
            dot=lambda x,y:np.sum(x*y,axis=-1)
            e=f[t+'prefix']@L-ref(f['x'],f['M'],f['j'],k)
            extra=norm(s-q)**2-norm(b-y)**2
            cross=2*dot(e,(s-q)-(b-y))
            residual=norm(s-q-e)**2-norm(b-y-e)**2
            assert np.allclose(extra,cross+residual)
            vals[(a,k)].append(np.c_[norm(b-y),norm(s-q),norm(y),norm(q),dot(d,pred)/(norm(d)*norm(pred)),norm(pred)/norm(d),extra,cross,residual,norm(s-q)<norm(b-y)])
            for method in ['pca','random']:
                for m in [16,15,12,8]:
                    basis=o[a+method][:,:m]
                    K=basis@basis.T
                    key=a+method+str(m)
                    mask=[]
                    for lab,inc in [('stay',0),('switch',1)]:
                        z=(f[t+'prefix']@K).reshape(4,256,16)
                        for i in range(4):
                            for _ in range(n):z[i]+=np.tanh(z[i]@W)@(G[(i+inc)%4,:,None]*V)
                        actual=z.reshape(-1,16)@L
                        assert abs(actual-o[key+str(k)+lab]).max()<1e-8
                        Y=f[str(k)+lab]
                        flags=[np.sum((p-Y)**2,axis=1)<=.0225*np.maximum(1,np.sum(Y**2,axis=1)) for p in (f[t+lab],actual)]
                        mask.extend(flags)
                        assert flags[1].sum()==r[key+str(k)][lab]['h']
                        count+=len(Y)
                    keep=mask[0]&mask[1]&mask[2]&~mask[3]
                    assert sum(keep)==r[key+str(k)]['selective']
                    if m==12 and method=='pca':
                        for ix in np.flatnonzero(keep):
                            cases.append([w,a,k,int(ix)]+[float(hit(P,Y)[ix]) for Y,P in ((y,b),(q,s),(y,o[key+str(k)+'stay']),(q,o[key+str(k)+'switch']))])
                    if m==12 and k==1:
                        pair=o[key+'witness']
                        assert np.max(abs(pair@U@basis))<1e-10
                        for i in range(4):
                            A=f['M'][i]
                            true=pair+.35*np.tanh(pair@A)
                            h=pair@U
                            response=(h+np.tanh(h@W)@(G[i,:,None]*V))@L
                            assert norm(true[0]-true[1])> .15*np.maximum(1,norm(true)).sum()
                            assert max(hit(response,true))<=.15
print('compressed predictions checked',count)
print('model & fork; median absolute errors, target norms, response cosine, response norm ratio; mean squared difference, cross, remaining, fraction improved')
for key,v in vals.items():
    v=np.vstack(v)
    print(key,np.median(v[:,:6],axis=0),v[:,6:].mean(0))
import csv
with open('selective.csv','w') as file:
    wr=csv.writer(file)
    wr.writerow(['world','student','fork','index','fullStay','fullSwitch','rank12Stay','rank12Switch'])
    wr.writerows(cases)
print('selective',len(cases), 'example',cases[0])

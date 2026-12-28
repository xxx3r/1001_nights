from run import *
import pandas as pd
raw=[]; examples=[]
for w in worlds:
    f=dict(np.load(base/f'{w}.npz'))
    j,Y,N,R=panel(f,w,True)
    den=np.maximum(1,np.linalg.norm(Y[1:],axis=2)).T
    with np.load(str(w)+'.npz') as d:
        for a in ('DI','EI'):
            e=d[a+'_half_policy'];p=d[a+'_half_four']
            for t in range(48):
                raw.append(np.c_[np.full(1024,t+1),den[:,t],e[:,t]*den[:,t],e[:,t],e[:,t]<=.15,e[:,t]*den[:,t]<=.15*den[:,11],(e[:,:t+1]<=.15).all(1),p[:,t]<=.15])
            for i in range(1024):
                miss=e[i]>.15
                examples.append([w,a,i,int(miss.argmax()+1) if miss.any() else 0,miss.sum(),float(e[i].max()),int(e[i].argmax()+1),.15-e[i,-1],int(((~miss[1:])&miss[:-1]).sum())])
df=pd.DataFrame(np.vstack(raw),columns='step target absolute relative success same12 never fixed'.split())
q=df.groupby('step').agg(dict(target='median',absolute='median',relative='median',success='mean',same12='mean',never='mean',fixed='mean'))
q.to_csv('phase.csv')
print(q.loc[[6,12,18,24,30,36,42,43,44,45,46,47,48]])
df=pd.DataFrame(examples,columns='world arm index firstMiss misses peak peakStep endMargin recoveries'.split())
df.to_csv('stages.csv',index=False)
print(df.median(numeric_only=True));print(df[df.endMargin>=0].misses.median())

import numpy as np, json, csv
def load(n):return json.load(open(str(n)+'.json'))
pick=load('selection')
worlds=list(range(12101,12109))
rows=[load(w) for w in worlds]
names=list(pick)+['R']
def cell(a):return a+str(pick[a]) if a!='R' else a
def get(a):return [row[cell(a)] for row in rows]
def sc(a,i):return get(a[:2])[i]['canonical'] if a.endswith('*') else get(a)[i]
def vals(a,k='hits'):return np.array([sc(a,i)[k] for i in range(8)])
def save(n,table):
 with open(n+'.csv','w') as f:csv.writer(f).writerows(table)
allnames=names+['BH*','DH*','EH*']
save('paired',[['world']+allnames]+[[w]+[sc(a,i)['hits'] for a in allnames] for i,w in enumerate(worlds)])
table=[['arm','hits','percent','worlds','min','max','worstRule','dense','sparse','invalid','medianError','fitMs','batch64us','totalMs']]
for a in allnames:
 v=vals(a)
 e=[a,int(v.sum()),round(v.sum()/81.92,3),int((v>=820).sum()),min(v),max(v),min(vals(a,'rules').flat),*vals(a,'families').sum(0),sum(vals(a,'invalid')),round(float(np.median(vals(a,'median')[:,2])),6)]
 if '*' not in a:e+=[round(np.median(vals(a,k))*m,3) for k,m in [('fit',1e3),('q64',1e6),('total',1e3)]]
 table.append(e)
save('scores',table)
for a,b in [('DI','DH'),('DI','DH*'),('DI','EI'),('DI','SI'),('BH*','BH'),('DH*','DH'),('EH*','EH'),('DI','DP'),('DI','DO')]:
 d=vals(a)-vals(b)
 print(a,b,d,'pp',round(d.mean()/10.24,4),'total',sum(d),'lower median worlds',sum(vals(a,'median')[:,2]<vals(b,'median')[:,2]))
for a in ['DI','EI','DH','DH*','SI','DP']:
 v=get(a[:2])
 print(a,'free hits',vals(a,'steps').sum(0),'free median',np.round(np.median(vals(a,'median'),axis=0),5))
 if '*' not in a:
    print('min health',np.min([z['encoder']+z['latent'] for z in v],axis=0),'max cond',max(z['condition'] for z in v),'forced',np.sum([z['teacher_forced']['steps'] for z in v],axis=0),'train hits',sum(z['train']['hits'] for z in v))
print('shared pass worlds',sum((vals('DI')>=820)&(vals('EI')>=820)))
print('dev fit seconds',sum(r['fit'] for w in [11101,11102] for r in load(w).values()))
print('max grad error',max(r['grad'] for w in [11101,11102] for k,r in load(w).items() if k!='R'))

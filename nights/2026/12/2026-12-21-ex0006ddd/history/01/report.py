import numpy as np,json,csv
worlds=range(4101,4109)
rows=[json.load(open(str(w)+'.json')) for w in worlds]
keys=list(rows[0])
def hits(a):return np.array([r[a]['test']['hits'] for r in rows])
print('B-A pp',(hits('B')-hits('A'))/10.24)
print('B-F hits',hits('B')-hits('F'))
with open('paired.csv','w') as f:
 c=csv.writer(f)
 c.writerow(['world']+keys+['B-A pp','B passes','B leads by 5pp'])
 for w,r in zip(worlds,rows):
    x=[r[a]['test']['hits'] for a in keys]
    c.writerow([w]+x+[(x[1]-x[0])/10.24,x[1]>=820,x[1]-x[0]>=52])
print('arm hits min max train% worstRule/256 worstFamily/512 dense% sparse% swap jac params fitMs q64us totalMs')
for a in keys:
 s=[r[a] for r in rows]
 fam=np.array([v['test']['family'] for v in s])
 print(a,hits(a).sum(),hits(a).min(),hits(a).max(),round(sum(v['train']['hits'] for v in s)/163.84,2),min(min(v['test']['rule']) for v in s),fam.min(),np.round(fam.sum(0)/40.96,2),sum(v['swap'] for v in s),round(np.mean([v['jac'] for v in s]),3),s[0]['parameters'],*[round(np.median([v[k] for v in s])*m,3) for k,m in [('fit',1000),('q64',1e6),('total',1000)]])

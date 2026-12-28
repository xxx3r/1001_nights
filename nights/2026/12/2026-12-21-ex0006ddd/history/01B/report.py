import json,csv,numpy as np
worlds=range(6101,6109)
rows=[json.load(open(str(w)+'.json')) for w in worlds]
arms='ABCDEFG'
def hits(a):return np.array([r[a]['test']['hits'] for r in rows])
contrasts=['BA','CB','DB','ED','EB']
with open('paired.csv','w') as f:
 c=csv.writer(f)
 c.writerow(['world',*arms,*contrasts])
 for w,r in zip(worlds,rows):
    h={a:r[a]['test']['hits'] for a in arms}
    c.writerow([w,*h.values(),*[h[a]-h[b] for a,b in contrasts]])
print('arm hits percent min max train% worstRule/256 worstFamily/512 dense% sparse% medianError parameters fitMs q64us totalMs')
for a in arms:
 s=[r[a] for r in rows]
 fam=np.array([v['test']['family'] for v in s])
 print(a,hits(a).sum(),round(hits(a).sum()/81.92,3),hits(a).min(),hits(a).max(),round(sum(v['train']['hits'] for v in s)/163.84,2),min(min(v['test']['rule']) for v in s),fam.min(),np.round(fam.sum(0)/40.96,2),round(np.median([v['test']['median'] for v in s]),5),s[0]['parameters'],*[round(np.median([v[k] for v in s])*m,3) for k,m in [('fit',1000),('q64',1e6),('total',1000)]])
for a,b in contrasts:
 d=hits(a)-hits(b)
 print(a+'-'+b, 'range hits',min(d),max(d),'mean pp',round(d.mean()/10.24,3),'wins >=52',sum(d>=52))
for a in 'BCDEG':
 print(a,'intermediate hits',[sum(r[a]['steps'][k]['hits'] for r in rows) for k in range(2)])

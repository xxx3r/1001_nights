import json,numpy as np,csv
from pathlib import Path
p=json.load(open('selection.json'))
worlds=range(10101,10109)
data=[json.load(open(f'{w}.json')) for w in worlds]
def get(a):return [r[a+str(p[a]) if a in p else a] for r in data]
def h(a):return np.array([s['hits'] for s in get(a)])
with open('paired.csv','w') as f:
 c=csv.writer(f)
 c.writerow(['world',*'ABCDEFSR','D-E','C-F','D-B','C-A','D-S','(D-E)-(C-F)','(D-B)-(C-A)'])
 for i,w in enumerate(worlds):
    v=[h(a)[i] for a in 'ABCDEFSR']
    d=[h(a)[i]-h(b)[i] for a,b in ['DE','CF','DB','CA','DS']]
    c.writerow([w,*v,*d,d[0]-d[1],d[2]-d[3]])
for a in 'ABCDEFSR':
 r=get(a)
 print(a,'total',h(a).sum(),round(h(a).sum()/81.92,3),'pass',sum(h(a)>=820),'invalid',sum(s['invalid'] for s in r),'worst rule',min(min(s['rules']) for s in r),'families',np.sum([s['families'] for s in r],axis=0),'CPU ms fit/q64/total',np.round(np.median([[s[k] for k in ('fit','q64','total')] for s in r],axis=0)*1000,4))
 if a!='R':
    print('rank & var minima',np.min([s['encoder']+s['latent'] for s in r],axis=0),'train hits',sum(s['train']['hits'] for s in r),'step hits',np.sum([s['steps'] for s in r],axis=0),'forced',np.sum([s['teacher_forced']['steps'] for s in r],axis=0))
for a,b in ['DE','DB','DS','CF','CA']:
 d=h(a)-h(b)
 print(a+'-'+b,d.min(),d.max(),d.mean()/10.24,'clear',sum(d>=52))
print('dev fit CPU seconds',sum(s['fit'] for w in [9101,9102] for s in json.load(open(f'{w}.json')).values()))

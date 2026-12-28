import json,csv,numpy as np
from collections import Counter
worlds=range(8101,8109)
R=[json.load(open(f'{i}.json')) for i in worlds]
arms='ABCDEFG'
def hits(a):return np.array([r[a]['hits'] for r in R])
with open('paired.csv','w') as f:
 c=csv.writer(f)
 c.writerow(['world',*arms,'G-B','C-B','E-C','D-F','F-B'])
 for w,r in zip(worlds,R):
    h={a:r[a]['hits'] for a in arms}
    c.writerow([w,*h.values(),*[h[a]-h[b] for a,b in ['GB','CB','EC','DF','FB']]])
for a in arms:
 s=[r[a] for r in R]
 m=np.array([r['matrix'] for r in s])
 print(a,'hits',hits(a).sum(),'range',hits(a).min(),hits(a).max(),'worst rule',min(min(r['rules']) for r in s),'invalid',sum(r['invalid'] for r in s),'step hits',np.sum([r['steps'] for r in s],axis=0))
 print('matrix median/max/count<=.01',np.median(m),m.max(),(m<=.01).sum(),'max abs',max(r['max_abs'] for r in s))
 print('median ms fit, batch64, scoped',*[round(np.median([r[k] for r in s])*1000,6) for k in ('fit','q64','total')])
 if a=='A':
    logs=[v for r in s for v in r['log']]
    print('max condition, peak, removed',max(v['condition'] for v in logs),max(v['peak'] for v in logs),sum(v['removed'] for v in logs))
 if a in 'DF':
    stages=[v for r in s for rule in r['log'] for v in rule]
    print(Counter(v['status'] for v in stages),'calls',sum(v['calls'] for v in stages),'iterations',sum(v['it'] for v in stages))
    if a=='D':
        for k in ['continuity','relaxed','executed']:
            print(k,np.max([v[k] for v in stages[3::4]]))
for a,b in ['GB','CB','EC','DF','FB']:
 d=hits(a)-hits(b)
 print(a+'-'+b,d.min(),d.max(),round(d.mean()/10.24,4),sum(d>=52))

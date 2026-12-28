from run import *
import csv
rs=[json.load(open(f'{w}.json')) for w in worlds]
cs=[json.load(open(f'c{w}.json')) for w in worlds]
with open('branches.csv','w') as file:
 wr=csv.writer(file);wr.writerow(['model','k','branch','hits8192','percent','minWorld','worstRule','medianWorldError','invalid'])
 for a in names:
    for k in '12':
        for b in rs[0][a+k]:
            if b in ['gap','cpu','naivegap']:continue
            s=[r[a+k][b] for r in rs]
            h=[v['h'] for v in s]
            wr.writerow([a,k,b,sum(h),round(sum(h)/81.92,3),min(h),min(min(v['rule']) for v in s),round(np.median([v['med'] for v in s]),5),sum(v['invalid'] for v in s)])
print('max gap',max(v['gap'] for r in rs for v in r.values()))
print('branch CPU sec',sum(v['cpu'] for r in rs for v in r.values()))
with open('compression.csv','w') as file:
 wr=csv.writer(file);wr.writerow(['model','method','width','fork','stay8192','switch8192','minStay','minSwitch','lostStay','gainedStay','lostSwitch','gainSwitch','selective','den','minSelective'])
 for a in names[:2]:
    for method in ['pca','random']:
        for m in [16,15,12,8]:
            key=a+method+str(m)
            for k in '12':
                s=[r[key+k] for r in cs]
                wr.writerow([a,method,m,k,*[sum(v[b]['h'] for v in s) for b in ('stay','switch')],*[min(v[b]['h'] for v in s) for b in ('stay','switch')],*[sum(v[b][d] for v in s) for b in ('stay','switch') for d in ('lost','gain')],sum(v['selective'] for v in s),sum(v['den'] for v in s),min(v['selective'] for v in s)])
            if m==12:
                q=[r[key+'w'+str(i)] for r in cs for i in range(4)]
                print(key,'collision',sum(v['valid'] for v in q),min(v['margin'] for v in q),max(v['gap'] for v in q))

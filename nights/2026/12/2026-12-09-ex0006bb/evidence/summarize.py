import json,collections,math,statistics
from pathlib import Path
P=Path(__file__).parent
L=lambda name:json.loads((P/(name+'.json')).read_text())
R=L('trials');C=L('controls');S=L('stress');B=L('libraries');V=L('verification')
ret={};creative={};stress={};ctrl={}
for x in C:
 a=ctrl.setdefault(x['arm'],{'correct':0,'total':0});a['correct']+=x['ok'];a['total']+=1
for x in R:
 a=(creative.setdefault(x['arm'],{'correct':0,'total':0,'feasible':0,'candidate_evals':0,'pair_visits':0}) if x['kind']=='familiar' else ret.setdefault(str(x['budget']),{}).setdefault(x['arm'],{}).setdefault(x['kind'],{'correct':0,'total':0,'abstain':0,'candidate_evals':0,'per_seed':{}}))
 a['correct']+=x['ok'];a['total']+=1;a['candidate_evals']+=x['evaluated']
 if x['kind']=='familiar':a['feasible']+=x['feasible'];a['pair_visits']+=x['pair_visits']
 else:
  a['abstain']+=x['abstain'];s=a['per_seed'].setdefault(str(x['seed']),[0,0]);s[0]+=x['ok'];s[1]+=1
for x in S:
 a=stress.setdefault(str(x['rho']),{}).setdefault(str(x['sigma']),{}).setdefault(str(x['n']),{'correct':0,'total':0,'triple_correct':0,'triple_total':0,'sq':0.,'components':0,'per_seed':{}})
 for k in ('correct','total','triple_correct','triple_total','sq','components'):a[k]+=x[k]
 s=a['per_seed'].setdefault(str(x['seed']),[0,0]);s[0]+=x['correct'];s[1]+=x['total']
for rho in stress.values():
 for sig in rho.values():
  for a in sig.values():a['rmse']=math.sqrt(a['sq']/a['components'])
mem={}
for b in (16,32):
 for arm in ('recency','frequency','random','surprise','diversity','hybrid'):
  z=[x for x in B if x['budget']==b and x['arm']==arm]
  mem.setdefault(str(b),{})[arm]={'rare_distinct_mean':statistics.mean(len({tuple(v[:2]) for v in x['records'] if v[0]!=1}) for x in z),'routine_distinct_mean':statistics.mean(len({tuple(v[:2]) for v in x['records'] if v[0]==1}) for x in z),'record_visit_proxy':sum(x['visits'] for x in z),'max_records':max(len(x['records']) for x in z)}
out={'primary_verdict':'FAIL','gates':{k:'PASS' if v else 'FAIL' for k,v in V['gates'].items()}|{'C-01':'NOT RUN','D-01':'NOT RUN'},'control':ctrl,'retention':ret,'memory':mem,'creative':creative,'stress':stress,'counts':{'task_arm_rows':len(R)+len(C),'direct_reads':sum(x['total'] for x in S),'triple_reads':sum(x['triple_total'] for x in S),'verification_assertions':sum(V['checks'].values())},'runtime':L('runtime')}
(P/'results.json').write_text(json.dumps(out,indent=2)+'\n')

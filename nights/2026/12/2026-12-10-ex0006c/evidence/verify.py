# Independent scalar replay; no imports from run.py and no NumPy.
import math,json,csv,hashlib,collections,time
from pathlib import Path
P=Path(__file__).parent; d=8; I=[[float(i==j) for j in range(d)] for i in range(d)]
def matmul(A,B): return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def mv(A,x): return [sum(a*b for a,b in zip(row,x)) for row in A]
def sub(A,B): return [[a-b for a,b in zip(r,s)] for r,s in zip(A,B)]
def add(A,B): return [[a+b for a,b in zip(r,s)] for r,s in zip(A,B)]
def norm(x): return math.sqrt(sum(a*a for a in x))
def delta(a,b): return [x-y for x,y in zip(a,b)]
def close(a,b,tol=1e-10): return abs(a-b)<=tol*max(1,abs(a),abs(b))
def solve(A,b):
    # Gaussian elimination followed by back-substitution, unlike production inverse.
    M=[r[:]+[v] for r,v in zip(A,b)]
    for j in range(d):
        p=max(range(j,d),key=lambda i:abs(M[i][j]));M[p],M[j]=M[j],M[p]
        for i in range(j+1,d):
            f=M[i][j]/M[j][j]
            for k in range(j,d+1):M[i][k]-=f*M[j][k]
    y=[0.]*d
    for j in reversed(range(d)):y[j]=(M[j][-1]-sum(M[j][k]*y[k] for k in range(j+1,d)))/M[j][j]
    return y

def iterate(A,B,b,k):
    y=[0.]*d
    for _ in range(k):y=[a+c for a,c in zip(y,mv(B,delta(b,mv(A,y))))]
    return y

def replay(A,V,Q):
    Bs={0:I};B=I;W=I;H=I; Vwrong=[r[-1:]+r[:-1] for r in V];Qt=list(zip(*Q))
    for n in range(1,9):
        B=add(B,matmul(sub(V,matmul(B,Q)),Qt));W=add(W,matmul(sub(Vwrong,matmul(W,Q)),Qt));H=add(H,sub(I,matmul(A,H)))
        if n in (1,2,4,8):Bs[n]=B
    arms={f'N{n}K{k}':(B,k,n*2048,(k-1)*136 if n==0 else 120+256*(k-1)) for n,B in Bs.items() for k in (1,2,4,6)}
    arms.update(N0K5=(I,5,0,544),wrong_N8K2=(W,2,16384,376),neumann_N8K2=(H,2,8704,376),direct=(None,1,1920,120));return arms

def main():
    t=time.perf_counter(); checks=collections.Counter(); maxdiff=0
    def ck(cond,key):
        assert cond,key; checks[key]+=1
    ck(hashlib.sha256((P/'PROTOCOL.md').read_bytes()).hexdigest()==(P/'PROTOCOL.sha256').read_text().split()[0],'protocol hash')
    fixtures=json.loads((P/'fixtures.json').read_text()); results=json.loads((P/'results.json').read_text()); worlds=json.loads((P/'worlds.json').read_text()); wr={(r['seed'],r['spectrum'],r['world'],r['arm']):r for r in worlds}
    ck(len(fixtures)==54 and len(wr)==len(worlds)==1296,'world coverage')
    agg=collections.defaultdict(lambda:[0,0,0,0.,0.,0.,None,None,collections.defaultdict(lambda:[0,0])]); seen=set()
    with (P/'trials.csv').open() as f:
        reader=csv.DictReader(f)
        for fix in fixtures:
            seed,sp,w=fix['seed'],fix['spectrum'],fix['world'];A,U,V,Q,x,b=(fix[k] for k in ('A','U','V','Q','x','b'))
            ck(seed in (17,29,41) and sp in (.60,.35,.20) and w in range(6) and (seed,sp,w) not in seen,'fixture identity');seen.add((seed,sp,w))
            for mat in [U,V]:
                g=matmul(list(zip(*mat)),mat);ck(all(close(g[i][j],I[i][j]) for i in range(d) for j in range(d)),'orthogonal fixture')
            for i in range(d):
                u=[r[i] for r in U]; lam=sp+(1-sp)*i/(d-1); ck(all(close(v,lam*z) for v,z in zip(mv(A,u),u)),'spectrum')
            qq=matmul(A,V);ck(all(close(qq[i][j],Q[i][j]) for i in range(d) for j in range(d)),'calibration')
            for z,r in zip(x,b): ck(all(v in (-2,-1,0,1,2) for v in z) and norm(z)>0 and all(close(i,j) for i,j in zip(mv(A,z),r)),'query fixture')
            arms=replay(A,V,Q)
            for name,(B,k,sleep,awake) in arms.items():
                exact=joint=0;rr=rs=0.;probe=0.
                for i in range(d):
                    u=[r[i] for r in U]; rhs=mv(A,u); y=solve(A,rhs) if B is None else iterate(A,B,rhs,k);probe=max(probe,norm(delta(y,u)))
                for i,(z,r) in enumerate(zip(x,b)):
                    row=next(reader);ck((int(row['seed']),float(row['spectrum']),int(row['world']),row['arm'],int(row['query']))==(seed,sp,w,name,i),'trial coverage')
                    y=solve(A,r) if B is None else iterate(A,B,r,k);rel=norm(delta(y,z))/norm(z);res=norm(delta(mv(A,y),r))/norm(r);e=int([round(v) for v in y]==z);j=int(e and rel<=.05)
                    yy=[float(row[f'y{l}']) for l in range(d)];maxdiff=max(maxdiff,max(abs(a-b) for a,b in zip(y,yy)))
                    ck(all(close(a,b) for a,b in zip(y,yy)),'scalar output');ck(close(rel,float(row['relative_error'])) and close(res,float(row['relative_residual'])),'error metrics');ck(e==int(row['exact']) and j==int(row['joint']),'scores')
                    exact+=e;joint+=j;rr+=rel;rs+=res
                r=wr[seed,sp,w,name];ck((r['n'],r['exact'],r['joint'],r['sleep'],r['awake'])==(64,exact,joint,sleep,awake),'world counts costs');ck(close(r['mean_rel'],rr/64) and close(r['mean_res'],rs/64) and close(r['max_probe'],probe),'world diagnostics')
                g=agg[sp,name];g[0]+=64;g[1]+=exact;g[2]+=joint;g[3]+=rr;g[4]+=rs;g[5]=max(g[5],probe);g[6]=sleep;g[7]=awake;g[8][seed][0]+=joint;g[8][seed][1]+=64
        ck(next(reader,None) is None,'no excess trials')
    for r in results['aggregate']:
        n,e,j,rr,rs,pr,s,a,ps=agg[r['spectrum'],r['arm']];ck((n,e,j,s,a)==(r['n'],r['exact'],r['joint'],r['sleep'],r['awake']),'aggregate counts');ck(close(rr/n,r['mean_rel']) and close(rs/n,r['mean_res']) and close(pr,r['max_probe']),'aggregate diagnostics');ck(all(s+int(q)*a==v for q,v in r['cost'].items()) and all(close(r['per_seed'][str(k)],v[0]/v[1]) for k,v in ps.items()),'aggregate cost and seed')
    p={name:g for (sp,name),g in agg.items() if sp==.35};rate=lambda g:g[2]/g[0];c,base=p['N8K2'],p['N1K6'];kmin={str(n):next((k for k in (1,2,4,6) if rate(p[f'N{n}K{k}'])>=.95),None) for n in (0,1,2,4,8)}
    checks2=dict(candidate_floor=rate(c)>=.95,baseline_floor=rate(base)>=.95,noninferiority=rate(c)>=rate(base)-.05,per_seed_floor=min(v[0]/v[1] for g in [c,base] for v in g[8].values())>=.9,depth_substitution=kmin['8'] is not None and kmin['1'] is not None and kmin['8']<kmin['1'],lifecycle=c[6]+64*c[7]<base[6]+64*base[7])
    ck(checks2==results['primary_checks'] and kmin==results['kmin'],'primary gate');ck(results['planned']==results['scored']==checks['trial coverage']==82944 and results['invalid']==0,'denominator');ck(close(results['break_even'],(c[6]-base[6])/(base[7]-c[7])),'break even')
    verdict='PASS' if all(checks2.values()) else 'FAIL';ck(verdict==results['provisional_verdict'],'verdict')
    out=dict(status='PASS',scientific_verdict=verdict,checks=dict(checks),total_assertions=sum(checks.values()),max_scalar_output_difference=maxdiff,seconds=time.perf_counter()-t,limitations='Same assistant, independent scalar arithmetic and Gaussian elimination; verifies fixtures but does not independently regenerate RNG or instrument actual processor operations.')
    (P/'verification.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
if __name__=='__main__':main()

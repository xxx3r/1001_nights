import os
os.environ["OPENBLAS_NUM_THREADS"]="1"
import numpy as np, hashlib,json,tempfile,time,pathlib
h=lambda b:hashlib.sha256(b).hexdigest()
assert h(open('PROTOCOL.md','rb').read())==open('freeze.sha256').read().split()[0]
I=np.eye(8)
def digest(a):return h(a.tobytes())
def score(w,x,y):return int(np.sum(np.argmax(w@x,axis=0)==y))
def oracle(x,d):return (x.argmax(axis=0)+d)%8
def train(seed,k,d):
    x=np.random.default_rng([seed,k,0]).normal(size=(8,64))
    fast=np.roll(I,d,axis=0)
    y=x
    for _ in range(3):y=fast@y
    t=time.perf_counter_ns()
    fit=np.linalg.lstsq(x.T,y.T,rcond=None)[0].T-I
    ns=time.perf_counter_ns()-t
    grad=(y-x)@x.T/64
    u,s,v=np.linalg.svd(np.random.default_rng([seed,k,1]).normal(size=(8,8)))
    r=np.linalg.matrix_rank(fit)
    rnd=(u[:,:r]*np.linalg.norm(fit)/np.sqrt(r))@v[:r]
    return dict(fit=fit,gradient=grad,random=rnd,none=I-I,fold=fast@fast@fast-I),digest(np.vstack([x,y])),ns
def validation(seed,k):
    return np.random.default_rng([seed,k,2]).normal(size=(8,32))
def test(seed,k,w,d):
    rng=np.random.default_rng([seed,k,3])
    hits=0
    for j in range(16):
        binding=rng.permutation(8)
        tokens=rng.permutation(8)
        x=I[:,binding[tokens]]
        predicted=np.argsort(binding)[(w@x).argmax(0)]
        hits+=int(sum(predicted==np.argsort(binding)[(binding[tokens]+d)%8]))
    return hits
def read(p):return np.fromfile(p,dtype=float).reshape(3,8,8)
def atomic(p,b):
    q=p.with_suffix('.tmp')
    q.write_bytes(b)
    os.replace(q,p)
def verify(base,k,tag,parent,a,x,d):
    if tag!=k or k not in (1,2) or digest(base)!=parent or a.shape!=(8,8) or not np.isfinite(a).all():return False
    shadow=base.copy()
    shadow[k]+=a
    if not all(digest(base[j])==digest(shadow[j]) for j in range(3) if j!=k):return False
    y=oracle(x,d)
    n=score(shadow[k],x,y)
    return bool(n>=31 and n-score(base[k],x,y)>=4 and a.size<=64 and np.linalg.matrix_rank(a)<=8)
def run(seed,p):
    d=int(np.random.default_rng(seed).choice([1,3]))
    initial=np.stack([I,I,I]).tobytes()
    atomic(p,initial)
    row=dict(seed=seed,step=d,initial=h(initial),writes=[])
    ok=True
    for k,sign in [(1,1),(2,-1)]:
        base=read(p)
        parent=digest(base)
        arms,src,ns=train(seed,k,sign*d)
        x=validation(seed,k)
        offset=3*sign*d
        rec=dict(expert=k,predicate='tag='+str(k),signature='R8 -> R8',indices='entire selected matrix',source=src,parent=parent,fit_ns=ns,arms={})
        row['writes'].append(rec)
        for name,a in arms.items():
            passed=verify(base,k,k,parent,a,x,offset)
            rec['arms'][name]=dict(id=f'{seed}-{k}-{name}',patch=a.tolist(),rank=int(np.linalg.matrix_rank(a)),norm=float(np.linalg.norm(a)),valid=score(I+a,x,oracle(x,offset)),approved=passed,predicted_shift=offset%8,MAC=64)
        a=arms['fit']
        guards=[verify(base,k,t,b,z,x,offset) for t,b,z in [(0,parent,a),(k,'stale',a),(k,parent,a[:2]),(k,parent,np.full_like(a,np.nan)),(k,parent,I-I)]]
        rec['invalid_accepted']=guards
        ok &= not any(guards)
        if not rec['arms']['fit']['approved']:
            row['pass']=False
            return row
        if k==2:
            bx=validation(seed,1)
            rec['reuse_B_validation']=score(I+a,bx,oracle(bx,3*d))
            rec['reuse_veto']=rec['reuse_B_validation']<31
        base[k]+=a
        atomic(p,base.tobytes())
        del base
        cold=read(p)
        rec['cold']=digest(cold)
        rec['A_exact']=digest(cold[0]@I)==digest(I@I)
        rec['B_hits']=test(seed,1,cold[1],3*d)
        for name,a in arms.items():
            if name!='fit':rec['arms'][name]['raw_hits']=test(seed,k,I+a,offset)
        rec['arms']['fit']['raw_hits']=rec['B_hits'] if k==1 else test(seed,k,cold[2],offset)
        ok &= rec['A_exact'] and rec['B_hits']>=122 and rec['arms']['fit']['raw_hits']>=122
        if k==1:
            baseline=rec['arms']['none']['raw_hits']
            saved=cold[1].tobytes()
        else:
            rec['B_bytes_retained']=saved==cold[1].tobytes()
            rec['reuse_B_hits']=test(seed,1,cold[2],3*d)
            ok &= rec['B_bytes_retained']
        ok &= rec['B_hits']-baseline>=13
    atomic(p,initial)
    row['rollback']=p.read_bytes()==initial
    row['pass']=bool(ok and row['rollback'])
    return row
def controls():
    w=np.roll(I,1,axis=0)
    out=[]
    for alpha in [None,.25]:
        t=w if alpha is None else I+alpha*w
        target=np.linalg.matrix_power(t,3)
        delta=(target if alpha is None else (target-I)/alpha)-w
        u,s,v=np.linalg.svd(delta)
        for rank in (8,2):
            a=w+(u[:,:rank]*s[:rank])@v[:rank]
            err=float(np.linalg.norm((a if alpha is None else I+alpha*a)-t@(t@(t@I))))
            if rank==8:assert err<1e-10
            out.append([alpha,rank,err])
    return out
with tempfile.TemporaryDirectory() as tmp:
    results=dict(code=h(open(__file__,'rb').read()),controls=controls(),rows=[run(s,pathlib.Path(tmp)/'state') for s in [17,31,53,79,101]])
    json.dump(results,open('results.json','w'),indent=2)
    print(results['controls'])
    for r in results['rows']:print(r['seed'],r['pass'],[(w['B_hits'],w.get('reuse_B_hits'),[a['raw_hits'] for a in w['arms'].values()]) for w in r['writes']])

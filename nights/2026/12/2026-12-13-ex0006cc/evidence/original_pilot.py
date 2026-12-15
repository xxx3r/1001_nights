import torch, numpy as np, json, time, hashlib
from pathlib import Path
P=Path(__file__).parent
torch.set_num_threads(1)
D=4; C=3; H=48; BATCH=32; STEPS=128

def world(seed):
    rng=np.random.default_rng(seed); aa=[]; rr=[]; bb=[]
    for c in range(C):
        U=np.linalg.qr(rng.normal(size=(D,D)))[0]; A=(U*np.array([.65,.85,1.05,1.25]))@U.T
        R=rng.normal(size=(D,D)); R/=np.linalg.norm(R,2)
        aa.append(A); rr.append(R); bb.append(rng.normal(0,.2,D))
    A,R,b=[torch.tensor(np.array(v),dtype=torch.float32) for v in (aa,rr,bb)]
    def oracle(c,x):
        with torch.no_grad(): return torch.bmm(A[c],x[:,:,None]).squeeze(-1)+.3*torch.tanh(torch.bmm(R[c],x[:,:,None]).squeeze(-1)+b[c])
    return oracle

def step(m,o,c,b,x):
    r=b-o(c,x)
    return m(torch.cat((torch.nn.functional.one_hot(c,C).float(),b,x,r),dim=1))
def train(seed,o):
    torch.manual_seed(seed+1000); g=torch.Generator().manual_seed(seed+2000)
    c=torch.arange(C).repeat_interleave(256); x=torch.rand((len(c),D),generator=g)*2-1; b=o(c,x)
    m=torch.nn.Sequential(torch.nn.Linear(15,H),torch.nn.Tanh(),torch.nn.Linear(H,H),torch.nn.Tanh(),torch.nn.Linear(H,D))
    opt=torch.optim.Adam(m.parameters(),lr=.003)
    states={0:{k:v.clone() for k,v in m.state_dict().items()}}
    for n in range(1,9):
        for _ in range(STEPS):
            ids=torch.randint(len(c),(BATCH,),generator=g); ci,xi,bi=c[ids],x[ids],b[ids]
            y=torch.zeros_like(xi); losses=[]
            for k in range(6):
                delta=step(m,o,ci,bi,y); losses.append((delta-(xi-y)).square().mean()); y=(y+delta).detach()
            opt.zero_grad(); torch.stack(losses).mean().backward(); opt.step()
        if n in (1,8): states[n]={k:v.clone() for k,v in m.state_dict().items()}
    return m,states

def good(x,t): return (x-t).norm(dim=1)<=.05*t.norm(dim=1).clamp_min(.1)
@torch.no_grad()
def inv(m,o,c,b,k):
    x=torch.zeros_like(b)
    for _ in range(k): x=x+step(m,o,c,b,x)
    return x
@torch.no_grad()
def evaluate(m,states,seed,o):
    g=torch.Generator().manual_seed(seed+3000)
    x=(torch.rand((64,D),generator=g)*2-1)*.65
    c1=torch.randint(C,(64,),generator=g); c2=torch.randint(C,(64,),generator=g)
    h=o(c1,x); b=o(c2,h)
    sx=(torch.rand((64,D),generator=g)*2-1)*.65; sc=torch.randint(C,(64,),generator=g); sb=o(sc,sx)
    out={}
    for n,weights in states.items():
        m.load_state_dict(weights); rows=[]
        for k in range(1,7):
            hh=inv(m,o,c2,b,k); xx=inv(m,o,c1,hh,k); ss=inv(m,o,sc,sb,k)
            rows.append({'k':k,'single':int(good(ss,sx).sum()),'chain':int((good(hh,h)&good(xx,x)).sum()),'mean_final_relative_error':float(((xx-x).norm(dim=1)/x.norm(dim=1).clamp_min(.1)).mean())})
        drift=step(m,o,sc,sb,sx).norm(dim=1)
        out[n]={'exits':rows,'mean_zero_residual_drift':float(drift.mean())}
    return out
if __name__=='__main__':
    start=time.time(); results={}
    for seed in [62001,62002]:
        o=world(seed); m,s=train(seed,o); results[str(seed)]=evaluate(m,s,seed,o)
        print(seed, {n:[r['chain'] for r in d['exits']] for n,d in results[str(seed)].items()},flush=True)
    out={'status':'DEVELOPMENT_ONLY','plan_sha256':hashlib.sha256((P/'DEV_PLAN.md').read_bytes()).hexdigest(),'torch':torch.__version__,'params':sum(p.numel() for p in m.parameters()),'calibration_count_per_world':768,'development_count_per_world_per_exit':64,'results':results,'elapsed_seconds':time.time()-start,'limitations':'No final seeds, full cost accounting, independent verifier, strong baseline or frozen scientific verdict.'}
    (P/'results.json').write_text(json.dumps(out,indent=2)+'\n')

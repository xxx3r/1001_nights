import original_pilot as p
import torch, json, time, hashlib
from pathlib import Path
P=Path(__file__).parent
class Net(torch.nn.Module):
    def __init__(self):
        super().__init__(); self.net=torch.nn.Sequential(torch.nn.Linear(15,48),torch.nn.Tanh(),torch.nn.Linear(48,48),torch.nn.Tanh(),torch.nn.Linear(48,16)); torch.nn.init.zeros_(self.net[-1].weight); torch.nn.init.zeros_(self.net[-1].bias)
    def forward(self,z):
        r=z[:,-4:]; return .7*r+torch.bmm(self.net(z).reshape(-1,4,4),r[:,:,None]).squeeze(-1)
def train(seed,o,steps):
    torch.manual_seed(seed+1000); g=torch.Generator().manual_seed(seed+2000)
    c=torch.arange(3).repeat_interleave(256); x=torch.rand((len(c),4),generator=g)*2-1; b=o(c,x); m=Net(); opt=torch.optim.Adam(m.parameters(),lr=.003)
    states={0:{k:v.clone() for k,v in m.state_dict().items()}}
    for n in range(1,9):
        for _ in range(steps):
            ids=torch.randint(len(c),(32,),generator=g); ci,xi,bi=c[ids],x[ids],b[ids]; y=torch.zeros_like(xi); losses=[]
            for k in range(6):
                delta=p.step(m,o,ci,bi,y); losses.append((delta-(xi-y)).square().mean()); y=(y+delta).detach()
            opt.zero_grad(); torch.stack(losses).mean().backward(); opt.step()
        if n in (1,8): states[n]={k:v.clone() for k,v in m.state_dict().items()}
    return m,states

def test(rows):
    def sums(n,k):return sum(v[n]['exits'][k-1]['chain'] for v in rows.values())
    ks={n:next((k for k in [1,2,4,6] if sums(n,k)>=.9*64*len(rows)),99) for n in (1,8)}
    return bool(all(v[1]['exits'][5]['chain']>=58 and v[8]['exits'][1]['chain']>=58 for v in rows.values()) and sums(1,2)<.9*64*len(rows) and sums(8,2)>=sums(1,6)-.05*64*len(rows) and ks[8]<ks[1])
def run(seeds,steps):
    out={}
    for seed in seeds:
        o=p.world(seed); m,s=train(seed,o,steps); out[seed]=p.evaluate(m,s,seed,o); print(steps,seed,{n:[r['chain'] for r in d['exits']] for n,d in out[seed].items()},flush=True)
    return {'rows':out,'qualifies':test(out)}
if __name__=='__main__':
    start=time.time(); attempts=[]; selected=None; confirm=None
    for steps in (64,256):
        result=run([62001,62002],steps); attempts.append({'steps':steps,**result})
        if result['qualifies']:
            selected=steps; confirm=run([62003,62004],steps); break
    out={'plan_sha256':hashlib.sha256((P/'QUALIFICATION.md').read_bytes()).hexdigest(),'attempts':attempts,'selected':selected,'confirmation':confirm,'qualifies':bool(confirm and confirm['qualifies']),'elapsed':time.time()-start}
    (P/'qualification.json').write_text(json.dumps(out,indent=2)+'\n'); print('QUALIFIES',out['qualifies'],flush=True)

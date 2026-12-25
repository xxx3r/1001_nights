"""Exact switch counterexample and post hoc same-function patch audit."""
from run import *
from itertools import product
p=list(product((0,1),repeat=2))
f=[np.diag([1-i*j,i*j]) for i,j in p]
delta=f[3]-f[2]-f[1]+f[0]
assert all(np.linalg.matrix_rank(x)==1 for x in f) and np.linalg.matrix_rank(delta)==2
print('switch output ranks 1 1 1 1; contrast rank 2')
# Coordinate ablation after first transition. A matched linear map must travel with its representation.
moved=[];naive=[];control=[]
for w in range(10101,10109):
    f=np.load(f'{w}.npz')
    U,L,W,G,V=[f['D1'+str(k)] for k in range(5)]
    H=np.linalg.inv(U)
    z=f['D1z'][:,:,0].reshape(-1,16)
    q=np.eye(4).repeat(256,axis=0)
    J=np.eye(16);J[0,0]=0
    def go(z):
        for _ in range(2):z=block('D',z,q,W,G,V)[0]
        return z@L
    def run_x(x):
        for _ in range(2):x=x+(np.tanh(x@(U@W))*(q@G))@(V@H)
        return x@(U@L)
    restored=go(z)
    assert np.max(abs(restored-f['D1pred'][:,:,-1].reshape(-1,16)))<1e-8
    ref=go(z@J)
    moved.append(np.max(abs(ref-run_x(z@H@(U@J@H)))))
    naive.extend(np.linalg.norm(ref-run_x(z@H@J),axis=1))
    control.extend(np.linalg.norm(ref-restored,axis=1))
assert max(moved)<1e-8
print('conjugated patch max absolute discrepancy',max(moved))
print('median L2 naive discrepancy',np.median(naive),'median L2 original effect',np.median(control))

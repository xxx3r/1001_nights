"""Rebuild the exact selected arrays in an isolated directory from 02AA."""
import json, hashlib, os
from pathlib import Path
import aa_run
import numpy as np
def check(p, manifest):
    expected = {line.split()[1]:line.split()[0] for line in manifest.read_text().splitlines()}
    assert hashlib.sha256(p.read_bytes()).hexdigest()==expected[str(p)],p
pick=json.loads(Path('selection.json').read_text())
Path('parents').mkdir(exist_ok=True)
Path('work').mkdir(exist_ok=True)
for w in range(12101,12109):
    os.chdir('work')
    aa_run.run(w,pick)
    check(Path(f'{w}.npz'),Path('../parent.sha256'))
    with np.load(f'{w}.npz') as f:
        keys=['X','test','u','P','M']+[a+str(pick[a])+str(i) for a in ('DI','EI','DO','EO','DH','EH','BI') for i in range(5)]
        np.savez(f'../parents/{w}.npz',**{k:f[k] for k in keys})
    os.chdir('..')
    check(Path(f'parents/{w}.npz'),Path('parents.sha256'))

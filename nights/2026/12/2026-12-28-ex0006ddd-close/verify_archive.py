"""Check tracked evidence and, optionally, each private source ZIP in a folder."""
import csv, hashlib, sys, zipfile
from pathlib import Path
from collections import Counter
root=Path(__file__).resolve().parent
d=root.parent/'2026-12-21-ex0006ddd'
paths={'01':d/'history/01','01B':d/'history/01B','01C':d/'history/01C','02A':d/'02A','02AA':d/'02AA','02B':root.parent/'2026-12-24-ex0006ddd-02b','02BBB':root/'02B3','02BBBB':root/'02B4',**{'02B'+i:root/('02B'+i) for i in '567'}}
def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()
if not __debug__:raise RuntimeError('Enable assertions')
rows=list(csv.DictReader((root/'inventory.csv').open()))
for r in rows:
    p=paths[r['night']]/r['member']
    if r['storage']=='git' or p.exists():assert digest(p)==r['sha256'],p
    elif r['member'].startswith('parents/'):assert digest(root/'02B7'/r['member'])==r['sha256'],p
    else:assert r['storage']=='regenerate' and p.suffix=='.npz',p
print('ZIP members',Counter(r['storage'] for r in rows))
for directory in list(paths.values())+[root.parent/'2026-12-24-ex0006ddd-02bb']:
    for line in (directory/'MANIFEST.sha256').read_text().splitlines():
        h,name=line.split(maxsplit=1)
        p=directory/name
        if p.exists():assert digest(p)==h,p
        else:assert any(r['sha256']==h and r['storage']=='regenerate' and paths[r['night']]==directory and r['member']==name for r in rows),p
    print(directory.name,'receipts checked')
if len(sys.argv)>1:
    for line in (root/'archives.sha256').read_text().splitlines():
        h,name=line.split(maxsplit=1)
        p=Path(sys.argv[1])/name
        assert digest(p)==h,p
        expected={r['member']:r['sha256'] for r in rows if r['night']==name.split('_')[1]}
        with zipfile.ZipFile(p) as z:
            assert {n:hashlib.sha256(z.read(n)).hexdigest() for n in z.namelist() if not n.endswith('/')}==expected,p
        print(name,'verified')

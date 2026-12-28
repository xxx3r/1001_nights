"""Run one closed night in a fresh directory, check new arrays against original bytes."""
from pathlib import Path
import shutil,sys,os,subprocess,hashlib
base=Path(__file__).resolve().parent
d=base.parent/'2026-12-21-ex0006ddd'
sources={k:d/'history'/k for k in ['01','01B','01C']}
sources.update({k:d/k for k in ['02A','02AA']})
sources.update({k:base.parent/('2026-12-24-ex0006ddd-'+k.lower()) for k in ['02B','02BB']})
sources.update({'02B'+i:base/('02B'+i) for i in '34567'})
steps=dict(zip(list(sources)[5:],['run check compress report audit','experiment report audit','run report margins audit','trick audit probe','surf plan mirror shooting controls certify reach verify summary','instrument relevant repeats teach report audit stress replay_stress witness figure','run score check dose figure']))
if len(sys.argv)!=3 or sys.argv[1] not in sources or not __debug__:
    sys.exit('python replay.py <'+ '|'.join(sources)+'> <new-directory> (assertions required)')
night=sys.argv[1]
target=Path(sys.argv[2]).resolve()
if target.is_relative_to(base.parent):sys.exit('Use a directory outside the source month')
subprocess.run([sys.executable,str(base/'verify_archive.py')],check=True)
shutil.copytree(sources[night],target)
if night.startswith('02B') and night!='02B7':
    shutil.copytree(base/'02B7/parents',target/'parents')
expected={}
for line in (target/'MANIFEST.sha256').read_text().splitlines():
    digest,name=line.split(maxsplit=1)
    if name.endswith('.npz') and '/' not in name:
        expected[name]=digest
        if not name.startswith('school') or night!='02B7':(target/name).unlink(missing_ok=True)
os.environ['OPENBLAS_NUM_THREADS']='1'
def run(script,*args):
    subprocess.run([sys.executable,script+'.py',*args],cwd=target,check=True)
if night in steps:
    for script in steps[night].split():run(script,'parents')
else:
    run('run')
    run('verify',*[Path(n).stem for n in expected])
if night=='02BB':
    subprocess.run(['sha256sum','-c','MANIFEST.sha256'],cwd=target,check=True)
for name,h in expected.items():
    assert hashlib.sha256((target/name).read_bytes()).hexdigest()==h,name
print(night,len(expected),'top-level arrays matched, including any fixed heads')
# Timing is measured anew. Never discard a changed scientific column.
if night.startswith('02B'):
    import csv
    for original in sources[night].glob('*.csv'):
        new=target/original.name
        if new.read_bytes()==original.read_bytes():continue
        if night=='02B5' and original.name.startswith(('plan','shoot')):
            def without_cpu(path):
                with path.open(newline='') as stream:
                    return [{k:v for k,v in r.items() if k!='cpu'} for r in csv.DictReader(stream)]
            assert without_cpu(original)==without_cpu(new),new
        else:raise ValueError(new)

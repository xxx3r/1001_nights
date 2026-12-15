# Independent arithmetic check of aggregate records, not a replay of neural predictions.
import json, hashlib, pathlib
p=pathlib.Path(__file__).parent
r=json.loads((p/'qualification.json').read_text())
assert hashlib.sha256((p/'QUALIFICATION.md').read_bytes()).hexdigest()==r['plan_sha256']
assert [a['steps'] for a in r['attempts']]==[64,256]
assert r['selected'] is None and r['confirmation'] is None and not r['qualifies']
for a in r['attempts']:
    assert set(a['rows'])=={'62001','62002'}
    for world in a['rows'].values():
        assert set(world)=={'0','1','8'}
        for d in world.values():
            assert [e['k'] for e in d['exits']]==list(range(1,7))
            assert all(0<=e['chain']<=64 and 0<=e['single']<=64 for e in d['exits'])
            assert d['mean_zero_residual_drift']==0
        for n in ('1','8'):
            assert world[n]['exits'][1]['chain']==64
            assert world[n]['exits'][5]['chain']==64
    assert a['qualifies'] is False
print('PASS: plan hash, two-attempt cap, world/exit coverage, aggregate bounds, K2 ceiling and zero drift. Not independent prediction verification.')

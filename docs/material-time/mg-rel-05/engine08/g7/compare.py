"""Check repeatability of paired scratch waves, including metadata status."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(path):
    wave = json.loads(path.read_text())
    rows = {(trial['grammar'],trial['root'],r['g'],r['tag']):r for trial in wave['runs'] for r in trial['rows']}
    expected = {(gr,root,g,t) for gr,root in [('TD',0),('B',1)] for g in range(3,8) for t in ('base','10')}
    assert rows.keys()==expected and sum(len(r['rows']) for r in wave['runs']) == 20
    assert wave['minimum_available_kib'] >= 7*1024**2
    for row in rows.values():
        assert row['growth']=='COMPUTED' and row['gap']['status']=='COMPUTED'
        assert row['gap']['gap']>0
    return rows, {k:v for k,v in wave.items() if k != 'runs'}


def compare():
    a, first = read(HERE/'wave1.json')
    b, second = read(HERE/'wave2.json')
    for key in a:
        for field in ('graph','digest','metadata','event'):
            assert a[key][field] == b[key][field], (key,field)
    error = max(abs(a[k]['gap']['gap']/b[k]['gap']['gap']-1) for k in a)
    assert error <= 1e-7
    return dict(pairs=len(a), max_relative_gap_difference=error, waves=[first,second])


if __name__ == '__main__':
    print(json.dumps(compare(),indent=2,allow_nan=False))

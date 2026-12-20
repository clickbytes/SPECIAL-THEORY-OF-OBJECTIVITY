"""Cross-check E1 from raw arm rows, including h208 after gate short-circuit."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.stats import beta

root = Path(sys.argv[1])
pilot = json.loads(Path(sys.argv[2]).read_text())
assert pilot['authorization']['status_counts'] == {'COMPUTED': 832}
records = {(r['history'], r['root'], r['kernel']): r for r in pilot['records']}
arms = ['candidate', 'shuffle', 'identity', 'balanced']
blocks = []
minority = []
for h in range(201, 209):
    block = {}
    for g in (6, 7):
        shares = {}
        for r in (0, 1):
            values = {}
            if g == 7:
                prefix = root / f'f50-h{h}-r{r}-q05000-a02500-b02500-TD-candidate'
                match = prefix.with_name(prefix.name.replace('TD-candidate','TD-shuffle-candidate'))
                seq, perm = [np.load(p/'sequence-g7.npy', allow_pickle=False) for p in (prefix,match)]
                assert seq.shape == perm.shape == (55987,) and np.any(seq != perm)
                start = 0
                for size in range(3,8):
                    end = (6**size-1)//5
                    assert seq[start:end].sum() == perm[start:end].sum()
                    start = end
            for k in arms:
                path = root / f'f50-h{h}-r{r}-q05000-a02500-b02500-TD-{k + ("-candidate" if k == "shuffle" else "")}'
                rec = records[h, r, k]
                def read(tag):
                    return json.loads((path / f'g{g}-{tag}.json').read_text())
                growth = read('growth')
                x = growth['D_count'] / growth['total_substitutions']
                if g == 7:
                    minority.append(min(x, 1-x))
                shares[r, k] = np.array([growth['local']['active_D_share'], x])
                for tag in ('base', '10'):
                    row = read(tag)
                    traps = read(tag+'-trap')['F']
                    assert traps['64'] == row['bridges']['F64'] == rec['f64'][str(g)][tag]['F64']
                    modes = read(tag+'-modes')['modes']
                    plateau = read(tag+'-spectrum')['spectrum']['plateau']
                    v = {'F'+i: n for i, n in traps.items()}
                    for rank in ('8', '16'):
                        v['PR'+rank] = modes[rank]['PR']
                        for cutoff, value in modes[rank]['trap_share'].items():
                            v[f'trap{cutoff}_rank{rank}'] = value
                    v.update(octaves=plateau['octaves'], median=plateau['median'])
                    values[k, tag] = v
            assert shares[r,'candidate'][1] == shares[r,'shuffle'][1]
            for tag in ('base', '10'):
                for metric, value in values['candidate',tag].items():
                    block[f'g{g}/r{r}/{tag}/shuffle-candidate/{metric}'] = values['shuffle',tag][metric]-value
                for k in ('balanced', 'identity'):
                    block[f'g{g}/r{r}/{tag}/{k}-candidate/F64'] = values[k,tag]['F64']-values['candidate',tag]['F64']
        for k in arms:
            for name, value in zip(('active','cumulative'), shares[1,k]-shares[0,k]):
                block[f'g{g}/{k}/{name}'] = value
    blocks.append(block)
names = list(blocks[0])
x = np.array([[b[n] for n in names] for b in blocks])
assert np.isfinite(x).all()
boot = x[np.random.default_rng(815).integers(8, size=(10000,8))].mean(axis=1)
se = boot.std(axis=0, ddof=1)
avg = x.mean(axis=0)
crit = np.quantile(np.max(abs(boot-avg)/np.where(se>0,se,1),axis=1),.95,method='higher')
table = {n: dict(mean=m, low=m-crit*s, high=m+crit*s, positive=int(sum(x[:,i]>0)))
         for i,(n,m,s) in enumerate(zip(names,avg,se))}
for r in (0,1):
    a = table[f'g7/r{r}/10/shuffle-candidate/F64']
    b = pilot['primary_directed_family']['contrasts'][f'f64_shuffle_minus_candidate_10_g7:r{r}']
    assert a['mean'] == b['estimate'] and a['positive'] == 8
for n in ('active','cumulative'):
    assert table[f'g7/candidate/{n}']['mean'] == pilot['continuous']['contrasts'][f'{n}_root_gap_g7:candidate']['estimate']
gates = {}
for k,v in pilot['g1']['exact_binomial'].items():
    assert not v['missing'] and v['trials']==8 and min(minority)>=.05
    gates[k] = dict(first_six=v['statuses'][:6].count('PASS'), lower12=beta.ppf(.05/12,v['successes'],9-v['successes']))
null = {}
for g in (6, 7):
    steps = (6**g-1)//5
    gap, total = 1., 0.
    for j in range(steps):
        total += .75 * gap
        gap *= 1 - 1.5/(6+5*j)
    null[g] = dict(active=gap, cumulative=total/steps)
print(json.dumps(dict(identity_expectation=null, gates=gates, minimum_minority=min(minority), columns=len(names),
                      secondary_simultaneous=table, paired_rows=blocks), indent=2, allow_nan=False))

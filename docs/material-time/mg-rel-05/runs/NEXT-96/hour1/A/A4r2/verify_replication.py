"""Independent native replay and block inverse checks at fixed, result-blind checkpoints."""
from pathlib import Path
import hashlib
import json
import sys
import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[4]
sys.path.insert(0,str(LAB))
from recovery01.experiment import Draws, Growth
from deduction.transport.bridges import cut_volumes
sys.path.insert(0,str(LAB/'review04'))
from check04 import adj,gap

SUBSET=(1,32,64,96,128)


def digest(x):
    return hashlib.sha256(x).hexdigest()


def replay(history):
    h=history['h']
    rng=[np.random.Generator(np.random.PCG64([0x4e394135,h,s])) for s in range(4)]
    draws=Draws(np.array([rng[0].integers(1+5*i) for i in range(9331)]),*(s.random(9331) for s in rng[1:]))
    records={(r['root'],r['g'],r['band']):r for r in history['measurements']}
    checked=[]
    for entry in history['selection']:
        r=entry['root']
        base=Growth(r)
        base.grow(draws,3)
        arms={'control':base}
        if entry['feasible']:
            for band in ('short','middle','far'):
                net=Growth(r)
                net.grow(draws,3)
                for pair in entry[band+'_switches'].split():
                    i,j=map(int,pair.split('-'))
                    (a,b),(c,d)=net.edges[i],net.edges[j]
                    net.edges[i],net.edges[j]=(a,d),(c,b)
                net.reindex(174)
                arms[band]=net
        for g in (3,5,6):
            for band,net in arms.items():
                target=records[r,g,band]
                net.grow(draws,g,None if band=='control' else base.births)
                raw=np.asarray(net.edges,dtype='<i4')
                assert digest(raw.tobytes())==target['edges_sha256']
                assert digest(bytes(net.tags))==target['tags_sha256']
                assert digest(bytes(net.births))==target['births_sha256']
                row=dict(h=h,root=r,band=band,g=g)
                if g==6:
                    cuts=cut_volumes(raw)
                    m=len(raw)
                    assert sum((u+1)*(2*m+1-u) for u in cuts)==target['Z']
                    assert sum(u*(2*m-u) for u in cuts)/(2*m*m)==target['U']
                    lam,residual,iterations=gap(adj(raw,int(raw.max())+1))
                    error=abs(lam/target['gap']-1)
                    assert error<1e-7
                    row.update(error=error,residual=residual,iterations=iterations)
                checked.append(row)
    return checked


def verify_statistics(histories):
    from scipy.stats import binomtest, ttest_1samp
    reference=json.loads((HERE/'analysis.json').read_text())
    eligible=[record for record in histories if record['eligible']]
    n=len(eligible)
    assert n==reference['eligible']
    clopper=binomtest(n,128).proportion_ci(method='exact')
    np.testing.assert_allclose(clopper,reference['feasibility_interval95'],rtol=0,atol=1e-10)
    for record in histories:
        choices=record['selection']
        support=(len(choices)==2 and all(r['feasible'] and
            10*(max(r[k+'_Z'] for k in ('short','middle','far'))-
                min(r[k+'_Z'] for k in ('short','middle','far')))<=r['Z0'] for r in choices))
        assert record['eligible']==support
    eligible=[r for r in eligible if not r['errors']]
    n=len(eligible)
    assert n==reference['measured']
    if n<2:
        return
    rng=np.random.Generator(np.random.PCG64([0x4e394135,0,8]))
    weights=np.array([np.bincount(indices,minlength=n) for indices in rng.integers(n,size=(20000,n))])/n
    ps=[]
    deviations=[]
    scales=[]
    means=[]
    for contrast in reference['table']:
        hi,lo=contrast['ratio'].split('/')
        g=contrast['g']
        data=[]
        for record in eligible:
            by={(x['root'],x['band']):x for x in record['measurements'] if x['g']==g}
            values=[]
            for root in (0,1):
                a,b=by[root,hi],by[root,lo]
                values.append([np.log(a['gap']/b['gap']),a['U']-b['U'],a['Z']-b['Z']])
            data.append(values)
        data=np.asarray(data)
        paired=data.mean(axis=1)
        x=paired[:,0]
        np.testing.assert_allclose(np.exp(data[:,:,0].mean(axis=0)),contrast['roots'])
        np.testing.assert_allclose(paired.mean(axis=0),[np.log(contrast['estimate']),contrast['delta_U'],contrast['delta_Z']])
        assert int(sum(x>0))==contrast['positive']
        test=ttest_1samp(x,0.)
        np.testing.assert_allclose(test.pvalue,contrast['raw_p'],rtol=1e-8,atol=0)
        np.testing.assert_allclose(np.exp(test.confidence_interval(.9875)),contrast['simultaneous95'])
        ps.append(test.pvalue)
        samples=weights@x
        sd=np.std(samples,ddof=1)
        np.testing.assert_allclose(np.exp(np.quantile(samples,[.025,.975])),contrast['bootstrap95'])
        means.append(x.mean())
        scales.append(sd)
        deviations.append(abs(samples-x.mean())/sd)
    threshold=np.quantile(np.max(deviations,axis=0),.95)
    running=0.
    for j,key in enumerate(sorted(range(4),key=ps.__getitem__)):
        running=max(running,min(1,(4-j)*ps[key]))
        contrast=reference['table'][key]
        np.testing.assert_allclose(running,contrast['holm_p'],rtol=1e-8,atol=0)
        np.testing.assert_allclose(np.exp(means[key]+np.array([-1,1])*threshold*scales[key]),contrast['bootstrap_joint95'])
    expected=np.log([1.193993246324474,1.364687281252182])
    observed=np.array(means[-2:])
    for name,pred in [('graded',expected),('constant',[0,0]),('early',[expected.sum(),0]),('late',[0,expected.sum()])]:
        np.testing.assert_allclose(sum((observed-pred)**2)/2,reference['forecast']['mse'][name])


def main():
    histories=[]
    for h in range(1,129):
        file=HERE/'history'/f'h{h:03d}.json'
        wrapped=json.loads(file.read_text())
        record=wrapped['record']
        assert wrapped['sha256']==digest(json.dumps(record,sort_keys=True).encode())
        assert record['h']==h and record['namespace']==0x4e394135
        assert record['freeze_sha256']==digest((HERE/'FREEZE.sha256').read_bytes())
        histories.append(record)
    verify_statistics(histories)
    checks=[]
    for h in SUBSET:
        checks.extend(replay(histories[h-1]))
        print('Replayed',h,flush=True)
    out=dict(checked_histories=len(histories),subset=list(SUBSET),checks=checks,
             max_gap_error=max(x['error'] for x in checks if x['g']==6),
             max_residual=max(x['residual'] for x in checks if x['g']==6))
    path=HERE/'verification.json'
    text=json.dumps(out,indent=2,sort_keys=True)+'\n'
    if path.exists():
        assert path.read_text()==text
    else:
        tmp=path.with_suffix('.tmp')
        tmp.write_text(text)
        tmp.replace(path)
    print(len(checks),out['max_gap_error'],out['max_residual'])


if __name__=='__main__':
    main()

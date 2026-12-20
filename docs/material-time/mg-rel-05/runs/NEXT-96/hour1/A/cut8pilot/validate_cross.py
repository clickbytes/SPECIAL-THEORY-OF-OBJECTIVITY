"""Independent native replay for the exploratory crossing pilot."""
from pathlib import Path
import sys
import json
import hashlib
import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[4]
sys.path.insert(0,str(LAB))
from recovery01.experiment import Draws,Growth
sys.path.insert(0,str(LAB/'review04'))
from check04 import adj,gap
sys.path.insert(0,str(HERE.parent/'cut8'))
from verify import replay,bfs


def digest(b):
    return hashlib.sha256(b).hexdigest()


def validate(record):
    h=record['history']
    rng=[np.random.Generator(np.random.PCG64([0x4e394138,h,s])) for s in range(4)]
    draws=Draws(np.array([rng[0].integers(1+5*i) for i in range(9331)]),*(s.random(9331) for s in rng[1:]))
    index={(r['root'],r['g'],r['arm']):r for r in record['rows']}
    tested=0
    errors=[]
    for item in record['selections']:
        if not item.get('witness'):
            continue
        r=item['root']
        base=Growth(r)
        base.grow(draws,3)
        w=item['witness']
        row=dict(history=32*0x4e394138+h,root=r,band='far',mode=1,witness=w)
        replay(row,np.array(base.edges),np.array(base.tags),bfs(base.edges))
        sides=[i in set(w['cut']) for i in range(174)]
        arms={'control':base}
        for band in ('low','high'):
            net=Growth(r)
            net.grow(draws,3)
            for i,j in w[band]['switches']:
                (a,b),(c,d)=net.edges[i],net.edges[j]
                net.edges[i],net.edges[j]=(a,d),(c,b)
            net.reindex(174)
            arms[band]=net
        for g in (3,5,6):
            while len(base.edges)<6**g:
                i=draws.slots[len(base.births)]
                first={net.edges[i][0] for net in arms.values()}
                assert len(first)==1
                sides.extend([sides[first.pop()]]*4)
                base.step(draws)
                for k in ('low','high'):
                    arms[k].step(draws,base.births)
            for k,net in arms.items():
                target=index[r,g,k]
                raw=np.asarray(net.edges,dtype='<i4')
                assert digest(raw.tobytes())==target['edges_sha256']
                assert digest(bytes(net.tags))==target['tags']
                assert digest(bytes(net.births))==target['births']
                assert digest(bytes(sides))==target['cut']
                assert sum(len(net.incident[v]) for v,inside in enumerate(sides) if inside)==target['volume']
                assert sum(sides[x]!=sides[y] for x,y in net.edges)==target['crossing']==index[r,3,k]['crossing']
                if g==6 and h in (1,8,16):
                    value,residual,_=gap(adj(raw,int(raw.max())+1))
                    errors.append(abs(value/target['gap']-1))
                    assert errors[-1]<1e-7
                tested+=1
    return tested,errors


def main():
    records=[json.loads((HERE/f'h{h:02d}.json').read_text()) for h in range(1,17)]
    checks=0
    errors=[]
    for record in records:
        n,err=validate(record)
        checks+=n
        errors.extend(err)
        print(record['history'],checks,flush=True)
    stats=json.loads((HERE/'analysis.json').read_text())
    complete=[r for r in records if r['complete']]
    n=stats['complete']
    assert len(complete)==n
    rng=np.random.Generator(np.random.PCG64([0x4e394138,0,8]))
    weights=np.array([np.bincount(v,minlength=n) for v in rng.integers(n,size=(20000,n))])/n
    pvalues=[]
    for entry in stats['table']:
        data=[]
        for r in complete:
            values={(v['root'],v['arm']):v for v in r['rows'] if v['g']==entry['g']}
            ratios=[]
            for root in (0,1):
                a,b=values[root,'high'],values[root,'low']
                ratios.append([a['gap']/b['gap'],a['crossing']/b['crossing']])
            data.append(np.sqrt(np.prod(ratios,axis=0)))
        increments=np.log(data)
        for j,k in enumerate(('gap','conductance')):
            x=increments[:,j]
            np.testing.assert_allclose(np.exp(x.mean()),entry[k]['estimate'])
            np.testing.assert_allclose(np.exp(np.quantile(weights@x,[.025,.975])),entry[k]['interval95'])
        patterns=2*((np.arange(2**n)[:,None]>>np.arange(n))%2)-1
        x=increments[:,0]
        p=float(np.mean(abs(patterns@x)>=abs(x.sum())-1e-14))
        np.testing.assert_allclose(p,entry['raw_p'])
        pvalues.append(p)
    adjusted=0.
    for j,key in enumerate(sorted(range(3),key=pvalues.__getitem__)):
        adjusted=max(adjusted,min(1,(3-j)*pvalues[key]))
        np.testing.assert_allclose(adjusted,stats['table'][key]['holm_p'])
    summary=dict(native_graphs=checks,independent_g6_gaps=len(errors),max_relative_error=max(errors,default=None))
    text=json.dumps(summary,indent=2,sort_keys=True)+'\n'
    path=HERE/'verification.json'
    if path.exists():
        assert path.read_text()==text
    else:
        tmp=path.with_suffix('.tmp')
        tmp.write_text(text)
        tmp.replace(path)
    print(summary)


if __name__=='__main__':
    main()

"""Independent REC01 checks. Execute with BLAS=1 in this folder."""
from pathlib import Path
import itertools
import json
import hashlib
from statistics import mean
import numpy as np
from scipy.sparse import csr_matrix, diags, eye
from scipy.sparse.csgraph import breadth_first_order
from scipy.sparse.linalg import eigsh

BASE = Path(__file__).resolve().parents[1] / 'recovery01'
ARMS = ('control','memory','memory_passive','topology','topology_passive')
RADII = (1,2,4,8,16)


def adj(edges,n):
    u,v = edges.T
    assert u.min()>=0 and v.min()>=0 and np.all(u!=v)
    a = csr_matrix((np.ones(len(u)),(u,v)),shape=(n,n))
    a = a+a.T
    assert a.max()==1 and a.nnz==2*len(edges)
    return a


def balls(a, sources):
    """Truncated boolean powers of I+A, with source columns only."""
    reach = csr_matrix((np.ones(len(sources),bool),(sources,np.arange(len(sources)))),
                       shape=(a.shape[0],len(sources)))
    step = (a+eye(a.shape[0])).astype(bool)
    result = []
    for r in range(1,17):
        reach = step @ reach
        if r in RADII:
            result.append(reach.getnnz(axis=0))
    return np.stack(result,axis=1)


def gap(a):
    d = diags(a.getnnz(axis=0).astype(float))
    l = d-a
    w,v = eigsh(l,M=d,k=2,sigma=-1e-6,which='LM',tol=1e-11,
                 v0=np.random.default_rng(99).normal(size=a.shape[0]))
    assert abs(w[0])<1e-12 and w[1]>1e-12
    assert np.linalg.norm(l@v-(d@v)*w)<1e-10
    return w[1]


def traps(a):
    """Exact bridge detection via fundamental cycles of the BFS tree."""
    n = a.shape[0]
    queue, par = breadth_first_order(a,0,directed=False)
    assert len(queue)==n
    # Fundamental non-tree paths increment a cut counter up to their LCA.
    crossing = [0]*n
    depth = [0]*n
    size = [1]*n
    par = par.tolist()
    for u in queue.tolist()[1:]:
        depth[u] = depth[par[u]]+1
    for u,v in zip(*[x.tolist() for x in a.nonzero()]):
        if u>=v or par[u]==v or par[v]==u:
            continue
        while u!=v:
            if depth[u]<depth[v]:
                u,v = v,u
            crossing[u]+=1
            u = par[u]
    vertices = queue.tolist()[1:]
    for u in reversed(vertices):
        size[par[u]] += size[u]
    # In a rooted tree all qualifying small cut sides are nested or disjoint.
    # Complement-side cuts can overlap small subtrees, so use a path counter.
    outside = sum(crossing[u]==0 and n-size[u]<=64 for u in vertices)
    hit = [outside]*n
    for u in vertices:
        hit[u] = hit[par[u]] + ((size[u]<=64)-(n-size[u]<=64))*(crossing[u]==0)
    return sum(v>0 for v in hit)/n


def recheck():
    data = json.loads((BASE/'observations.json').read_text())
    rows = {(x['history'],x['root'],x['g'],x['arm']):x for x in data}
    assert len(data)==len(rows)==240
    errors, info, raw = [],{},[]
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        for h,root,g in itertools.product(range(1,9),(0,1),(3,4,5)):
            for arm in ARMS:
                key = h,root,g,arm
                r = rows[key]
                n,m = r['n'],r['m']
                assert m==6**g and n==2+4*((m-1)//5)
                edges,tags,births,slots,sources = [archive[f'h{h}_r{root}_g{g}_{arm}_{field}']
                    for field in ('edges','tags','births','slots','sources')]
                assert len(tags)==len(edges)==m
                assert len(sources)==len(set(sources))==64
                if arm=='control':
                    ref, refslots, refbirths, refsrc = tags,slots,births,sources
                assert np.array_equal(refslots,slots) and np.array_equal(refsrc,sources)
                if arm.endswith('_passive'):
                    assert np.array_equal(refbirths,births)
                if arm=='memory_passive':
                    if g==3:
                        mismatch = list(tags!=ref)
                    else:
                        for s in slots[43:]:
                            mismatch[s] = mismatch[-1]
                            mismatch.pop()
                            mismatch.extend([False]*6)
                        assert np.array_equal(mismatch,tags!=ref)
                        mismatch = old
                    old = mismatch.copy()
                a = adj(edges,n)
                deg = a.getnnz(axis=0)
                unlike = np.bincount(edges[tags==1].ravel(),minlength=n) @ np.bincount(edges[tags==0].ravel(),minlength=n)
                assert unlike == r['unlike'] and sum(deg*(deg-1)//2)==r['adjacent']
                assert traps(a)==r['f64'],key
                x = balls(a,np.r_[np.arange(174),sources])
                assert np.array_equal(x[:174],r['anchor_volume']) and np.array_equal(x[174:].mean(0),r['volume'])
                errors.append(abs(gap(a)/r['gap']-1))
                if arm=='control':
                    reference = x[:174]
                if arm.startswith('memory') and (g==3 or arm.endswith('passive')):
                    assert np.array_equal(reference,x[:174])
                tag = np.count_nonzero(tags!=ref)/m
                assert tag==r['tag_mismatch']
                num = np.sqrt(np.square(reference-x[:174]).sum())
                info[key] = (num/np.sqrt(np.square(reference).sum()), tag)
                if arm=='topology':
                    raw.append((g,float(num)))
    result = dict(max_relative_gap_error=float(max(errors)),snapshots=len(errors),
                  raw_norm={g:mean(v for k,v in raw if k==g) for g in (3,4,5)})
    return result, info


def infer(x):
    means = x.mean(axis=0)
    # Draw multiplicity matrix as whole-history weights.
    sample = np.random.default_rng(202612201).choice(8,size=(20000,8),replace=True)
    wt = np.column_stack([(sample==i).sum(axis=1) for i in range(8)])
    dist = np.sort((wt @ x)/8,axis=0)
    def quant(p):
        loc = p*(len(dist)-1)
        j = int(loc)
        return dist[j]+(loc-j)*(dist[j+1]-dist[j])
    p=[]
    for col in x.T:
        threshold = abs(mean(col))
        values = [abs(mean(a*b for a,b in zip(col,s))) for s in itertools.product((1,-1),repeat=8)]
        p.append(sum(v>=threshold for v in values)/256)
    holm = [max(min(1,v*(4-j)) for j,v in enumerate(sorted(p)) if v<=u) for u in p]
    return np.stack((means,quant(.00625),quant(.99375),p,holm),axis=1)


def verify():
    result, info = recheck()
    ref = json.loads((BASE/'analysis.json').read_text())
    assert ref['input_sha256']==hashlib.sha256((BASE/'observations.json').read_bytes()).hexdigest()
    keys = ['topology_feedback','memory_feedback','topology_change','memory_change']
    rows = []
    for h in range(1,9):
        pair=[]
        for root in (0,1):
            t3,m3 = info[h,root,3,'topology'][0], info[h,root,3,'memory'][1]
            t5,m5 = info[h,root,5,'topology'][0], info[h,root,5,'memory'][1]
            tp,mp = info[h,root,5,'topology_passive'][0], info[h,root,5,'memory_passive'][1]
            pair.append([t5-tp,m5-mp,t5-t3,m5-m3])
        rows.append(np.mean(pair,axis=0))
    stats = infer(np.array(rows))
    for k,line in zip(keys,stats):
        r=ref['primary'][k]
        np.testing.assert_allclose(line,[r['mean'],*r['interval'],r['p'],r['holm']],rtol=0,atol=1e-13)
    result['order'] = ['estimate','lower','upper','p','holm']
    result['contrasts'] = dict(zip(keys,stats.tolist()))
    return result


if __name__=='__main__':
    print(json.dumps(verify(),indent=2))

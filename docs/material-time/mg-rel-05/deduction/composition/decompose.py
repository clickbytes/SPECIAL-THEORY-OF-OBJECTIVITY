"""Pathwise composition decomposition. Only frozen 656 bundle and hashed g7 sidecars."""
import hashlib
from pathlib import Path
import json
from statistics import mean
import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE.parents[1]
SHA = 'a34b2c253748394b04641b153a42d93e9d27dc0fa68e7e59d15e1aa0556ad1d6'
COEFF = dict(candidate=1., balanced=0., identity=0., plus=.25, minus=-.25, zero=0.)
TARGETS = {(6**g-1)//5:g for g in range(3,8)}
PATCH = (((0,2),(2,1),(2,3),(3,4),(4,5),(5,3)),
         ((0,2),(2,3),(3,5),(2,4),(4,5),(5,1)))


def replay(payload, root, kernel, records):
    with np.load(payload) as data:
        events, slots = data['events'].tolist(), data['event_edges'].tolist()
        parents = data['event_parent_tags'].tolist()
    assert len(events) == len(slots) == len(parents) == max(TARGETS)
    factor = .375*COEFF[kernel]
    edges = [(0,1,root)]
    stars = [[],[]]
    degrees = [1,1]
    d = root
    flux = 0
    product, forcing, absolute, noise, raw = 1., 0., 0., 0., 0.
    result = {}
    for step,(y,i) in enumerate(zip(events,slots),1):
        m = len(edges)
        x = d/m
        a,b,old = edges[i]
        assert old == parents[step-1]
        alpha = 1.5/(m+5)
        copy = 6*factor/(m+5)*flux/(12*m)
        product *= 1-alpha
        forcing = (1-alpha)*forcing + copy
        absolute = (1-alpha)*absolute + abs(copy)
        raw += copy
        d += 6*y-old
        noise = (1-alpha)*noise + (d/(m+5)-x-alpha*(.5-x)-copy)
        # Only the two old endpoint stars change. At new vertices all tags agree.
        verts = (a,b,4*step-2,4*step-1,4*step,4*step+1)
        if factor:
            degrees.extend((3,3,2,2) if y==0 else (3,2,2,3))
            stars.extend([[],[],[],[]])
            if step > 1:
                k = degrees[a]+degrees[b]-2
                for u,v in ((a,b),(b,a)):
                    stars[u].remove((v,old))
                    new_k = degrees[u]+1
                    for other,z in stars[u]:
                        j = degrees[u]+degrees[other]-2
                        flux += (z-y)*(12//new_k-12//j) - (z-old)*(12//k-12//j)
        edges[i] = edges[-1]
        edges.pop()
        for u,v in PATCH[y]:
            p,q = verts[u],verts[v]
            edges.append((p,q,y))
            if factor:
                stars[p].append((q,y))
                stars[q].append((p,y))
        if step in TARGETS:
            g = TARGETS[step]
            rec = records[g]
            observed = d/(m+5)
            mu = .5+(root-.5)*product
            assert observed == rec['active_D_share']
            assert abs(observed-mu-forcing-noise) < 1e-12
            assert abs(raw-rec['cumulative_drift']['copy']) < 1e-12
            if factor:
                assert abs(flux/(12*(m+5))-rec['interface']['delta']) < 1e-12
            result[g] = dict(share=observed, baseline=mu, topology=forcing,
                             absolute_bound=absolute, residual=noise, undiscounted=raw)
    return result


def main():
    source = (BASE/'e2-e3-readout/complete-pilot-656.json').read_bytes()
    assert hashlib.sha256(source).hexdigest()==SHA
    rows = {(r['task_id'],r['generation']):r for r in json.loads(source)['rows']}
    blocks = {}
    for kernel in COEFF:
        paired = []
        for h in range(201,209):
            roots = []
            for root in (0,1):
                key = f'f50-h{h}-r{root}-q05000-a02500-b02500-TD-{kernel}'
                rec = {g:rows['grow:'+key,g] for g in range(3,8)}
                path = BASE/'data'/key/'g7-base.meta-v1.npz'
                assert hashlib.sha256(path.read_bytes()).hexdigest()==rec[7]['metadata_payload_sha256']
                roots.append(replay(path,root,kernel,rec))
            paired.append(roots)
        blocks[kernel] = paired
        print(kernel,flush=True)
    stats = {}
    for k,paired in blocks.items():
        stats[k] = {}
        for g in range(3,8):
            stat = {}
            for field in paired[0][0][g]:
                x = [r[1][g][field]-r[0][g][field] for r in paired]
                stat[field] = dict(root_mean=[mean(r[j][g][field] for r in paired) for j in (0,1)],
                                   gap_mean=mean(x),gap_range=[min(x),max(x)])
            stat['largest_path_bound']=max(r[j][g]['absolute_bound'] for r in paired for j in (0,1))
            stats[k][g] = stat
    (HERE/'result.json').write_text(json.dumps(dict(bundle=SHA,summary=stats,blocks=blocks),indent=2,allow_nan=False)+'\n')


if __name__=='__main__':
    main()

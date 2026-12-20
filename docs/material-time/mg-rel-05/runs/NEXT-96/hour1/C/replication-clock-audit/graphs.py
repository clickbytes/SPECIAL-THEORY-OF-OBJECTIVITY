"""After Q seal only. Reconstruct the four split boundaries by literal passive replay."""
import json
import os
import resource
import sys
import numpy as np
from stats import HERE,Q,load_history,digest,sha,save

sys.path.insert(0,str(HERE.parent/'continuation'))
from kernel import expand
from returns import evaluate,matrix


def start(root,slots,noise):
    # For 43 events, scan all edges to reconstruct the untreated neighborhood.
    edges = [(0,1)]
    tags = [root]
    births = []
    for t,slot in enumerate(slots[:43]):
        a,b = edges[slot]
        y = tags[slot]
        if noise[0,t]>=.5:
            if noise[1,t]<.25:
                y = 1-y
            else:
                adjacent = sorted((edge,tags[i]) for i,edge in enumerate(edges)
                                  if i!=slot and (a in edge or b in edge))
                if adjacent:
                    y = adjacent[int(noise[2,t]*len(adjacent))][1]
        births.append(y)
        edges[slot],tags[slot] = edges[-1],tags[-1]
        edges.pop()
        tags.pop()
        i,j,k,m = range(2+4*t,6+4*t)
        edges.extend([(a,i),(i,j),(j,m),(i,k),(k,m),(m,b)] if y
                     else [(a,i),(i,b),(i,j),(j,k),(k,m),(m,j)])
        tags.extend([y]*6)
    return edges,tags,births


def replay(h,r,history):
    draws = [np.random.Generator(np.random.PCG64([0x4e394135,h,s])) for s in range(4)]
    slots = [int(draws[0].integers(n)) for n in range(1,46656,5)]
    noise = np.stack([g.random(len(slots)) for g in draws[1:]])
    edges,tags,bits = start(r,slots,noise)
    info = next(d for d in history['selection'] if d['root']==r)
    assert digest(np.asarray(edges,dtype='<i4').tobytes())==info['edges_sha256']
    arms = [edges]
    for name in ('short','far'):
        graph = edges.copy()
        for token in info[name+'_switches'].split():
            i,j = map(int,token.split('-'))
            (a,b),(c,d) = graph[i],graph[j]
            graph[i],graph[j] = (a,d),(c,b)
        assert sum(x!=y for x,y in zip(graph,edges))==20
        arms.append(graph)
    graphs,labels,births = expand(arms,tags,slots[43:],*noise[:,43:])
    for name,graph in zip(('control','short','far'),graphs):
        ref = next(x for x in history['measurements'] if x['g']==6 and x['root']==r and x['band']==name)
        assert digest(graph.tobytes())==ref['edges_sha256']
        assert digest(labels.tobytes())==ref['tags_sha256']
        assert digest(bytes(bits)+births.tobytes())==ref['births_sha256']
    return graphs[1:]


def main():
    if not __debug__ or resource.getrlimit(resource.RLIMIT_AS)[0]!=3145728*1024:
        raise RuntimeError('Assertions and ulimit -v 3145728 required')
    assert all(os.environ[k]=='1' for k in ('OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS'))
    if sys.argv[1:]!=['sealed-score']:
        raise ValueError('Run sealed-score after Q notification only')
    train = json.loads((Q/'training.json').read_bytes())
    score = json.loads((Q/'scores.json').read_bytes())
    assert score['training_sha256']==sha(Q/'training.json')
    rows = []
    for h in (1,32,33,128):
        record = train if h<=32 else score
        source,history = load_history(h)
        path = Q/f'records/h{h:03d}.npz'
        assert sha(path)==record['record_sha256'][path.name]
        with np.load(path,allow_pickle=False) as rec:
            assert str(rec['source_digest'])==source
            values = rec['values']
            for r in (0,1):
                for i,graph in enumerate(replay(h,r,history)):
                    s = matrix(37326,graph)
                    curves = np.stack([evaluate(s,ids)[0] for ids in rec['sources']])
                    error = float(abs(curves-values[r,i]).max())
                    assert error<1e-12
                    rows.append(dict(h=h,r=r,arm=('short','far')[i],max_curve_error=error))
    save(HERE/'boundary-check.json',(json.dumps(dict(graphs=24,probed=16,checks=rows),indent=2)+'\n').encode())
    print(max(d['max_curve_error'] for d in rows))


if __name__=='__main__':
    main()

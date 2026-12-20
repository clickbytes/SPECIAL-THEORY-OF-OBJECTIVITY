"""Constrained chain development on already known pilot source sequences."""
import itertools
import json
from pathlib import Path
import numpy as np
from sampler import design,chain,constraint,expected_hamming
HERE=Path(__file__).resolve().parent
KERNELS=('candidate','balanced','identity')

def genealogy_metrics(labels,d):
    parent=d[0]
    grand=parent[parent]
    use=np.arange(len(labels))>0
    use[1:]=parent[1:]!=0
    depth2=float(np.mean(labels[use]==labels[grand[use]])) if use.any() else None
    run=np.ones(len(labels),dtype=int)
    for i,p in enumerate(parent[1:],1):
        run[i]=run[p]+1 if labels[i]==labels[p] else 1
    return dict(second_ancestor=depth2,mean_run=float(run[1:].mean()),long_run=float(np.mean(run[1:]>=4)))

def main():
    out=[]
    n=(7776-1)//5
    targets=tuple((6**g-1)//5 for g in (3,4,5))
    for h in (1,2):
        with np.load(HERE.parent/'next-decision-M-shuffle'/'pilot'/f'h{h:03d}.npz',allow_pickle=False) as data:
            for r in (0,1):
                d=design(data[f'r{r}_ages'][:n],targets)
                for k,rule in enumerate(KERNELS):
                    source=np.r_[r,data[f'r{r}_{rule}_{rule}_events'][:n]]
                    chains=[chain(source,d,[0x4d3341a1,h,r,k,c],(5*n,20*n,50*n)) for c in range(3)]
                    rows=[]
                    for stage in range(3):
                        states=[c[stage]['labels'] for c in chains]
                        rows.append(dict(proposals=chains[0][stage]['proposals'],accepted=[c[stage]['accepted'] for c in chains],
                            source_hamming=[float(np.mean(x[1:]!=source[1:])) for x in states],
                            pair_hamming=[float(np.mean(a[1:]!=b[1:])) for a,b in itertools.combinations(states,2)],
                            genealogy=[genealogy_metrics(x,d) for x in states]))
                    out.append(dict(history=h,root=r,rule=rule,count_only_expected_hamming=expected_hamming(source,d),
                                    source_genealogy=genealogy_metrics(source,d),checkpoints=rows))
    print(json.dumps(out,indent=2,allow_nan=False))
if __name__=='__main__':main()

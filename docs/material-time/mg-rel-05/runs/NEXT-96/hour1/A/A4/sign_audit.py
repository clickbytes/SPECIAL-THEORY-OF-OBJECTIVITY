"""Post hoc strict order certificates, using only existing passive g5 graphs."""
from pathlib import Path
import numpy as np
import sys
import json

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'A1'))
from evidence import LAB, dump, sha
sys.path.insert(0,str(LAB/'deduction/transport'))
from certificate import inertia


def main():
    rows={row['key']:row for row in map(json.loads,(HERE/'training.jsonl').read_text().splitlines())}
    evidence=[]
    with np.load(HERE/'snapshots.npz',allow_pickle=False) as archive:
        for h,r,order,thresholds in ((2,1,['short','middle','far'],[12,20]),
                                    (6,0,['far','middle','short'],[24,25])):
            for i,t in enumerate(thresholds):
                for band,expected in zip(order[i:i+2],(2,1)):
                    key=f'h{h}_r{r}_g5_{band}_passive'
                    edges=archive[key+'_edges']
                    digest=sha(edges.tobytes())
                    assert digest==rows[key]['edges_sha256']
                    proof=inertia(edges,t,1000000)
                    assert proof['below']==expected
                    evidence.append(dict(graph=key,edges_sha256=digest,threshold=[t,1000000],**proof))
                    print(key,t,proof['below'],flush=True)
    dump(HERE/'signs.json',evidence)


if __name__=='__main__':
    main()

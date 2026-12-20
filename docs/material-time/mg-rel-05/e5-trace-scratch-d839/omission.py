"""Rebuild B0 scratch graphs. Check E6 via a generalized Laplacian pencil."""
from pathlib import Path
import tempfile
import sys
import json
import numpy as np
from scipy.linalg import eigh
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import b0_transfer
from probe_acceleration import shifted_gap


with tempfile.TemporaryDirectory() as tmp:
    data = b0_transfer.trial(Path(tmp),'TD',0,'reference',0,3)
    records = []
    for row in data['rows']:
        path, = Path(tmp).rglob('g3-'+row['tag']+'.npz')
        with np.load(path) as f:
            n,edges = int(f['n']),f['edges']
        if n>256:
            raise ValueError('only g3 controls')
        incidence = np.zeros((n,len(edges)))
        incidence[edges[:,0],np.arange(len(edges))] = 1
        incidence[edges[:,1],np.arange(len(edges))] = -1
        lap = incidence@incidence.T
        vals = eigh(lap,np.diag(np.diag(lap)),eigvals_only=True,subset_by_index=[0,2])
        fast = shifted_gap(n,edges)
        records.append(dict(tag=row['tag'],graph=row['graph'],n=n,
                            baseline=row['gap'],independent=vals.tolist(),fast=fast))
    print(json.dumps(records,indent=2,allow_nan=False))

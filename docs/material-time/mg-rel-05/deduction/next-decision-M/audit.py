"""Reproduce the study off-ledger and audit integer records."""
import csv
import tempfile
from pathlib import Path
import numpy as np
import importlib.util
spec = importlib.util.spec_from_file_location("memory_transfer", Path(__file__).with_name("run.py"))
run = importlib.util.module_from_spec(spec)
spec.loader.exec_module(run)


def main():
    source = run.HERE
    with tempfile.TemporaryDirectory() as work:
        run.HERE = Path(work)
        run.main()
        for name in ('starts.json','raw.csv','moments.json'):
            assert (run.HERE/name).read_bytes() == (source/name).read_bytes(), name
    # Rectangular independent observations, exact integer contrasts.
    with (source/'raw.csv').open() as stream:
        rows = list(csv.DictReader(stream))
    identities = {(int(r['g']),int(r['history']),int(r['root']),int(r['repeat'])) for r in rows}
    expected = {(g,h,r,k) for g in (9,10,11,12) for h in range(1,33) for r in (0,1) for k in range(32)}
    assert len(rows)==len(identities)==len(expected) and identities==expected
    for row in rows:
        m=6**int(row['g'])
        assert abs(int(row['delta_B']))<=m and abs(int(row['delta_S']))<=m**3
    print('Reproduced three artifacts and audited',len(rows),'unique integer rows.')

if __name__=='__main__':
    main()

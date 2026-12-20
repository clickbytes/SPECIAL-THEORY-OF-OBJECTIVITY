"""Independent audit of stored, completed E1 native depth diagnostics."""
from collections import Counter
from pathlib import Path
import hashlib
import json
import numpy as np
import campaign
import diagnostics
import mechanisms as m
import runner
from a4_review import check_modes, check_spectrum, raw_hash

HERE=Path(__file__).resolve().parent


def main():
    release=HERE/'PILOT-RELEASE.json'
    rows,manifest=campaign.validate_release(release,campaign.load_plan())
    depth=[r for r in rows if r['kind']=='depth' and 'E1' in r['experiments']]
    assert len(depth)==752
    counts=Counter(); records=[]; sources={}
    for row in depth:
        state=campaign.state(row,manifest['code_sha256']); status=state['status']
        if status!='COMPUTED':
            counts[status]+=1; records.append(dict(id=row['id'],status=status));continue
        task=m.Task(**row['task']);g=row['generation'];tag=row['tag'];kind=row['diagnostic']
        path=diagnostics.depth_path(task,g,tag,kind);result=json.loads(path.read_text())
        src=runner.cheap_path(task,g,'base' if tag=='random' else tag)
        assert campaign.sha(src)==result['source_row_sha256']
        snap=src.with_suffix('.npz')
        if snap not in sources:sources[snap]=raw_hash(snap)
        digest,n,degrees=sources[snap]
        assert digest==result['source_graph_sha256'] and campaign.sha(snap)==result['source_snapshot_sha256']
        actual=digest
        if tag=='random':
            random=snap.parent/path.with_suffix('.npz').name
            assert campaign.sha(random)==result['snapshot_sha256']
            actual,n2,d2=raw_hash(random);assert n==n2 and np.array_equal(degrees,d2)
            assert result['control']['trials']<=256
        assert actual==result['graph_sha256']
        counts['CHECKED']+=1
        if kind=='spectrum':
            counts['spectra']+=1; counts['nested_stages']+=check_spectrum(result,n)
        else:
            counts['mode_records']+=1; verified=check_modes(result);counts['verified_projector_ranks']+=verified
            if verified!=2:counts['unverified_mode_records']+=1
        records.append(dict(id=row['id'],status='CHECKED',source_sha256=campaign.sha(snap),result_sha256=campaign.sha(path)))
    result=dict(expected=len(depth),counts=dict(counts),records=records,runtime_sha256=manifest['code_sha256'],audit_source_sha256=campaign.sha(Path(__file__)))
    campaign.atomic(HERE/'e1-depth-audit.json',result)
    print(json.dumps(result['counts']))

if __name__=='__main__':main()

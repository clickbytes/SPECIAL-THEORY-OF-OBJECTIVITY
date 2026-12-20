"""Verify the locked chronological g7 nested extension against g6 primary prefixes."""
from pathlib import Path
import json
import numpy as np
from experiment import HERE,digest
def main():
    count=0
    fields=0
    for h in range(1,9):
        early=HERE/'validation'/f'h{h:03d}.json'
        late=HERE/'validation-g7'/f'h{h:03d}.json'
        a,b=(json.loads(p.read_text()) for p in (early,late))
        assert a['family']==b['family'] and a['history']==b['history']==h and a['freeze']==b['freeze']
        assert a['data_sha256']==digest(early.with_suffix('.npz').read_bytes())
        assert b['data_sha256']==digest(late.with_suffix('.npz').read_bytes())
        with np.load(early.with_suffix('.npz'),allow_pickle=False) as x,np.load(late.with_suffix('.npz'),allow_pickle=False) as y:
            assert set(x.files)==set(y.files)
            for k in x.files:
                assert np.array_equal(x[k],y[k][:len(x[k])]),(h,k)
                count+=1
        e={(r['root'],r['rule'],r['arm']):r for r in a['rows']}
        l={(r['root'],r['rule'],r['arm']):r for r in b['rows']}
        assert set(e)==set(l)
        for k,r in e.items():
            q=l[k]
            assert 'error' not in r and 'error' not in q
            if r['strata'] is not None:
                assert r['strata']==[row for row in q['strata'] if row['stop']<=(46656-1)//5]
            for g,level in r['levels'].items():
                later=q['levels'][g]
                for key in ('active_D','birth_D','ordered_edges_sha256','tags_sha256'):
                    assert level[key]==later[key]
                    fields+=1
                if 'diagnostics' in level:
                    for tag,d in level['diagnostics'].items():
                        e2=later['diagnostics'][tag]
                        for item,value in d.items():
                            if item in ('rank16','mode_solver','starts'):
                                continue
                            assert value==e2[item],(h,k,g,tag,item)
                            fields+=1
    print(json.dumps(dict(histories=8,array_prefixes=count,matching_fields=fields),indent=2))
if __name__=='__main__':main()

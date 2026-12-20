import sys
from itertools import product
from pathlib import Path

import pytest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import e4_paired_edges as paired


def matrix():
    for q,e,h,r,k in product(paired.GRID,paired.GRID,paired.HISTORIES,(0,1),paired.ARMS):
        c = dict(q=q,epsilon=e,a=e,b=e,kernel=k,grammar='A',schedule='uniform_edge',
                 initial_graph='single_edge')
        yield dict(condition=c, generation=6, history=h, root=r, experiment='E4',
                   status='COMPUTED', f64_status='COMPUTED_RAW_BASE_AND_10',
                   active_D_share=.5, f64_10=.25)


def test_flat_full_grid_and_ties():
    result = paired.rank_edges(reversed(list(matrix())))
    assert len(result['candidates'])==220
    assert sum(a['edge_pct'][0][1] != a['edge_pct'][1][1] for a in result['candidates'])==110
    assert [r['edge_pct'] for r in result['selected']]==[[[0,0],[0,10]], [[0,0],[10,0]]]
    assert all(r['score']==0 for r in result['candidates'])


def test_paired_contrast_beats_marginal_medians():
    rows = list(matrix())
    for r in rows:
        c = r['condition']
        if c['q']==0 and c['epsilon']==0:
            if c['kernel']=='candidate' and r['root']==0:
                r['active_D_share'] = .54 if r['history']<=204 else .46
            if c['kernel']=='shuffle' and r['root']==1:
                r['f64_10'] = .29 if r['history']<=204 else .21
    ranked = paired.rank_edges(rows)
    assert [r['score'] for r in ranked['selected']]==[.5,.5]
    assert ranked['selected'][0]['by_history']==[.5]*8
    assert ranked['candidates'][2]['score']==0


@pytest.mark.parametrize('bad',[dict(generation=7),dict(status='PENDING'),dict(f64_10=None),
                               dict(active_D_share=float('nan')),dict(f64_status='MISSING_F64')])
def test_bad_row(bad):
    with pytest.raises(ValueError):
        paired.rank_edges([dict(next(matrix()),**bad)])


def test_duplicate_and_missing():
    first = next(matrix())
    with pytest.raises(ValueError,match='duplicate'):
        paired.rank_edges([first,first])
    with pytest.raises(ValueError,match='incomplete'):
        paired.rank_edges([first])

import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import e4_preflight_839 as preflight


def test_synthetic_rank_reversal():
    result = preflight.synthetic()
    assert result['legacy_order'][0]['edge']==[[1,0],[2,0]]
    assert result['both_scaled_order'][0]['edge']==[[0,0],[1,0]]


def test_opposite_pure_zero_variance():
    result = preflight.summarize_cell([[0,1]]*8)
    assert result['mean']['binder']['status']=='UNRESOLVED'
    assert result['gap']['mean']==-2
    for root in ('root0','root1'):
        assert result[root]['binder']['value']==pytest.approx(2/3)
        assert result[root]['variation']=='NO_VARIATION'


@pytest.mark.parametrize('bad', [[[0,1]]*7, [[0,float('nan')]]*8, [[-1,1]]*8])
def test_bad_root_pair(bad):
    with pytest.raises(ValueError):
        preflight.summarize_cell(bad)

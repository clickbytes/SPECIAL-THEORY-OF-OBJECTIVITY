from fractions import Fraction as F
import math
import pytest
from calculate import analytic, product_gamma, direct_count


@pytest.mark.parametrize("f",[F(11,12),F(2,3),F(7,8),F(1,2),F(11,24)])
def test_early_zero_gamma_poles(f):
    for t in range(1,8):
        expectation=direct_count(f,t)
        mean,second=analytic(f,1+5*t)
        assert mean==pytest.approx(float(expectation[0]),abs=1e-12)
        assert second==pytest.approx(float(expectation[1]),abs=1e-12)


def test_pole_product_before_and_after_zero():
    a=F(6,5);shift=-F(11,5)
    assert product_gamma(a,shift,0)==1.
    assert product_gamma(a,shift,1)==float(F(-5,6))
    assert product_gamma(a,shift,2)==0.

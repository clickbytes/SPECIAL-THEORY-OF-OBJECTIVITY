"""Finite conditional upper envelopes for symmetric TD candidate at the focus."""
from math import isclose


def bounds():
    stale = unlike = forcing = 0.
    product = 1.
    for t in range((6**7-1)//5):
        m = 1+5*t
        alpha = 1.5/(m+5)
        product *= 1-alpha
        forcing = (1-alpha)*forcing + 2.25/(m+5)*unlike/m
        # The first graph has no pairs. At each subsequent step the slot
        # adjacent to a stale edge can refresh while that edge survives.
        unlike = (1-13/(8*m))*unlike + (13/32)*stale/m
        stale = (1-1/m)*stale + 1 + 2/(3*m)
        assert isclose(stale,(m+5)/6+2/3,rel_tol=1e-10)
        assert unlike <= 13*(m+5)/1272+1/6+1e-9
        if m+5 in (216,1296,7776,46656,279936):
            yield m+5,product,forcing,product-2*forcing,product+2*forcing


if __name__ == '__main__':
    print("M,identity_gap,max_expected_absolute_forcing,gap_min,gap_max")
    for row in bounds():
        print('%d,%.10f,%.10f,%.10f,%.10f'%row)

"""Directed integer enclosures for population D-root minus T-root contrasts."""
from pathlib import Path
import csv


def ceildiv(n,d):
    return -(-n//d)


def rows():
    unit = 10**22
    # Active contrast one at the seed, 3/4 at the first event.
    lo = hi = 3*unit//4
    z = b = 0
    sum_lo = sum_hi = unit
    for m in range(6,6**7+1,5):
        t = (m-1)//5
        a,c = lo-2*b, hi+2*b
        if m in (6**g for g in range(1,8)):
            numer = (a, c, m*a-unit+sum_lo, m*c-unit+sum_hi)
            den = (unit,unit,6*t*unit,6*t*unit)
            # Round outwards to eight decimal places, formatting exact integers.
            values = [op(n*10**8,d) for op,n,d in zip((int.__floordiv__,ceildiv)*2,numer,den)]
            assert min(values)>=0
            yield [m]+[f'{v//10**8}.{v%10**8:08d}' for v in values]
        sum_lo += a
        sum_hi += c
        lo = lo*(2*m+7)//(2*m+10)
        hi = ceildiv(hi*(2*m+7),2*m+10)
        b = ceildiv(2*m*(2*m+7)*b+9*z,4*m*(m+5))
        z = ceildiv(24*(8*m-13)*z+13*(m+4)*unit,192*m)


if __name__ == '__main__':
    with Path(__file__).with_suffix('.csv').open('w',newline='') as out:
        writer = csv.writer(out,lineterminator='\n')
        writer.writerow(['M','active_min','active_max','cumulative_min','cumulative_max'])
        writer.writerows(rows())

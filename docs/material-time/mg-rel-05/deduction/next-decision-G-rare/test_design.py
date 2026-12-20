"""Finite population interval and Horvitz-Thompson design checks."""
from itertools import combinations
import numpy as np
from scipy.stats import hypergeom
from rare import finite_count_interval


def test_hypergeom_coverage():
    alpha=.05/3
    cache={}
    worst=1.
    for N in (8,16,32):
        for n in (1,4,8,N):
            if n>N:continue
            intervals=[finite_count_interval(N,n,k,alpha) for k in range(n+1)]
            for K in range(N+1):
                coverage=sum(hypergeom.pmf(k,N,K,n) for k,(lo,hi) in enumerate(intervals) if lo<=K<=hi)
                assert coverage>=1-alpha-1e-12
                worst=min(worst,float(coverage))
    return worst


def test_ht():
    population=np.array([0,1,1,0,1,0,0,1])
    N=len(population);n=3
    estimates=[population[list(sample)].sum()*N/n for sample in combinations(range(N),n)]
    assert abs(np.mean(estimates)-population.sum())<1e-12
    return float(np.mean(estimates))


if __name__=="__main__":
    print("minimum finite hypergeometric coverage",test_hypergeom_coverage())
    print("HT population count",test_ht())

"""Normal-model marginal feasibility for the full, registered E1 gate."""
from itertools import product
import csv
import json
from pathlib import Path
import numpy as np
from scipy.special import roots_legendre
from scipy.stats import beta, binom, chi2, norm, t

ALPHA = .05 / 12
FLOOR = .10
TARGET = 2/3
EFFECTS = (.10, .12, .15, .20)
SDS = (.05, .10, .20)
PROBABILITIES = (.75, .80, .85, .90, .95, .99)
DISPLAY_N = (32, 64, 99, 128, 256, 512, 1024)


def variance_quadrature(n, order=256):
    n = np.asarray(n, dtype=int)
    nodes, weights = roots_legendre(order)
    probabilities = (nodes + 1)/2
    df = n[:, None] - 1
    # Mean and unbiased variance independent under a normal population.
    scale = np.sqrt(chi2.ppf(probabilities, df) / df)
    return scale, weights / 2


def continuous_powers(n, effects=EFFECTS, sds=SDS, order=256):
    n = np.asarray(n, dtype=int)
    scale, weights = variance_quadrature(n, order)
    h2 = {}
    h1 = {}
    for sd in sds:
        se = sd / np.sqrt(n[:, None])
        threshold = np.maximum(FLOOR, t.isf(ALPHA, n[:, None]-1)*scale*se)
        for effect in effects:
            h2[effect, sd] = norm.sf((threshold-effect)/se) @ weights
        margin = FLOOR - t.isf(ALPHA/2, n[:, None]-1)*scale*se
        h1[sd] = np.maximum(0, 2*norm.cdf(margin/se)-1) @ weights
    return h2, h1


def binomial_threshold(n):
    n = np.asarray(n, dtype=int)
    k = binom.isf(ALPHA, n, TARGET).astype(int) + 1
    while np.any((k <= n) & (binom.sf(k-1, n, TARGET) >= ALPHA)):
        k += ((k <= n) & (binom.sf(k-1,n,TARGET) >= ALPHA))
    assert np.all(binom.sf(k-1, n, TARGET) < ALPHA)
    assert np.all(binom.sf(k-2, n, TARGET) >= ALPHA)
    return k


def joint_bounds(h2, h1, g1):
    return np.maximum(0, 1-2*(1-h2)-2*(1-h1)-8*(1-g1)), np.minimum(np.minimum(h2,h1),g1)


def independent_checks():
    from scipy.integrate import quad
    rng = np.random.default_rng(2026122059)
    records = []
    for n,effect,sd in ((32,.10,.10),(32,.15,.20),(99,.12,.10),(128,.20,.20)):
        h2,h1 = continuous_powers([n], [effect], [sd], order=512)
        val2, val1 = float(h2[effect,sd][0]),float(h1[sd][0])
        se = sd / np.sqrt(n)
        q1,q2=t.isf(ALPHA/2,n-1),t.isf(ALPHA,n-1)
        def pair(u):
            scale = np.sqrt(chi2.ppf(u,n-1)/(n-1))
            p2 = norm.sf((max(FLOOR,q2*scale*se)-effect)/se)
            p1 = max(0,2*norm.cdf((FLOOR-q1*scale*se)/se)-1)
            return p2,p1
        exact2 = quad(lambda u:pair(u)[0],0,1,epsabs=1e-10,limit=250)[0]
        exact1 = quad(lambda u:pair(u)[1],0,1,epsabs=1e-10,limit=250)[0]
        assert max(abs(val2-exact2),abs(val1-exact1))<2e-5
        samples = 250_000
        scale = np.sqrt(rng.chisquare(n-1,samples)/(n-1))
        z = rng.normal(size=samples)
        means = effect + se*z
        sim2 = np.mean((means>=FLOOR)&(means>q2*scale*se))
        sim1 = np.mean(np.abs(z*se)+q1*scale*se<FLOOR)
        assert abs(sim2-val2)<.005 and abs(sim1-val1)<.005
        records.append(dict(n=n,effect=effect,sd=sd,h2=val2,h1=val1,
                            quadrature=[exact2,exact1],
                            monte_carlo=[float(sim2),float(sim1)],simulations=samples))
    for n in DISPLAY_N:
        k=int(binomial_threshold([n])[0])
        brute=next((x for x in range(1,n+1) if beta.ppf(ALPHA,x,n-x+1)>TARGET),n+1)
        assert brute==k
        for p in PROBABILITIES:
            expectation=sum(binom.pmf(i,n,p) for i in range(k,n+1))
            assert abs(expectation-binom.sf(k-1,n,p))<1e-12
    # Boundary effect cannot yield more than 50% marginal gate power.
    h2,_=continuous_powers([32,99,4096],[FLOOR],SDS)
    assert all(np.max(v)<=.50000000000001 for v in h2.values())
    assert joint_bounds(np.array([1.]),np.array([1.]),np.array([1.]))==(1.,1.)
    return records


def main():
    directory = Path(__file__).resolve().parent
    n = np.arange(32,4097,dtype=int)
    h2,h1=continuous_powers(n)
    k=binomial_threshold(n)
    g1={p:binom.sf(k-1,n,p) for p in PROBABILITIES}
    selected=[]
    fields=["n","true_h2","sd_h2","sd_h1","g1_probability","required_g1_successes",
            "h2_marginal","h1_marginal","g1_marginal","joint_lower","joint_upper","decision"]
    with (directory/"surface.csv").open("w",newline="") as stream:
        writer=csv.DictWriter(stream,fieldnames=fields,lineterminator="\n")
        writer.writeheader()
        for effect,sd2,sd1,p in product(EFFECTS,SDS,SDS,PROBABILITIES):
            lower,upper=joint_bounds(h2[effect,sd2],h1[sd1],g1[p])
            for size in DISPLAY_N:
                i=size-32
                decision=("LOWER_BOUND_REACHES_TARGET" if lower[i]>=.9 else
                          "UPPER_BOUND_BELOW_TARGET" if upper[i]<.9 else "JOINT_POWER_UNRESOLVED")
                writer.writerow(dict(n=size,true_h2=effect,sd_h2=sd2,sd_h1=sd1,g1_probability=p,
                                     required_g1_successes=k[i],h2_marginal=h2[effect,sd2][i],
                                     h1_marginal=h1[sd1][i],g1_marginal=g1[p][i],
                                     joint_lower=lower[i],joint_upper=upper[i],decision=decision))
            if sd2==sd1==.10:
                eligible=np.flatnonzero(lower>=.9)
                i=99-32
                selected.append(dict(true_h2=effect,sd=.10,g1_probability=p,
                                     first_n_lower_90=int(n[eligible[0]]) if len(eligible) else None,
                                     n99_lower=float(lower[i]),n99_upper=float(upper[i]),
                                     n99_marginals=[float(h2[effect,sd2][i]),float(h1[sd1][i]),float(g1[p][i])]))
    summary=dict(alpha=ALPHA,threshold=FLOOR,g1_lower_bound=TARGET,
                 critical_successes={str(i):int(k[i-32]) for i in DISPLAY_N},
                 examples=selected,checks=independent_checks())
    (directory/"summary.json").write_text(json.dumps(summary,indent=2,allow_nan=False)+"\n")

if __name__=="__main__":
    main()

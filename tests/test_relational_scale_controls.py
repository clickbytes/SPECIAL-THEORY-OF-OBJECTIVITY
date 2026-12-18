"""Exploratory scale-control exact identities and saved artifact checks."""
import itertools
import json
import math
from pathlib import Path
import numpy as np
from scipy.special import exp1
import pytest

ROOT=Path(__file__).resolve().parents[1]/"docs"/"material-time"
def read(name):return json.loads((ROOT/name).read_text(encoding="utf-8"))

def test_expected_path_counts():
    for m in range(1,9):
        for p in (.03,.2,.7):
            expected=sum(math.comb(m-1,k)*p**(k+1) for k in range(m))
            assert expected==pytest.approx(p*(1+p)**(m-1))

def test_frozen_scale_rules_and_bounds():
    d=read("relational-scale-growth-results.json")
    assert len(d["records"])==12
    k=d["prior_p"]*d["prior_n"]/math.log(d["prior_n"])
    assert d["log_coefficient"]==pytest.approx(k)
    assert d["log_asymptotic_pair_upper"]==pytest.approx((1-1/k)**2)
    assert d["log_asymptotic_pair_upper"]<.5
    assert d["necessary_log_coefficient"]==pytest.approx(1/(1-math.sqrt(.5)))
    for row in d["records"]:
        n=row["n"]; p=row["p"]
        m=np.arange(1,n); w=2*(n-m)/(n*(n-1))
        lo=sum(w*(1-(1-p)*(1-p*p)**(m-1)))
        up=sum(w*np.minimum(1,p*(1+p)**(m-1)))
        assert row["pair_bound"]==pytest.approx([lo,up])
        r=row["candidate"]["mean"][0]
        assert lo<=r<=up
        a,b=row["candidate"],row["reference"]
        assert row["passes"]==(np.abs(np.array(a["mean"])-b["mean"])<=np.maximum([.02,.02,.1],3*np.hypot(a["se"],b["se"]))).tolist()
    assert not any(d["overall_pass"].values())

def test_valency_exact_formula_and_finite_permutations():
    d=read("relational-link-results.json")
    for x in d["conditional_exact"]:
        n=x["n"]
        vals=[]
        for p in itertools.permutations(range(n)):
            vals.append(sum(not i or p[i]<min(p[:i]) for i in range(n)))
        assert np.mean(vals)==pytest.approx(sum(1/i for i in range(1,n+1)))
        assert x["enumerated"]==pytest.approx(np.mean(vals))
    for x in d["data"]:
        l=x["lam"]
        assert x["expected"]==pytest.approx(math.log(l)+np.euler_gamma+exp1(l))
    assert d["data"][-1]["expected"]>d["data"][0]["expected"]+9

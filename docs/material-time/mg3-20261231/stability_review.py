"""Post-plan audit of STABILITY.md by direct iteration and a partial maximization."""

from decimal import Decimal as D, getcontext
from pathlib import Path
import json
import sys

getcontext().prec = 85
origin = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("stability.json")
data = json.loads(origin.read_text(encoding="utf-8"), parse_float=D)
R = m = D(3)
d = D('0.000002')


def shell(a, x):
    return (a*a+x*x).sqrt()


def minimum(amplitude, factor):
    value = amplitude
    for i in range(1, 1000000):
        amplitude *= factor
        trial = amplitude+i*d
        if trial >= value:
            return [i-1, value]
        value = trial
    raise AssertionError("decrease has not stopped")


for row in data["bounds"]:
    h = row["gap"]
    M = m+h
    for tag, coeff, ratio in [
        ("upper", R, m/M),
        ("lower", shell(m,R)-m, (shell(M,R)-M)/(shell(m,R)-m)),
        ("lower_curved", R*R/(2*m), 1/(1+h/10)**2)
    ]:
        n, v = minimum(coeff, ratio)
        assert n == row[tag][0] and float(v) == float(row[tag][1])


def excess(a,x,y,e):
    # Maximize over beta_x first. Then optimize the remaining scalar
    # sqrt(mass^2 + Px^2)*sqrt(1-beta_y^2) + Py*beta_y + e*beta_y^2.
    k = shell(a, x)
    def energy(u):
        return k*(1-u*u).sqrt()+y*u+e*u*u
    lo, hi = D(-1), D(1)
    for _ in range(225):
        u, v = (2*lo+hi)/3, (lo+2*hi)/3
        if energy(u) <= energy(v):
            lo = u
        else:
            hi = v
    return energy((lo+hi)/2)-shell(k,y)


for point in data["examples"]:
    x,y = point["P"]
    e = point["e"]
    a,b = [excess(u,x,y,e) for u in (3,4)]
    for name,value in (('light',a), ('heavy',b), ('gap_error',b-a)):
        assert abs(point[name]-value) <= D("1e-50") + D("2e-16")*abs(value)
print("PASS", 3*len(data["bounds"]), "integer minima by iteration")
print("PASS", len(data["examples"]), "anisotropic pairs by eliminating beta_x")

"""Reproduce the frozen fundamental-scale protocol; dimensionless synthetic models."""
from __future__ import annotations
import json
import math
from pathlib import Path
import numpy as np


def spatial_symbol(k, improved=False):
    k = np.asarray(k, dtype=float)
    s = np.sin(k / 2)**2
    if improved:
        return float(np.sum(4*s*(1+s/3))), 2*np.sin(k)*(1+2*s/3)
    return float(np.sum(4*s)), 2*np.sin(k)


def lattice_point(gap, k, improved=False):
    k = np.asarray(k, dtype=float)
    lam, grad = spatial_symbol(k, improved)
    omega = math.sqrt(gap**2 + lam)
    v = grad/(2*omega)
    speed = np.linalg.norm(v)
    phase = omega - float(k @ v)
    phase_sr = gap*math.sqrt(max(0, 1-speed**2)) if speed <= 1 else None
    return dict(omega=omega, invariant_residual=(lam-k@k)/gap**2,
                speed=float(speed), phase=float(phase), phase_sr=phase_sr,
                phase_relative_error=None if phase_sr is None or phase_sr == 0 else phase/phase_sr-1)


def lattice():
    directions = [np.array(x)/np.linalg.norm(x) for x in ([1,0,0],[1,1,0],[1,1,1])]
    allrows = []
    for gap in [.1,.3,.7,1.]:
        for k in [.01,.1,.25,.5,1.]:
            for imp in (False,True):
                rows = [lattice_point(gap, k*d, imp) for d in directions]
                allrows.append(dict(gap=gap,k=k,improved=imp,directions=rows,
                    max_abs_mass_residual=max(abs(r["invariant_residual"]) for r in rows),
                    directional_omega_spread=max(r["omega"] for r in rows)-min(r["omega"] for r in rows),
                    max_abs_phase_error=max(abs(r["phase_relative_error"]) for r in rows if r["phase_relative_error"] is not None)))
    return allrows


def rotate(rng):
    q, r = np.linalg.qr(rng.normal(size=(3,3)))
    return q @ np.diag(np.sign(np.diag(r)))


def coupled():
    rng = np.random.default_rng(20261218)
    k_values = [0,.01,.1,.5,1.]
    m2 = np.array([.01,.09,.49])
    common_max = np.zeros(len(k_values))
    generic_max = np.zeros(len(k_values))
    slopes = []
    generic_high = []
    noncommutator = []
    for _ in range(100):
        q, u = rotate(rng), rotate(rng)
        m = q @ np.diag(m2) @ q.T
        b = u @ np.diag([.64,1,1.44]) @ u.T
        slopes.append(np.diag(q.T@b@q))
        generic_high.append(np.linalg.eigvalsh(b))
        noncommutator.append(np.linalg.norm(m@b-b@m))
        for j,k in enumerate(k_values):
            ideal = m2+k*k
            common_max[j] = max(common_max[j], np.max(abs(np.linalg.eigvalsh(m+k*k*np.eye(3))-ideal)))
            generic_max[j] = max(generic_max[j], np.max(abs(np.linalg.eigvalsh(m+k*k*b)-ideal)))
    return dict(k=k_values, common_max_abs_residual=common_max.tolist(),generic_max_abs_residual=generic_max.tolist(),
                generic_low_k_slope_min=np.min(slopes,axis=0).tolist(),
                generic_low_k_slope_max=np.max(slopes,axis=0).tolist(),
                generic_high_k_slopes=np.mean(generic_high,axis=0).tolist(),
                min_noncommutator=min(noncommutator))


def running():
    target, initial, b = 1e-15, .1, .1
    rows = []
    for a in [.01,.1,.5,1]:
        for decades in [3,6,12,19,30]:
            t=decades*math.log(10)
            rows.append(dict(A=a,decades=decades,power=initial*math.exp(-a*t),
                             log_slow=initial*(1+b*t)**(-a/b)))
    t=19*math.log(10)
    return dict(rows=rows,initial=initial,target=target,
                required_A_power=math.log(initial/target)/t,
                required_A_log_slow=b*math.log(initial/target)/math.log(1+b*t))


def transmutation():
    b=1/(16*math.pi**2)
    def logratio(g):
        return -1/(2*b*g*g*math.log(10))
    return dict(b=b,rows=[dict(g=g,log10_ratio=logratio(g),log10_shift_plus_1pct=logratio(g*1.01)-logratio(g),
                          log10_shift_minus_1pct=logratio(g*.99)-logratio(g)) for g in [.5,.8,1,1.2,1.5,2]])


def run():
    return dict(schema=1, lattice=lattice(),coupled=coupled(),running=running(),transmutation=transmutation())


if __name__=="__main__":
    print(json.dumps(run(),sort_keys=True,indent=2,allow_nan=False))

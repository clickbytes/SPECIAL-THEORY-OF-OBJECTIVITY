"""Deterministic E2 identity-kernel root-memory predictions; no campaign data read."""
from __future__ import annotations

import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
GENERATIONS = tuple(range(3, 8))


def event_count(g: int, initial_edges: int = 1) -> int:
    """Events to reach baseline generation g from a single-edge seed."""
    if initial_edges != 1:
        raise ValueError("this generation mapping is defined for the single-edge baseline only")
    return (6**g - 1) // 5


def memory_product(q: float, a: float, b: float, t: int, initial_edges: int = 1) -> float:
    """Exact coefficient multiplying the initial root gap after t events."""
    if t < 0 or initial_edges < 1:
        raise ValueError("t must be nonnegative and initial_edges positive")
    lam_num = 6.0 * (1.0 - q) * (a + b)
    return math.prod(1.0 - lam_num / (initial_edges + 5.0 + 5.0*j) for j in range(t))


def identity_share(root: int, q: float, a: float, b: float, t: int, initial_edges: int = 1) -> float:
    """Exact expected D-edge share under uniform-edge identity-copy dynamics."""
    if root not in (0, 1) or not (0 <= q <= 1 and 0 <= a <= 1 and 0 <= b <= 1):
        raise ValueError("invalid root or probability")
    s = a + b
    if s == 0:
        return float(root)
    fixed = a/s
    product = memory_product(q, a, b, t, initial_edges)
    return fixed + (root-fixed)*product


def gamma_asymptotic(q: float, a: float, b: float, initial_edges: int = 1) -> dict:
    """Gamma form and large-t coefficient when alpha-lambda is positive."""
    alpha = (initial_edges + 5.0) / 5.0
    lam = (6.0 / 5.0) * (1.0-q) * (a+b)
    alpha_minus_lambda = alpha-lam
    if alpha_minus_lambda <= 0:
        return dict(alpha=alpha, lambda_=lam, asymptotic_constant=None,
                    status="FINITE_PRODUCT_ONLY_ALPHA_MINUS_LAMBDA_NONPOSITIVE")
    log_c = math.lgamma(alpha)-math.lgamma(alpha_minus_lambda)
    return dict(alpha=alpha, lambda_=lam, asymptotic_constant=math.exp(log_c),
                status="GAMMA_RATIO_VALID", gamma_ratio=(
                    "Gamma(t+alpha-lambda) Gamma(alpha) / "
                    "[Gamma(alpha-lambda) Gamma(t+alpha)]"))


def generation_record(q: float, a: float, b: float, g: int) -> dict:
    t = event_count(g)
    p = memory_product(q, a, b, t, 1)
    s = a+b
    if s == 0:
        xstar = None
        x0 = 0.0
        x1 = 1.0
        regime = "NO_INNOVATION_ROOTS_ABSORBING"
    else:
        xstar = a/s
        x0 = xstar*(1-p)
        x1 = xstar+(1-xstar)*p
        regime = ("NO_INNOVATION_Q_EQUALS_ONE_ROOTS_UNCHANGED" if q == 1
                  else "ONE_SIDED_D_TO_T_ABSORBING" if a == 0
                  else "ONE_SIDED_T_TO_D_ABSORBING" if b == 0
                  else "TWO_SIDED_INNOVATION")
    return dict(generation=g, events=t, edges=1+5*t, product_root_gap=p,
                fixed_point=xstar, expected_share_root0=x0, expected_share_root1=x1,
                expected_root_gap=x1-x0, regime=regime)


def profiles() -> list[dict]:
    # Historical reference pair (a=b=epsilon), and all prespecified E2 gates.
    result = [dict(label="historical_q050_eps025", q=.50, a=.25, b=.25),
              dict(label="historical_q075_eps010", q=.75, a=.10, b=.10),
              dict(label="e2_no_innovation", q=.50, a=0., b=0.)]
    for ratio, label in ((.10,"a05_b45"),(.25,"a125_b375"),(.50,"a25_b25"),
                         (.75,"a375_b125"),(.90,"a45_b05")):
        result.append(dict(label="e2_ratio_"+label,q=.50,a=.5*ratio,b=.5*(1-ratio)))
    result.extend((dict(label="e2_one_sided_a00_b50",q=.50,a=0.,b=.50),
                   dict(label="e2_one_sided_a50_b00",q=.50,a=.50,b=0.)))
    return result


def calculate() -> dict:
    rows=[]
    for profile in profiles():
        q,a,b=(profile[k] for k in ("q","a","b"))
        rows.append(dict(**profile, asymptotic=gamma_asymptotic(q,a,b),
                         generations=[generation_record(q,a,b,g) for g in GENERATIONS]))
    controls=[]
    for root in (0,1):
        for q,a,b in ((1.,.25,.25),(.5,0.,0.),(.5,0.,.5),(.5,.5,0.)):
            vals=[identity_share(root,q,a,b,t,1) for t in (0,1,7,43,259,55987)]
            controls.append(dict(root=root,q=q,a=a,b=b,t=[0,1,7,43,259,55987],share=vals))
            if q==1 or a+b==0:
                assert all(abs(v-root)<1e-14 for v in vals)
            if a==0 and b>0 and root==0:
                assert all(abs(v)<1e-14 for v in vals)
            if b==0 and a>0 and root==1:
                assert all(abs(v-1)<1e-14 for v in vals)
    # Root-gap product is independent of asymmetry ratio at fixed a+b.
    for g in GENERATIONS:
        values=[generation_record(.5,.5*r,.5*(1-r),g)["product_root_gap"]
                for r in (.10,.25,.50,.75,.90,0.,1.)]
        assert max(values)-min(values)<1e-14
    return dict(schema="mgrel05.identity-root-memory",schema_version=1,
                status="DETERMINISTIC_ANALYTIC_CONTROL_ONLY",uses_pilot_or_confirmation_data=False,
                recurrence=("x[t+1] = x[t] + 6(1-q)/(M0+5+5t) * [a(1-x[t])-b*x[t]]; "
                            "M[t]=M0+5t; x0=root"),
                root_gap=("Delta[t]=Delta[0]*Product(j=0..t-1)[1-6(1-q)(a+b)/(M0+5+5j)]"),
                fixed_point=("a/(a+b) when a+b>0; when a+b=0 the root composition is absorbing"),
                asymptotic=("lambda=(6/5)(1-q)(a+b), product ~ C*t^-lambda; "
                            "C=Gamma(alpha)/Gamma(alpha-lambda), alpha=(M0+5)/5, where alpha-lambda>0"),
                caveats=["Exact finite product is used for reported generations; power law is an asymptotic statement.",
                         "Root-memory decay is a topology-free identity-kernel expectation, not a phase or transition claim.",
                         "No stochastic E2 pilot rows were read; deterministic values are not estimates from histories."],
                profiles=rows,small_exact_controls=controls)


def render_note(value: dict) -> str:
    out=[
        "# Exact identity-kernel root memory for E2",
        "",
        "## Recurrence and closed form",
        "",
        "Let `x_t` be the expected D-edge share after `t` replacement events, `M_t=M_0+5t`, and let `a` be the T→D gate and `b` the D→T gate after inheritance rejection. Under the identity kernel, a uniformly selected parent edge has mean tag `x_t`, so inherited parent tags alone do not change the expected share. The one-event conditional expectation is",
        "",
        "```text",
        "x[t+1] = x[t] + 6(1-q)/(M0+5+5t) * [a(1-x[t]) - b*x[t]]",
        "```",
        "",
        "For `s=a+b>0`, the fixed point is `x*=a/s`, and the root-memory factor is",
        "",
        "```text",
        "P_t = Product(j=0..t-1) [1 - 6(1-q)s/(M0+5+5j)]",
        "x_t(root) = x* + (root-x*) P_t",
        "Delta_t = (x_t(root=1)-x_t(root=0)) = P_t",
        "```",
        "",
        "Put `alpha=(M0+5)/5` and `lambda=(6/5)(1-q)s`. When `alpha-lambda>0`, the exact product also has the gamma form `Gamma(t+alpha-lambda) Gamma(alpha) / [Gamma(alpha-lambda) Gamma(t+alpha)]`, so `P_t ~ C t^-lambda`, with `C=Gamma(alpha)/Gamma(alpha-lambda)`. The finite product, not the asymptotic approximation, is used in the tables below.",
        "",
        "If `q=1`, then the recurrence is `x[t+1]=x[t]`: every composition is a fixed point, `P_t=1`, and both root compositions remain unchanged. If `a+b=0`, there is no innovation and root compositions are absorbing for any `q`; the innovation fixed point is undefined. For `a=0,b>0`, the D-free state is absorbing (`x*=0`). For `b=0,a>0`, the all-D state is absorbing (`x*=1`). These are exact boundary cases, not fits.",
        "",
        "## Deterministic generation values",
        "",
        "The predictions below use the single-edge seed (`M0=1`), with `t=(6^g-1)/5` and `M=6^g`. The two historical settings use `a=b=epsilon`; the asymmetric E2 grid keeps `a+b=.50` and varies `a/(a+b)` over `.10,.25,.50,.75,.90`, plus no innovation and the two one-sided gates.",
        "",
        "| Profile | q | a | b | lambda | Fixed point | g | events | x(root 0) | x(root 1) | root gap |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for profile in value["profiles"]:
        for g in profile["generations"]:
            fixed=profile["asymptotic"]
            xstar="—" if g["fixed_point"] is None else f"{g['fixed_point']:.8f}"
            out.append(f"| {profile['label']} | {profile['q']:.2f} | {profile['a']:.3f} | {profile['b']:.3f} | {fixed['lambda_']:.3f} | {xstar} | {g['generation']} | {g['events']} | {g['expected_share_root0']:.8f} | {g['expected_share_root1']:.8f} | {g['product_root_gap']:.8f} |")
    out.extend([
        "",
        "At fixed `q=.50` and `a+b=.50`, all seven positive-innovation profiles share the same root gap at each generation; asymmetry changes the fixed point and the two branch compositions, not the gap product. The `.50/.50` profile is repeated as the historical q=.50, epsilon=.25 setting. The q=.75, epsilon=.10 setting has `a+b=.20` and asymptotic exponent `lambda=.06`, versus `lambda=.30` for q=.50 and sum=.50.",
        "",
        "## Relation to topology-dependent drift",
        "",
        "This is the topology-free identity expectation only. For a graph state with active D share `x`, candidate directional interface masses `u,v`, and `M` edges, the conditional innovation increment is `6(1-q)/(M+5) * [a(1-x)-b*x]`. The extra candidate copy increment is `6(1-q)/(M+5) * [(1-a)u-(1-b)v]`; it separates into normalized copy and asymmetric copy gate. Thus an observed trajectory’s departure from the identity prediction can be assigned to topology-dependent copy terms only after retaining the realized-minus-conditional residual and checking its numerical closure. The independent graph-state controls `K+`, `K−`, and `K0` have `delta` respectively `+.25*delta_candidate`, `-.25*delta_candidate`, and `0` at equal `.25` mean off-diagonal probability. This note does not evaluate any fresh stochastic arm.",
        "",
        "## Scope and reproducibility",
        "",
        "These are exact deterministic expectations, not estimates from histories and not evidence for a transition. The g3–g7 finite window has 43 through 55,987 events; a power-law asymptote should not replace finite products in that range without checking the correction factor. No pilot E2 values were read. The JSON is generated by `identity_root_memory.py`; it also checks absorbing cases and asymmetry invariance of the root-gap product.",
        "",
    ])
    return "\n".join(out)


def main():
    out=HERE/"identity-root-memory-predictions.json"
    value=calculate()
    out.write_text(json.dumps(value,sort_keys=True,indent=2)+"\n")
    note=HERE/"E2-IDENTITY-ROOT-MEMORY.md"
    note.write_text(render_note(value))
    import hashlib
    print(json.dumps({"json":str(out),"json_sha256":hashlib.sha256(out.read_bytes()).hexdigest(),
                      "note":str(note),"note_sha256":hashlib.sha256(note.read_bytes()).hexdigest(),
                      "script_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                      "profiles":len(value["profiles"])}))

if __name__=="__main__":
    main()

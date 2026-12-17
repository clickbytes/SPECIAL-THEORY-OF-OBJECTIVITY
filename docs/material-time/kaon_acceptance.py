"""Public thesis scalar sensitivity check, no real event data."""
import json, math
from decimal import Decimal, localcontext

# Thesis figure 44; PDG 2024 charged-kaon mass; Ott & Pritchard 1971.
p, mass, c = 74850., 493.677, .299792458  # MeV/c, MeV/c², m/ns
u = p/mass
ref, fitted = 12.380, 11.28
L0, L1 = c*u*ref, c*u*fitted
s = 1/L0-1/L1
# Over a finite window, if efficiency ratio = exp(s*z), density
# exp(-z/L0)*exp(s*z) is exactly proportional to exp(-z/L1).
def normalized_bins(L, W, residual_slope=0, width=.5):
    n = round(W/width)
    slope = -1/L + residual_slope
    # Integrate each bin and normalize; bin widths identical.
    a = [math.exp(slope*i*width) for i in range(n)]
    tot = sum(a)
    return [x/tot for x in a]

def information(L, W):
    # Fisher information for log L for a truncated exponential with
    # floating normalization and perfectly known acceptance.
    with localcontext() as ctx:
        ctx.prec=50
        x=Decimal(str(W))/Decimal(str(L))
        e=x.exp()
        return float(1 - x*x*e/(e-1)**2)
report={"p_MeV_c":p,"mass_MeV_c2":mass,"gamma":math.hypot(1,u),
        "reference_ns":ref,"candidate_ns":fitted,"candidate_over_reference":fitted/ref,
        "decay_length_reference_m":L0,"decay_length_candidate_m":L1,
        "efficiency_log_slope_per_m":s,
        "naive_quote_difference_sigma":(ref-fitted)/math.hypot(.016,.25),
        "windows":[]}
for W in [10.5,73.]:
    a=normalized_bins(L0,W,s)
    b=normalized_bins(L1,W)
    d=max(abs(x-y) for x,y in zip(a,b))
    assert d<1e-14
    I=information(L0,W)
    report["windows"].append({"length_m":W,
      "efficiency_ratio_end_over_start":math.exp(s*W),
      "max_normalized_bin_difference":d,
      "shape_fisher_per_event_log_tau":I,
      "accepted_events_for_candidate_fractional_se_at_reference":1/(I*(.25/fitted)**2)})
print(json.dumps(report,indent=2))

# seed_lambda: SEED + foundation(λ) as code

A hypothetical generator of physical scales, written section by section as the hypothesis is stated. **A construction, not a derivation.** Every piece carries its status in `STATUS` inside the code.

| Section | What it does |
| --- | --- |
| `Inputs` | measured numbers (m_t, M_h, α_s, M_W, m_ν) and the new particles of a non-empty desert: a Higgs-portal scalar S (M_S, κ, λ_S) and a seesaw neutrino N (y_N, M_N). `None` marks an unknown. |
| CODE `foundation_residuals` | F1: λ(M_Pl) = 0; F2: β_λ(M_Pl) = 0. F3 (CPT mirror) and F4 (Λ from the history of matter) are stated, not used numerically. |
| DECODER `decode` | matching at M_t (Buttazzo et al. 2013, eqs. 55–60), then the flow to M_Pl: Standard Model at three loops (`sm3loop.py`, copied unchanged from clickbytes/seed, iteration 134), S and N at one loop above their thresholds. |
| SOLVE `solve` | Newton's method on any unknown inputs until the chosen conditions hold. |
| STRUCTURE `structure` | atom, planet, star, white-dwarf and neutron-star scales as bare products of α, β = m_e/m_p and α_G. |
| CLOCK `clock` | Compton ticks of matter, ε = Λ l_P², the cap 3π/ε, ticks so far, v/M_Pl. |
| CLOSURE `report` | prints the input, the couplings at M_Pl and whether F1 and F2 are met. |

## Run

```sh
pip install numpy
python seed_lambda.py
```

Seconds on one CPU core. The output of the two worked examples is in `example_output.txt`.

## Example inputs

```python
from seed_lambda import Inputs, solve, report

# 1. Pure Standard Model: which top mass makes lambda(M_Pl) = 0?
sm = solve(Inputs(m_t=None), unknowns=("m_t",), start=(171.0,), conditions=("F1",))
report("SM", sm)                     # m_t = 170.972 GeV; beta_lambda(M_Pl) = +1.3e-4 (almost zero by itself)

# 2. Measured top, scalar at 1 TeV, seesaw neutrino: find kappa and y_N for F1 and F2 together
x = Inputs(m_t=172.57, M_S=1e3, lambda_S=0.1, kappa=None, y_N=None)
report("desert", solve(x, unknowns=("kappa", "y_N"), start=(0.30, 0.56)))
                                     # kappa = 0.3046, y_N = 0.5713, M_N = 1.98e14 GeV
```

Any field can be made an unknown: for example `unknowns=("M_S", "y_N")` with κ fixed, or `vev_jump=` for a singlet with a vacuum value (the SMASH-type threshold).

## Not implemented

E_Ω, the relic abundance of S. With it the scalar mass becomes an output and the construction makes one sealed prediction: the mass and coupling of dark matter.

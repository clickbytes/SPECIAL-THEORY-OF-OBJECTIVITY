# Proposal: the objective form of FOUNDATION is tangency

**A proposal, not a result and not part of the theory.** It is written for the author to accept, change or decline; `docs/theory.md` is untouched. Source: the coordination notes `physics/JUNCTION.md` (the comparison below, exploratory) and `physics/ALIGNMENT.md` of clickbytes/clickbytes, 2026-12-09.

## The question

O4 states FOUNDATION as two conditions at the end point of the scale, λ_H(M_Pl) = 0 (F1) and β_λ(M_Pl) = 0 (F2). The theory's own selection rule says that an objective statement contains no absolute structure except the causal class. A scale at which a condition is imposed is a choice of end point; is the condition independent of it?

## What was found (exploratory)

| Form | Depends on the end scale? |
|---|---|
| F1 at an end point | hardly: the critical top mass moves by 0.03 GeV among M_Pl, M_Pl/√2 and M_Pl/√(8π) |
| F2 at an end point | yes: β_λ there changes by a factor of about 1.9 |
| tangency, min over μ of λ_H(μ) = 0 | no: the condition names no scale; the point where λ touches zero is a property of the running (about 4.8 × 10¹⁷ GeV for the Standard Model at the critical top mass) |

So F2 at an end point is a convention, and L11 (y_N = 0.27, M_N = 4.5 × 10¹³ GeV) inherits it (see the note added to `docs/theory-space.md`). Tangency says the same thing as "F1 and F2 at the point where the quartic is smallest": it is F1 and F2 without the choice of the point.

## The proposal

State O4 as tangency: the Higgs quartic, run over all scales, touches zero and does not cross it. F1 and F2 at the touching point are then consequences, not two postulates at an imposed scale. This removes the end scale from O4, and it is the only form of the four in use in the lab (SEED `docs/foundation.md`, section on the forms) that is invariant under it.

## What it would change, and what it would not

- It changes the status of L11. **Redone on 2026-12-09** (`analysis/l11-tangency/`, paragraph after L11 in `docs/theory-space.md`): under tangency two residents fix no neutrino mass; they leave a family, y_N from 0 to 0.27, and L11's y_N = 0.273 is its edge, where the touching point reaches M_Pl. At the reduced Planck mass the edge is 0.171 (M_N by a factor 2.6). So, if O4 is restated as tangency, "F1 and F2 predict no mass" holds for two residents as well, and the only statement left is an upper bound on y_N that depends on the end scale.
- It would not change E1 or E14 (they are F1 at M_Pl and move by 0.03 GeV).
- It does not say that FOUNDATION holds: at the measured top mass the quartic crosses zero at about 4 × 10¹⁰ to 10¹¹ GeV (see AVED C-0011 for the unresolved scale).

## A check that would be informative [inference, not made]

AVED's closed form of the valley tilt, d ln f/dL = 2/L − c₀ with f ∝ L² e^(−c₀L), has a double zero at the scale μ* where the valley potential touches zero; a plain crossing would give 1/L. If this reading of AVED's `analysis/explore/forward.py` is right, the sky measures the tangency form at the Jordan end of the renormalisation scale (α = 0) and not at the Einstein end (α = 1). It needs AVED's check.

## What the author decides

Whether O4 is restated as tangency; whether L11 is redone under it; whether the alternative of keeping F1 and F2 at M_Pl with the end scale declared as a convention is preferred.

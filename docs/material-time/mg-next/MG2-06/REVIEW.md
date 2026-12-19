# MG2-06 review record

Independent-agent verification pending. The packet supplies an analytic derivation and finite-difference force control, positive-frequency ratio, exact switch and reverse tests, rejection controls and fixed-graph step-size tests. The errors and failing prescribed integration steps are retained in the result. The six-vertex controls carry CONDITIONAL status, with no evidence promotion or large-graph dynamics claim.

## Coordinator derivation review

DERIVED. For an undirected edge, write x=q_si-q_sj and y=q_ti-q_tj. Differentiating the edge potential gives partial_x U=J_s x+lambda xy²/2 and partial_y U=J_t y+lambda yx²/2. Forces at the two endpoints are opposite. Translation of either field leaves x and y invariant, so each total canonical momentum is conserved. H=sum of nonnegative terms for positive J and nonnegative lambda. Along Hamiltonian trajectories, dH/dtau is the sum of cancelling products of its canonical derivatives.

For a valid central-edge switch, degree masses are unchanged, q,p are unchanged, and the old/new edge potential difference is the entire field-energy change. Updating only the retained central store by minus that difference exactly cancels it. Carrying each removed outer store to its corresponding new edge and applying the inverse swap restores stores because the inverse energy difference is the negative of the forward one. At fixed q,p the inverse central balance is nonnegative whenever the initial store was nonnegative. This proves reversibility of the accepted graph operation, separate from the distribution of proposed events.

The Hessian at zero displacement contains J_s L and J_t L on independent sectors. With common degree masses, their positive normalized mode frequencies differ by sqrt(4/1)=2. This conclusion survives any lambda in the specified quartic family around zero field. It supplies a mathematical counterexample to generic equality of linear coefficients.

The logged 32 small configurations preserve all failed step-size comparisons. The full planned graph evolution remains blocked by those numerical failures and missing positive geometry/criticality prerequisites.

## Independent matter-agent derivation and control audit

DERIVED. Fix the two fields and their canonical momenta during the switch a-b-c-d to a-c-b-d. Write V(u,v) for the complete two-sector edge potential in the frozen protocol. The degrees and thus the kinetic masses are invariant. The field-energy change is exactly

\[
\Delta=V(a,c)+V(b,d)-V(a,b)-V(c,d).
\]

The correspondence of outer stores is e'_ac=e_ab and e'_bd=e_cd, with all unrelated edges unchanged. The retained central store is e'_bc=e_bc-Delta. The sum of outer stores is identical before and after the operation, so the change of total energy is Delta-Delta=0. The proposed graph is connected because the old connections a-b and c-d can be traversed through a-c-b and c-b-d. If e'_bc is negative, the proposal is rejected with all fields and stores unchanged.

On the accepted graph, the inverse path is a-c-b-d. Its edge-energy change is -Delta. Restoring the central store gives e''_bc=e'_bc+Delta=e_bc, which is nonnegative by assumption. Carrying the corresponding outer stores back gives the original labelled state exactly. This constructs the inverse for each accepted operation independently of the event-scheduling distribution. The proof holds for the frozen bounded-degree local move and arbitrary allowed field values. It supplies no bound on numerical integration drift between switch events.

Independent reaggregation of the 32 saved cell rows confirmed all 32 standard acceptances, all degree/connectivity checks and all 32 forced positive-cost zero-store rejections. Minimum final standard store is 0.044246 and maximum relative switch energy discrepancy is 3.70e-16, with maximum inverse-store error 2.78e-17. Applying the actual 1e-4 energy-drift criterion to all saved trajectories yields 0/32, 8/32, 32/32 passing for dt=.02,.01,.005. The exact local map is DERIVED and the finite numerical controls are COMPUTED. The failed coarser step-size screen remains a numerical blocker for the larger field trajectories. No independent new simulation was run for this review.

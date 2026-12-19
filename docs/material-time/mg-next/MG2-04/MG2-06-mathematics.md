# MG2-06 mathematical preparation

**DERIVED, conditional on the supplied Hamiltonian and positive graph degrees.** This is a preparatory derivation for the separate MG2-06 protocol. Numerical validation and field trajectories belong to that packet.

For a fixed undirected edge set orient each edge arbitrarily and let B be its incidence matrix, with one +1 and one -1 in each row. Let D be the diagonal degree matrix. Write x=Bq_s and y=Bq_t. For fixed graph and nonnegative lambda the energy is a sum of nonnegative terms

```
H = (p_s^T D^-1 p_s + p_t^T D^-1 p_t)/2
    + Js x^T x/2 + Jt y^T y/2
    + lambda sum(x^2 y^2)/4.
```

Hamilton's equations are

```
dq_s/dtau = D^-1 p_s
dp_s/dtau = -B^T [Js x + (lambda/2) x y^2]
dq_t/dtau = D^-1 p_t
dp_t/dtau = -B^T [Jt y + (lambda/2) y x^2].
```

Here all vector products inside brackets are componentwise. Since the chain-rule derivative of H equals a sum of cancelling canonical gradient products, it vanishes. B times the constant vector is zero, so both global shifts are independent symmetries and each total momentum is conserved. For connected graphs the uniform displacement and uniform velocity mode in each sector are free zero-frequency modes; uniform velocity corresponds to p proportional to the degree vector. The quartic interaction has vanishing Hessian about q_s=q_t=0, so D^(1/2)q in each sector obeys d²Q/dtau² = -J L_normalized Q. The frequency ratio is sqrt(Jt/Js)=2. This furnishes an exact small-amplitude counterexample to generic equalization.

For the degree-preserving switch a-b-c-d to a-c-b-d, leave q,p fixed. Only the edge potentials of (a,b),(c,d) and (a,c),(b,d) change. On the central edge subtract this difference Delta from its stored energy, accepting when the result is nonnegative. Carry the energies of (a,b) to (a,c) and (c,d) to (b,d). The inverse operation uses the oriented path a-c-b-d, interchanges the signs of Delta, and transports these two stores back. Hence accepted moves are bijective, reversible and exactly total-energy preserving. The reverse is affordable because its central-store result is the original nonnegative value. A rejected proposal is the identity on state. The central edge and both endpoint labels must be saved or reconstructed unambiguously.

Between switches a kick-drift-kick Verlet step integrates with fixed degrees and incidence. For a Poisson event, integrate up to the exact event time, apply the switch, then integrate the remaining interval against the new incidence. Hamiltonian energy is exact for continuous fixed-graph flow and accepted discrete moves; finite-step integration contributes numerical drift, which needs the preregistered step-size checks.

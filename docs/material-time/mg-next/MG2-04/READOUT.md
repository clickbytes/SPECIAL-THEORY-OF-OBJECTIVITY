# MG2-04 — coherent evolution of local labelled gadgets

**COMPUTED / CONDITIONAL.** 20 of 20 cells completed; 0 pending.

The question is whether quantum amplitudes can change the probability of local graph classes beyond the initial classical weights. The assumed Hilbert space is a tensor product of 24 labelled gadget graphs and 256 binary two-sector configurations, hence dimension 6144. Terminal states are fixed inputs. The graph operator is a complete bipartite coupling between the 12 D and 12 T labels of the same gadget. It is local within the six-vertex gadget and the model has no dynamical large-scale graph.

The input energy and spin terms use beta=0.5, lambda=1, Js=1, Jt=4, hs=0.5 and ht=1. The mixed preparation is the diagonal classical population distribution. The pure preparation has positive square-root amplitudes. Both evolve under the same time-independent Hermitian operator, and initial graph/matter measurement populations coincide.

## Graph probabilities

| Terminal b (a fixed +,+) | Gamma | Signed | Initial D | Maximum absolute pure–mixed D difference | Maximum mixed SE | Phase draws |
|---|---:|---|---:|---:|---:|---:|
| +,+ | 0 | False | 0.456123 | 0.000000 | 0.000000 | 32 |
| +,+ | 0.25 | False | 0.456123 | 0.042825 | 0.003892 | 32 |
| +,+ | 1 | False | 0.456123 | 0.101795 | 0.005890 | 32 |
| +,+ | 0.25 | True | 0.456123 | 0.013072 | 0.005171 | 32 |
| +,+ | 1 | True | 0.456123 | 0.058795 | 0.004576 | 32 |
| +,- | 0 | False | 0.455899 | 0.000000 | 0.000000 | 32 |
| +,- | 0.25 | False | 0.455899 | 0.047021 | 0.002923 | 32 |
| +,- | 1 | False | 0.455899 | 0.064330 | 0.003748 | 32 |
| +,- | 0.25 | True | 0.455899 | 0.043670 | 0.003891 | 32 |
| +,- | 1 | True | 0.455899 | 0.045749 | 0.002781 | 32 |
| -,+ | 0 | False | 0.520722 | 0.000000 | 0.000000 | 32 |
| -,+ | 0.25 | False | 0.520722 | 0.035067 | 0.003633 | 32 |
| -,+ | 1 | False | 0.520722 | 0.202548 | 0.003431 | 32 |
| -,+ | 0.25 | True | 0.520722 | 0.053252 | 0.003534 | 32 |
| -,+ | 1 | True | 0.520722 | 0.268853 | 0.003186 | 32 |
| -,- | 0 | False | 0.546676 | 0.000000 | 0.000000 | 32 |
| -,- | 0.25 | False | 0.546676 | 0.077670 | 0.001936 | 32 |
| -,- | 1 | False | 0.546676 | 0.110998 | 0.002720 | 32 |
| -,- | 0.25 | True | 0.546676 | 0.084464 | 0.002176 | 32 |
| -,- | 1 | True | 0.546676 | 0.052326 | 0.002587 | 32 |

Largest completed difference is 0.268853. The pure and mixed preparations also generally differ in energy because the coherent state has off-diagonal density-matrix elements. Consequently the comparison measures preparation dependence with correlated initial energy, rather than equal-energy coherence dependence. The random-phase trace estimates are unbiased for linear observables; the mutual information computed from the estimated joint distribution can have finite-sampling bias. Results retain both independent phase halves and all estimates.

## Controls

- Internal relabelling and terminal flip errors {'terminal_flip_energy': 0, 'internal_permutation': 0.0}.
- Largest Hermiticity error 0.
- Largest sparse eigensolver residual 3.41e-10. Protocol maximum 1e-8.
- Largest absolute norm error 1.4e-12.
- Largest absolute energy drift 6.16e-12.
- Largest Gamma=0 class-probability drift 3.35e-13.
- Largest zero-hopping block eigensolver residual 1.78e-13; sparse-vs-dense pure amplitude error 2.15e-13.

- Signed cycle products [-1.0]; largest gauge probability error 0 and sampled eigenvalue difference 0.

For the signed graph coupling consider D at spin configuration s, T at s, T at s' differing in one internal s spin, then D at s' and back to D at s. The two graph edge signs differ while the two spin edge signs agree. Their product is negative, whereas the unsigned cycle has positive product. Diagonal basis rephasings preserve such products, so the signed operator is genuinely distinct. The numerical gauge check uses W=1 on D and W=s_2 on T and transforms both H and the initial state. Unitary similarity preserves the full spectrum algebraically; the sparse check samples one eigenvalue and the matrix-exponential check compares probabilities.

- Independent explicitly assembled 24×24 blocks using scipy.linalg.expm agree with the eigenbasis mixed trace to 4.11e-15; maximum random-phase mean error 0.00967. The separate implementation also retains all phase samples.

## Interpretation

The finite local probability comparison does not imply stable geometry, independent propagation or emergent Lorentz symmetry. The unitary models preserve energy and norm by construction. The protocol is a local dynamical example with graph–matter feedback, whose extension to growing graphs would require a separately defined Hamiltonian and new controls.

Related literature verified from the abstracts: [Konopka, Markopoulou and Severini, Quantum Graphity](https://arxiv.org/abs/0801.0861) explores graph Hilbert spaces and possible low-energy locality. [Konopka, Statistical Mechanics of Graphity Models](https://arxiv.org/abs/0805.2283) studies graph configuration spaces and temperature-dependent statistical behavior, including the significance of matter degrees of freedom. These precedents motivate the restricted graph–matter example. Their thermodynamic results concern different models.

The most direct next experiment is an energy-matched preparation comparison followed by a separately frozen spatially extended coherent model if it admits tractable controls. The MG2-06 classical coupled-field Hamiltonian is a separate dynamical model; see [derivation](MG2-06-mathematics.md).

## Reproduction and artifacts

- [Frozen protocol](PROTOCOL.md), [execution supplement](EXECUTION.md), [numerical addendum](NUMERICAL-ADDENDUM.md).
- [Initial interrupted computation](initial-results.json) and [initial implementation](initial-run.py).
- [Code](run.py), [complete or checkpointed results](results.json), [independent block control code](verify.py).
- Wall seconds for the main continuation 175.528.
- Reproduction command in the packet directory:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python verify.py
python summarize.py
```

Pending cells: [].

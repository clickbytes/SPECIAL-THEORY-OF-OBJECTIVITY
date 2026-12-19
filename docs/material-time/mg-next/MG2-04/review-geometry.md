# Independent mathematical review by Agent A

Derived from the frozen MG2-04 Hamiltonian before inspecting the implementation. This review addresses enumeration, class conservation, the signed cycle and the basis-convention control.

## Dimension

The permutation group S4 acts on the four internal labels, fixing terminal labels. For D the two middle degree-2 vertices may be exchanged. The internal vertices incident to a specified terminal are fixed. The stabilizer has exactly two elements. For T the vertex adjacent to both terminals and the vertex adjacent to it in the triangle are fixed, while the other two triangle vertices may be exchanged. Its stabilizer also has two elements. Orbit-stabilizer therefore gives 24/2 = 12 labeled graphs independently for both D and T. Their distinct terminal incidence patterns ensure disjoint orbits. Four sites with two binary sectors give 2^8 = 256 matter configurations and the full dimension is 24 × 256 = 6144.

## Gamma=0 class conservation

Define Q_D as the sum of basis projectors for all D graphs and every internal matter configuration, and Q_T = I − Q_D. The diagonal energy commutes with both. Each internal spin flip leaves the graph label fixed and commutes with both. At Gamma=0 the graph term vanishes, so [H,Q_D]=[H,Q_T]=0. Consequently exp(−iHτ) commutes with both, and Tr(Q_D ρ(τ)) = Tr(Q_D ρ(0)) for all initial density matrices, including mixtures and coherent pure states. This exact result is independent of beta, the fixed terminal states or the sizes of spin-flip coefficients.

## Non-removable sign

Choose any labeled D and T and a matter configuration x with parity p(x)=product of the four s spins = +1. Flip a single internal s spin to obtain x′ with parity −1. The four-cycle is D,x → T,x → T,x′ → D,x′ → D,x. The edge signs with Gamma>0 and h_s>0 are −, −, +, −, giving product −1. The unsigned graph rule yields four negative amplitudes, product +1. Under diagonal unitary W each transformed Hamiltonian entry is multiplied by w_i w_j*, and these factors cancel around any closed cycle. Thus the signed and unsigned models are inequivalent under diagonal rephasing in the full model. The obstruction disappears when either Gamma or h_s vanishes: the cycle then no longer consists of nonzero matrix entries.

An explicit convention change is W(D,x)=1 and W(T,x)=p(x). W turns the parity-signed D/T transition into the unsigned negative graph amplitude. It also reverses the sign of the s-flip amplitudes inside T while leaving D and t flips unchanged. The frustration is redistributed, not removed. For H′ = WHW† and ρ′(0)=Wρ(0)W†, U′(τ)=WU(τ)W†. Since W is diagonal in the measurement basis, every diagonal-basis probability and each class marginal is exactly preserved, with identical spectra by unitary similarity. This derivation checks the physical significance of the sign structure without assuming a numerical output.

**DERIVED** — Local class conservation and cycle frustration follow exactly under the stated assumptions. Full numerical correlation and estimator convergence require separate comparison with the computed artifact.

## Comparison with results after derivation

The reported dimensions [12,12,256,6144] agree with the orbit-stabilizer derivation. The four Gamma=0 class-probability errors in results.json are 1.625e−13, 2.101e−13, 3.347e−13 and 6.461e−14. These agree with exact class conservation at the observed numerical precision. All Hermiticity errors are zero and the maximum reported eigensolver residual is 3.409e−10, below the frozen 1e−8 bound. The reported numerical gauge uses a different diagonal W (one selected internal spin on T); the same similarity identity applies to it. The negative signed cycle matches the independently derived product.

**Review conclusion:** the dimension, conservation and non-removable sign statements are independently supported. The interpretation stays restricted to a six-vertex gadget. Initial coherent and mixed energies can differ, so the probability contrast is a preparation effect and cannot establish equal-energy coherence dependence. The random-phase estimator is unbiased for linear population observables; nonlinear mutual-information estimates may be biased. Neither of these limitations changes the exact cycle or conservation derivations.

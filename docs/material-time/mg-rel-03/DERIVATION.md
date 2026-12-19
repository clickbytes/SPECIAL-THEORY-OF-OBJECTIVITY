# Local lineage label dynamics — exact conditional drift

**DERIVED under the MG3-LINEAGE assumptions.** The active edge count M_t=1+5t is deterministic. Let X_t be the number of active edges tagged D, x_t=X_t/M_t. At a uniformly sampled edge, let A∈{0,1} be its current tag, and let B be the replacement gadget's type (D=1). Given A, the prescribed local memory takes B=A with probability q and otherwise draws Bernoulli(p). Therefore

\[
E[A\mid X_t,M_t]=x_t,\qquad E[B\mid A]=qA+(1-q)p.
\]

One event removes the selected edge and creates six edges tagged B:

\[
X_{t+1}=X_t-A+6B,\quad M_{t+1}=M_t+5.
\]

Hence the exact conditional one-step drift is

\[
E[x_{t+1}-x_t\mid X_t,M_t]
=\frac{6(1-q)(p-x_t)}{M_t+5}.
\]

When the initial label is Bernoulli(p), E[x_t]=p at every finite t. The expected D fraction of substitution events also equals p. This is a statement about ensemble means, with finite realized histories generally unequal. The matched shuffled control conditions on each actual blockwise count rather than relying on these expectations.

For any particular parent-to-child genealogy path, repeated application of the conditional transition gives

\[
E[B_{\ell}-p\mid B_0]=q^\ell(B_0-p).
\]

The correlation attenuation is by lineage steps, not physical distance or time. At q=0 tags carry no inherited bias. At q=1 the initial tag persists on all descendant edges, so a single history is pure D or pure T. At intermediate q the restoring drift toward p decreases with both q and graph size, which clarifies why finite realized composition need not match the nominal value and why a stronger memory can yield increased history dependence.

This identity concerns tags and counts only. No relation from this drift to the measured F64 reduction, spectral dimension or physical clock is assumed. The independent graph diagnostics test those consequences.

The formula can be checked directly by summing the four conditional A/B outcomes against their Bernoulli weights. [Source protocol](PROTOCOL.md) · [memory grid](ADDENDUM-02.md).

# What can survive a clock mismatch?

Mathematical follow-up to [ARC-C1](PROTOCOL.md). These identities follow
from the chosen operators on every undirected loop-free graph without
isolated vertices. They make no empirical claim about growth.

Let S be the symmetric normalized adjacency, L=I−S and e a localized
unit pulse. Write H(t), W(t) and R(k) for the return at that vertex
under heat, signed zero-velocity wave with kappa one and lazy walk.
Linearity preserves the identities below for any fixed source average.

## A built-in short-time clock

Diagonal entries of L equal one. Every graph has H'(0)=−1, W''(0)=−1
and R(1)=1/2. If two heat returns agreed exactly on an open time interval
after a positive dilation a, analyticity would give −1=−a at zero.
For wave returns the same argument gives −1=−a². Both force a=1.
This does not settle a finite-window tolerance question. It warns
against interpreting a near-unit short fit as a discovered universal
clock.

The first graph-dependent term is m2=(L²)ᵢᵢ=1+Σⱼ 1/(dᵢdⱼ) over
neighbors j. The expansions and two-step return give

~~~text
H(t) = 1 − t + m2 t²/2 + O(t³)
W(t) = 1 − t²/2 + m2 t⁴/24 + O(t⁶)
R(2) = m2/4
~~~

Degree-preserving exchanges leave the first terms fixed. They can
change m2 through the degrees of the new neighbors. A useful next test
would compare residuals after removing these terms and match m2
across selected sources before attributing residuals to larger scales.

## The same spectral measure under different time laws

For eigenvalues lambda and weights equal to squared overlaps with e,
H, W and R average exp(−lambda t), cos(sqrt(lambda)t) and
(1−lambda/2)^k, respectively. If the slow gap ratio is b, the slow
wave frequency ratio is sqrt(b). The mode can have zero or tiny weight
at a source. The gap ratio alone cannot predict a short return curve.

Two graph-independent transformations give checks without fitting any
time scale. For t≥0, K Poisson with mean 2t and Z standard normal,

~~~text
H(t) = E[R(K)] = E[W(sqrt(2t) Z)].
~~~

The probability generating function of K at 1−lambda/2 is
exp(−lambda t). The Gaussian cosine integral at sqrt(2t lambda)
gives the same factor. Summing with the common spectral weights proves
the identities. These are averages over times on the **same graph**.
They supply implementation checks, not independent evidence that
two distinct graphs share a clock. Varying the operator family or
introducing a separately specified evolution law would pose a
stronger independence test.

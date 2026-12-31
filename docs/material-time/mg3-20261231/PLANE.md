# R03D–E · Equal bond counts can fail even in the long-wave limit

[Static protocol](PLANE-PLAN.md) · [dynamic protocol](BLOCH-PLAN.md) · [static code](plane.py) · [Bloch solver](bloch.py) · [summaries](plane.txt) and [wave checks](wave.txt)

In one spatial dimension, permuting a fixed set of scalar springs in series preserves the harmonic mean. In two dimensions the paths through the springs matter. This control keeps identical per-axis histograms and tests three scalar fields in the **same** medium. The fields here are uncoupled. See [R03H](MIXED.md) for a genuinely coupled example.

## Exact six-site controls

For field i, define its effective matrix Aᵢ by minimizing the mean of the sum of bond stiffness times squared gradient for a constant imposed gradient plus a periodic scalar correction. Use unit inertia and spacing. The minimum is the imposed vector's quadratic form in Aᵢ. Positive stiffness fixes the minimizer up to an additive constant. In the discrete implementation the forward difference is taken at the base of each oriented bond. The two outgoing bonds use the same type in the deterministic motifs.

Index stiffnesses (1,4,25) by labels 0,1,2. The translated pattern uses label x+i modulo 3. Every field then has the same tensor diag(100/43,10), which is strongly anisotropic. For the other motif let h be y modulo 2. Use labels (x,x+1+h,x+2−h) modulo 3. Each field still sees all three stiffnesses equally often along each axis and every bond still carries one of each. But the first field keeps the original tensor while the other two have

$$
A_1=A_2=\frac{1}{6327994}
\begin{pmatrix}
25260919 & -7860294\\
-7860294 & 33838204
\end{pmatrix}.
$$

These fractions come from a grounded exact cell solve on the 3 by 2 primitive cell. A [current-based reconstruction](tensor_review.py) gave [the same result](tensor_review.out). The corrector can be tiled into each larger periodic cell, remains stationary for the strictly convex gradient energy, and therefore still minimizes it. A common homogeneous response is not a consequence of equal bond counts.

## Random samples

For each axis independently shuffle the same multiset of all six permutations of stiffness assignments. Use the maximum pairwise Frobenius distance D between tensors, normalized by the mean trace per dimension. Use A for the maximum distance of a tensor from its own isotropic projection, with the same denominator. In the two deterministic cases D is zero and 1.01501244, respectively. Neither D nor A is a speed difference. The table shows 24 independent samples per size with standard errors of the mean.

| Side | Mean D | SE of D | Mean A |
|---:|---:|---:|---:|
| 12 | 0.167811 | 0.008851 | 0.113743 |
| 24 | 0.080470 | 0.005137 | 0.053183 |
| 48 | 0.038233 | 0.002798 | 0.027142 |
| 96 | 0.022219 | 0.001570 | 0.014615 |
| 192 | 0.010596 | 0.000583 | 0.007158 |
| 384 | 0.005368 | 0.000275 | 0.003921 |

Mean D decreased by about 31.3 times over the tested range. This finite-size comparison is consistent with increasing agreement under the specified shuffling. It does not derive a universal power or convergence in every ensemble. [All 130 records through 192](plane.jsonl) and the [26 records at 384](large.jsonl) include the controls. Maximum relative linear residual was below 1.00 × 10⁻¹¹ and maximum flux versus energy discrepancy below 1.28 × 10⁻¹¹. The direct small-cell solve, uniform case and arithmetic/harmonic bounds passed. See [reduction](reduce_plane.py).

## Do actual waves reproduce the static prediction?

A separate solver assembles the twisted Hermitian stiffness matrix and extracts the two smallest eigenvalues. The stiffness matrix does not use a prior tensor estimate. At cell phase θ in direction e and side L the predicted squared frequency is (θ/L)² eᵀAᵢe. Four directions include both diagonals so the off-diagonal sign matters. Each file contains ten cells, two deterministic and eight new random draws. Each row gives phase, direction index (x,y,positive diagonal,negative diagonal), field, phase speed, signed relative speed error, gap in squared frequency and maximum eigenpair residual.

| Side and data | Maximum absolute relative speed error at θ=0.125 | At θ=1.5 | Mean maximum inter-field speed range at θ=0.125, random draws |
|---|---:|---:|---:|
| [12](wave-12.jsonl) | 4.86 × 10⁻⁵ | 0.007951 | 0.08616 |
| [24](wave-24.jsonl) | 1.66 × 10⁻⁵ | 0.002467 | 0.03795 |
| [48](wave-48.jsonl) | 5.17 × 10⁻⁶ | 0.000774 | 0.01629 |
| [96](wave-96.jsonl) | 1.38 × 10⁻⁶ | 0.000203 | 0.00706 |
| [192](wave-192.jsonl) | 3.26 × 10⁻⁷ | 0.000052 | 0.00490 |

The final column divides the range by the mean across fields, then maximizes over directions per sample. All 50 cells met the one-percent small-twist gate and had lower maximum error at the smaller endpoint. Across 1,800 wave solves, the maximum absolute eigenpair residual was below 2.59 × 10⁻⁹. Translation symmetry, dense comparison and the uniform dispersion check passed. The [reduction](reduce_wave.py) separates prediction error from actual differences between fields. At fixed phase, growing L increases wavelength but also changes the random medium. These tests are neither a time-dilation measurement nor a reconstruction of Lorentz invariance.

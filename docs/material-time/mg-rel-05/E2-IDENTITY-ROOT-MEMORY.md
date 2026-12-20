# Exact identity-kernel root memory for E2

## Recurrence and closed form

Let `x_t` be the expected D-edge share after `t` replacement events, `M_t=M_0+5t`, and let `a` be the T→D gate and `b` the D→T gate after inheritance rejection. Under the identity kernel, a uniformly selected parent edge has mean tag `x_t`, so inherited parent tags alone do not change the expected share. The one-event conditional expectation is

```text
x[t+1] = x[t] + 6(1-q)/(M0+5+5t) * [a(1-x[t]) - b*x[t]]
```

For `s=a+b>0`, the fixed point is `x*=a/s`, and the root-memory factor is

```text
P_t = Product(j=0..t-1) [1 - 6(1-q)s/(M0+5+5j)]
x_t(root) = x* + (root-x*) P_t
Delta_t = (x_t(root=1)-x_t(root=0)) = P_t
```

Put `alpha=(M0+5)/5` and `lambda=(6/5)(1-q)s`. When `alpha-lambda>0`, the exact product also has the gamma form `Gamma(t+alpha-lambda) Gamma(alpha) / [Gamma(alpha-lambda) Gamma(t+alpha)]`, so `P_t ~ C t^-lambda`, with `C=Gamma(alpha)/Gamma(alpha-lambda)`. The finite product, not the asymptotic approximation, is used in the tables below.

If `q=1`, then the recurrence is `x[t+1]=x[t]`: every composition is a fixed point, `P_t=1`, and both root compositions remain unchanged. If `a+b=0`, there is no innovation and root compositions are absorbing for any `q`; the innovation fixed point is undefined. For `a=0,b>0`, the D-free state is absorbing (`x*=0`). For `b=0,a>0`, the all-D state is absorbing (`x*=1`). These are exact boundary cases, not fits.

## Deterministic generation values

The predictions below use the single-edge seed (`M0=1`), with `t=(6^g-1)/5` and `M=6^g`. The two historical settings use `a=b=epsilon`; the asymmetric E2 grid keeps `a+b=.50` and varies `a/(a+b)` over `.10,.25,.50,.75,.90`, plus no innovation and the two one-sided gates.

| Profile | q | a | b | lambda | Fixed point | g | events | x(root 0) | x(root 1) | root gap |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| historical_q050_eps025 | 0.50 | 0.250 | 0.250 | 0.300 | 0.50000000 | 3 | 43 | 0.36152652 | 0.63847348 | 0.27694697 |
| historical_q050_eps025 | 0.50 | 0.250 | 0.250 | 0.300 | 0.50000000 | 4 | 259 | 0.41894136 | 0.58105864 | 0.16211727 |
| historical_q050_eps025 | 0.50 | 0.250 | 0.250 | 0.300 | 0.50000000 | 5 | 1555 | 0.45263032 | 0.54736968 | 0.09473937 |
| historical_q050_eps025 | 0.50 | 0.250 | 0.250 | 0.300 | 0.50000000 | 6 | 9331 | 0.47232552 | 0.52767448 | 0.05534897 |
| historical_q050_eps025 | 0.50 | 0.250 | 0.250 | 0.300 | 0.50000000 | 7 | 55987 | 0.48383267 | 0.51616733 | 0.03233465 |
| historical_q075_eps010 | 0.75 | 0.100 | 0.100 | 0.060 | 0.50000000 | 3 | 43 | 0.10914822 | 0.89085178 | 0.78170356 |
| historical_q075_eps010 | 0.75 | 0.100 | 0.100 | 0.060 | 0.50000000 | 4 | 259 | 0.14879691 | 0.85120309 | 0.70240618 |
| historical_q075_eps010 | 0.75 | 0.100 | 0.100 | 0.060 | 0.50000000 | 5 | 1555 | 0.18456593 | 0.81543407 | 0.63086814 |
| historical_q075_eps010 | 0.75 | 0.100 | 0.100 | 0.060 | 0.50000000 | 6 | 9331 | 0.21671336 | 0.78328664 | 0.56657328 |
| historical_q075_eps010 | 0.75 | 0.100 | 0.100 | 0.060 | 0.50000000 | 7 | 55987 | 0.24558770 | 0.75441230 | 0.50882460 |
| e2_no_innovation | 0.50 | 0.000 | 0.000 | 0.000 | — | 3 | 43 | 0.00000000 | 1.00000000 | 1.00000000 |
| e2_no_innovation | 0.50 | 0.000 | 0.000 | 0.000 | — | 4 | 259 | 0.00000000 | 1.00000000 | 1.00000000 |
| e2_no_innovation | 0.50 | 0.000 | 0.000 | 0.000 | — | 5 | 1555 | 0.00000000 | 1.00000000 | 1.00000000 |
| e2_no_innovation | 0.50 | 0.000 | 0.000 | 0.000 | — | 6 | 9331 | 0.00000000 | 1.00000000 | 1.00000000 |
| e2_no_innovation | 0.50 | 0.000 | 0.000 | 0.000 | — | 7 | 55987 | 0.00000000 | 1.00000000 | 1.00000000 |
| e2_ratio_a05_b45 | 0.50 | 0.050 | 0.450 | 0.300 | 0.10000000 | 3 | 43 | 0.07230530 | 0.34925227 | 0.27694697 |
| e2_ratio_a05_b45 | 0.50 | 0.050 | 0.450 | 0.300 | 0.10000000 | 4 | 259 | 0.08378827 | 0.24590554 | 0.16211727 |
| e2_ratio_a05_b45 | 0.50 | 0.050 | 0.450 | 0.300 | 0.10000000 | 5 | 1555 | 0.09052606 | 0.18526543 | 0.09473937 |
| e2_ratio_a05_b45 | 0.50 | 0.050 | 0.450 | 0.300 | 0.10000000 | 6 | 9331 | 0.09446510 | 0.14981407 | 0.05534897 |
| e2_ratio_a05_b45 | 0.50 | 0.050 | 0.450 | 0.300 | 0.10000000 | 7 | 55987 | 0.09676653 | 0.12910119 | 0.03233465 |
| e2_ratio_a125_b375 | 0.50 | 0.125 | 0.375 | 0.300 | 0.25000000 | 3 | 43 | 0.18076326 | 0.45771023 | 0.27694697 |
| e2_ratio_a125_b375 | 0.50 | 0.125 | 0.375 | 0.300 | 0.25000000 | 4 | 259 | 0.20947068 | 0.37158795 | 0.16211727 |
| e2_ratio_a125_b375 | 0.50 | 0.125 | 0.375 | 0.300 | 0.25000000 | 5 | 1555 | 0.22631516 | 0.32105452 | 0.09473937 |
| e2_ratio_a125_b375 | 0.50 | 0.125 | 0.375 | 0.300 | 0.25000000 | 6 | 9331 | 0.23616276 | 0.29151173 | 0.05534897 |
| e2_ratio_a125_b375 | 0.50 | 0.125 | 0.375 | 0.300 | 0.25000000 | 7 | 55987 | 0.24191634 | 0.27425099 | 0.03233465 |
| e2_ratio_a25_b25 | 0.50 | 0.250 | 0.250 | 0.300 | 0.50000000 | 3 | 43 | 0.36152652 | 0.63847348 | 0.27694697 |
| e2_ratio_a25_b25 | 0.50 | 0.250 | 0.250 | 0.300 | 0.50000000 | 4 | 259 | 0.41894136 | 0.58105864 | 0.16211727 |
| e2_ratio_a25_b25 | 0.50 | 0.250 | 0.250 | 0.300 | 0.50000000 | 5 | 1555 | 0.45263032 | 0.54736968 | 0.09473937 |
| e2_ratio_a25_b25 | 0.50 | 0.250 | 0.250 | 0.300 | 0.50000000 | 6 | 9331 | 0.47232552 | 0.52767448 | 0.05534897 |
| e2_ratio_a25_b25 | 0.50 | 0.250 | 0.250 | 0.300 | 0.50000000 | 7 | 55987 | 0.48383267 | 0.51616733 | 0.03233465 |
| e2_ratio_a375_b125 | 0.50 | 0.375 | 0.125 | 0.300 | 0.75000000 | 3 | 43 | 0.54228977 | 0.81923674 | 0.27694697 |
| e2_ratio_a375_b125 | 0.50 | 0.375 | 0.125 | 0.300 | 0.75000000 | 4 | 259 | 0.62841205 | 0.79052932 | 0.16211727 |
| e2_ratio_a375_b125 | 0.50 | 0.375 | 0.125 | 0.300 | 0.75000000 | 5 | 1555 | 0.67894548 | 0.77368484 | 0.09473937 |
| e2_ratio_a375_b125 | 0.50 | 0.375 | 0.125 | 0.300 | 0.75000000 | 6 | 9331 | 0.70848827 | 0.76383724 | 0.05534897 |
| e2_ratio_a375_b125 | 0.50 | 0.375 | 0.125 | 0.300 | 0.75000000 | 7 | 55987 | 0.72574901 | 0.75808366 | 0.03233465 |
| e2_ratio_a45_b05 | 0.50 | 0.450 | 0.050 | 0.300 | 0.90000000 | 3 | 43 | 0.65074773 | 0.92769470 | 0.27694697 |
| e2_ratio_a45_b05 | 0.50 | 0.450 | 0.050 | 0.300 | 0.90000000 | 4 | 259 | 0.75409446 | 0.91621173 | 0.16211727 |
| e2_ratio_a45_b05 | 0.50 | 0.450 | 0.050 | 0.300 | 0.90000000 | 5 | 1555 | 0.81473457 | 0.90947394 | 0.09473937 |
| e2_ratio_a45_b05 | 0.50 | 0.450 | 0.050 | 0.300 | 0.90000000 | 6 | 9331 | 0.85018593 | 0.90553490 | 0.05534897 |
| e2_ratio_a45_b05 | 0.50 | 0.450 | 0.050 | 0.300 | 0.90000000 | 7 | 55987 | 0.87089881 | 0.90323347 | 0.03233465 |
| e2_one_sided_a00_b50 | 0.50 | 0.000 | 0.500 | 0.300 | 0.00000000 | 3 | 43 | 0.00000000 | 0.27694697 | 0.27694697 |
| e2_one_sided_a00_b50 | 0.50 | 0.000 | 0.500 | 0.300 | 0.00000000 | 4 | 259 | 0.00000000 | 0.16211727 | 0.16211727 |
| e2_one_sided_a00_b50 | 0.50 | 0.000 | 0.500 | 0.300 | 0.00000000 | 5 | 1555 | 0.00000000 | 0.09473937 | 0.09473937 |
| e2_one_sided_a00_b50 | 0.50 | 0.000 | 0.500 | 0.300 | 0.00000000 | 6 | 9331 | 0.00000000 | 0.05534897 | 0.05534897 |
| e2_one_sided_a00_b50 | 0.50 | 0.000 | 0.500 | 0.300 | 0.00000000 | 7 | 55987 | 0.00000000 | 0.03233465 | 0.03233465 |
| e2_one_sided_a50_b00 | 0.50 | 0.500 | 0.000 | 0.300 | 1.00000000 | 3 | 43 | 0.72305303 | 1.00000000 | 0.27694697 |
| e2_one_sided_a50_b00 | 0.50 | 0.500 | 0.000 | 0.300 | 1.00000000 | 4 | 259 | 0.83788273 | 1.00000000 | 0.16211727 |
| e2_one_sided_a50_b00 | 0.50 | 0.500 | 0.000 | 0.300 | 1.00000000 | 5 | 1555 | 0.90526063 | 1.00000000 | 0.09473937 |
| e2_one_sided_a50_b00 | 0.50 | 0.500 | 0.000 | 0.300 | 1.00000000 | 6 | 9331 | 0.94465103 | 1.00000000 | 0.05534897 |
| e2_one_sided_a50_b00 | 0.50 | 0.500 | 0.000 | 0.300 | 1.00000000 | 7 | 55987 | 0.96766535 | 1.00000000 | 0.03233465 |

At fixed `q=.50` and `a+b=.50`, all seven positive-innovation profiles share the same root gap at each generation; asymmetry changes the fixed point and the two branch compositions, not the gap product. The `.50/.50` profile is repeated as the historical q=.50, epsilon=.25 setting. The q=.75, epsilon=.10 setting has `a+b=.20` and asymptotic exponent `lambda=.06`, versus `lambda=.30` for q=.50 and sum=.50.

## Relation to topology-dependent drift

This is the topology-free identity expectation only. For a graph state with active D share `x`, candidate directional interface masses `u,v`, and `M` edges, the conditional innovation increment is `6(1-q)/(M+5) * [a(1-x)-b*x]`. The extra candidate copy increment is `6(1-q)/(M+5) * [(1-a)u-(1-b)v]`; it separates into normalized copy and asymmetric copy gate. Thus an observed trajectory’s departure from the identity prediction can be assigned to topology-dependent copy terms only after retaining the realized-minus-conditional residual and checking its numerical closure. The independent graph-state controls `K+`, `K−`, and `K0` have `delta` respectively `+.25*delta_candidate`, `-.25*delta_candidate`, and `0` at equal `.25` mean off-diagonal probability. This note does not evaluate any fresh stochastic arm.

## Scope and reproducibility

These are exact deterministic expectations, not estimates from histories and not evidence for a transition. The g3–g7 finite window has 43 through 55,987 events; a power-law asymptote should not replace finite products in that range without checking the correction factor. No pilot E2 values were read. The JSON is generated by `identity_root_memory.py`; it also checks absorbing cases and asymmetry invariance of the root-gap product.

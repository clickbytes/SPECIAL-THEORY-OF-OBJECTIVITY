# N02 production-size independent gap and index check

20 December 2026. After D01-R2 protocol freeze, before N02 numerical
readout. Reuse exactly the eight native family50 h201 root/g6/g7/base/10
snapshots selected for D01-R2. No new history, no E6 production result
read or changed, no sealed data. The previous known g5 synthetic
grounded inverse and archived v3 near-pole regressions are development
inputs. The N02 count check is a new sparse numerical diagnostic.

Use the independent signed-incidence normalized operator and grounded
Moore-Penrose inverse from N01, with its previously fixed two anchors,
two negative shifts, independent starts, null and residual gates and
relative agreement 1e-7. The operator is sparse; no dense NxN allocation
for n>256. Record all withheld/failed outcomes. The scalar estimate
alone does not establish a gap index.

Separately count generalized negative levels of A(t)=BBᵀ−tD by sparse
LU in symmetric mode, with no numerical row-pivoting threshold,
equilibration off, and two independent orderings MMD_AT_PLUS_A and
MMD_ATA. Require identical row and column permutations (congruence),
finite pivots, smallest absolute pivot / largest original entry >=1e-10,
largest absolute pivot / largest original entry <=1e8, relative
Frobenius discrepancy ||U−diag(U) Lᵀ||/||U|| <=1e-10 and maximum
relative backward factor action discrepancy <=1e-10 over three seeded
standard normal test vectors (namespace 0x4e30324e). Verify action
with the actual permutations. If any gate fails, hold that count.
Under exact arithmetic the pivot signs give inertia. The numerical
guards and random action checks are sensitivity checks, not rigorous
eigenvalue-index certificates or worst-case error bounds.

Before using the sparse counts on large graphs, exercise exact rational
inertia on K2, path17, cycle24, star32, barbell24 and single D patch
(n=6); thresholds 0,.1,.5,1,1.5,2 and 1±1e-8 times their first
positive level. The two archived D near-pole binary thresholds are
included explicitly. Any accepted wrong or singular count withholds
all large count claims; held small queries are recorded and not
forced into a sign.

For a resolved scalar estimate λ test symmetric relative brackets
λ(1±w), w=1e-4,1e-3,1e-2 in that order. A bracket passes only if
both orderings give lower negative count one, upper negative count
at least two and all numerical conditions pass. Record failed trials,
retain the narrowest predeclared successful bracket, stop checking
wider brackets. The bracket is a numerical bound for the first
positive level under the count diagnostics. Close-level separation
inside a bracket and accumulated sparse factorization error remain
unresolved. Candidate λ agreement to 1e-7 and a wider numerical
index bracket are distinct evidence; no exact lower-level exclusion
claim follows.

One process, nice 10, one BLAS thread, 3 GiB VM, >=7 GiB MemAvailable,
four logical CPU headroom, >=15 GiB available disk. Timeout per
fixture 240 seconds; no retry with looser numerical gates. Sequential
g6 then g7; use resource admissions and stop by 23:10 CET with any
pending results retained. Record times, RSS, factor fill and accepted
ordering details. No attempt at g8 or production release.

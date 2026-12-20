# REC04 · Local rewiring versus long shortcuts

2026-12-20. Exploratory, separate from the [MG5 release](../PROTOCOL.md).
The [REC03 gap ratio](../RECOVERY-REPORT.md) could reflect shortcuts
already present in the new edge arrangement. Test whether the geometric
mean gap is higher with long links than with strictly short replacements
at the same degree sequence and same count of replacements.

## Design

Use [REC01 growth](../recovery01/PROTOCOL.md) with a new seed namespace
0x52564334, h=1..32 and two coupled roots per history. Same candidate TD,
q=.50, a=b=.25, common slot and innovation draws. No pilot, confirmation
or blind inputs. At g3 fork control, local, far and corresponding
local_passive and far_passive. Construct 11 accepted two-switches per
shock, using 22 distinct original slots, four distinct endpoints within
each switch, simple connected intermediate graphs, degree preservation
and unchanged tags by slot. Neither inserted edge may be an original edge.
Use fixed random priorities over candidate slot pairs. Test both inserted
edge lengths against shortest paths in the **unmodified** g3 graph.
Local lengths 2–4 hops, far lengths at least 10 hops. Do not mix intermediate
lengths into either arm. No rejection based on measured spectra. Retain
infeasible histories explicitly and block the primary analysis on any
incomplete pair. No substitution or threshold changes.

Control births replayed at common slots define both passive arms.
Evaluate g3 immediately, g4 and g5 after growth. Keep all outcomes,
including the exact switch list, original graph distances, counts and
verified normalized spectral gaps. Endpoints selected by the two rules
can differ in age, edge roles and location. The contrast estimates the
effect of the two intervention procedures, not length alone.

## Primary family

Five g5 log-gap contrasts in this order, numerator first. Use the same
two-shift checks as [Engine 08](../engine08/README.md).

1. far / local (predicted above one)
2. far / control (predicted above one)
3. local / control (two-sided)
4. far / far_passive (two-sided)
5. local / local_passive (two-sided)

Within history average log differences across roots, then across 32
independent histories. Exponentiate estimates and interval bounds.
Use 20,000 shared whole-history percentile bootstrap resamples with
default_rng(202612206), central 99% intervals (Bonferroni 95% family).
Use two-sided Monte Carlo sign flips on the same history blocks with
default_rng(202612207), 100,000 sign rows of 32 entries, plus-one p and
Holm across five contrasts. Include ties at absolute tolerance 1e-14.
Assume sign symmetry under the null. Report both roots, each history,
raw and adjusted p. Flag a shift only if the interval excludes one
and adjusted p <= .05. A long-link enhancement requires the first
two contrasts to pass in the predicted direction. A local effect requires
the third contrast to pass. The last two test added feedback after the
intervention. Failure to detect it does not demonstrate equivalence.

Report g3/g4 ratios, g5 F64 differences, inserted distances and passive
far/local descriptively. Preserve zero effects. No conclusions on a
phase transition, asymptotic universality or physical units.

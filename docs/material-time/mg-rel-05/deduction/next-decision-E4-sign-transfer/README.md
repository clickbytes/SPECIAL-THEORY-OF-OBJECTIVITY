# Independent E4 sign transfer — local ordering can increase or reduce bridge traps

**MG5-E4-DEV-20261221-01. Independent targeted finite-range directional replication.** All 32 fresh paired g6 histories show the selected negative ordering benefit at q=0 ε=1 and positive benefit at q=.30 ε=.10 and the fixed q=.50 ε=.25 reference. The chronological first eight histories preserve all three directions at g7. This establishes a concrete counterexample to an always-positive local sequence benefit under the tested passive matched conditions. It does not establish a universal sign law, phase boundary, or unique parity mechanism.

The [complete E4 pilot](../next-decision-E4-joint-null/FULL-READOUT.md) originally selected the strongest negative and positive cells on the same 8-history grid. The [targeted protocol](PROTOCOL.md) was frozen at 2701acd21d (chronological report path clarification 0a29b7bd98) before fresh outcomes. New namespace 0x45345447, 32 independent history blocks, both roots, both exact candidate/shuffle arms, shared growth streams across cells and roots. The original E4-R01 refinement points remain unchanged and family51/52 unopened. The independent memory lane owns identity exchangeability and age controls with separate streams.

## Independent g6 direction results

F64 benefit means F64(shuffle)−F64(candidate) after the native 10% degree-preserving disturbance. A negative value means candidate sequence ordering had more vertices in small bridge traps. The whole history with both roots is the independent unit. The primary three contrasts have exact directional sign tests with Holm correction and Bonferroni two-sided t intervals at family alpha=.05. T intervals assume sufficient distribution regularity at n=32; sign tests address direction probability and are separate from mean intervals. All three are independently registered directions, not selected from these new results.

| q | ε | Paired mean benefit | Bonferroni mean interval | Expected-direction blocks |
|---:|---:|---:|---|---:|
| 0 | 1 | −.065139 | [−.066482, −.063797] | 32/32 |
| .30 | .10 | +.142839 | [.136378, .149300] | 32/32 |
| .50 | .25 | +.126174 | [.123483, .128866] | 32/32 |

Each one-sided exact sign p is 2.3283e−10, Holm-adjusted 6.9849e−10. The shared-history descriptive max-deviation percentile readout agrees on directions independently of the t summaries. All 32 attempted histories completed; no technical failure or missing pair after the mechanical serialization correction.

Root-specific g6 disturbed means (T, D) are (−.064306,−.065973), (+.125563,+.160115), and (+.118342,+.134007) respectively. The .30/.10 root asymmetry of about .03455 in the benefit remains visible and is retained as a descriptive secondary outcome. It is not a prespecified equivalence or root-symmetry test. The negative cell persists before perturbation as well, so the result does not rely exclusively on the disturbance.

## Fixed chronological g7 subset

The g6 index and all results were committed at 5dcc4a3937 before generating the fixed first eight g7 continuations. Every extended candidate and shuffle prefix matches its stored g6 graph and sequence hashes. There was no selection based on g6 benefits.

| q | ε | g7 paired mean | Secondary Bonferroni t interval | Expected-direction blocks |
|---:|---:|---:|---|---:|
| 0 | 1 | −.064930 | [−.067262, −.062598] | 8/8 |
| .30 | .10 | +.153229 | [.142550, .163908] | 8/8 |
| .50 | .25 | +.127864 | [.126378, .129351] | 8/8 |

The same eight histories' g7 minus g6 mean changes are +.000575, +.011120 and −.000175. G7 is a nested-size diagnostic using the fixed first eight, not another independent confirmation sample. Both signs remain in this finite range.

## Evidence and controls

The [independent iterative C++ bridge mask](mask.cpp) matches native Python CSR low-link masks exactly on the fixed selected h1,16,32 g6 and h1,8 g7 graphs (120 full mask comparisons). Path, cycle, star and native TrackedGraph branch-by-branch small growth controls passed. All 960 graph masks, including base/disturbed pairs, are retained by digest along with edge hashes, degree-preservation checks and disturbance fractions. [Audit](audit.json) independently decodes every packed birth sequence, verifies hashes and block count equality, complementarity of the deterministic flip endpoint, g7 exact sequence prefixes, and stored mask/admission receipts. The 32 and 8 full [g6](g6/) and [g7](g7/) history records are the raw evidence.

At q=0 ε=1 every parent flips, so candidate is exactly identity for the same draws. Births follow deterministic depth parity along a random genealogy. Exact block-matched shuffle changes order while preserving block counts. A negative ordering effect is replicated here, but parity alone need not force a negative sign for every graph. The separate memory study tests parity/age and the f=.5 exchangeable identity law; no geometric mechanism is proved from this sign result. Candidate/shuffle active composition need not coincide even with matched cumulative birth counts, so the intervention's precise conditioning remains the block-count constraint and shared physical slots.

The first invocation failed before any history checkpoint because NumPy uint8 tag count accumulation overflowed and JSON serialization rejected the scalar. [Mechanical correction](SERIALIZATION-CORRECTION.md), commit 4d5549aff1, uses count_nonzero and preserves the empty failed report. The mask, F64 estimator, seed, selection, perturbation and statistical rule did not change; the original first history and all fixed starts were rerun. G6 took 98.9 seconds and g7 took 3m30.5s, one BLAS thread, 3 GiB VM, nice 10. Run `bash replay.sh` here to check manifests and regenerate all chronological raw records, both reports and the independent sequence audit in a temporary directory. No production queue write or release promotion follows.

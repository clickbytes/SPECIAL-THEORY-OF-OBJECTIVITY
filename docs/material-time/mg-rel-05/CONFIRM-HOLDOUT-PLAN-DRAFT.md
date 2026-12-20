# Future family proposal planner

`confirm_holdout_plan.py` is an analysis-only proposal generator. It does not
read pilot result files or the frozen task ledger. It accepts a frozen power
decision, frozen E4 densification point list and SHA-256 references to those
inputs. It checks the current protocol hash and refuses to build if sample
sizes or decisions are not frozen.

The returned object contains separate in-memory family 51 and family 52
proposals. Each has its own canonical task-row hash, task IDs and a
`NOT_MATERIALIZED` manifest proposal. The module has no file-writing API and
never creates JSONL ledgers, a release manifest, task output or scheduler
state.

## Fixed task coverage

Family 51 is confirmatory. It contains the E1 growth arms, fixed g6/g7 depth
cells and pure T/D references; E2's full asymmetric gate set and matched
shuffle arms; E3's plus/minus/zero and both matched-control arms; E4 at all
passed densification points plus the fixed interior and boundary controls;
and E5 training grammars A/B across every fixed schedule, initial graph, root
and branch. The E5 probe rows carry the E5/E6/E7 experiment labels, matching
the established scheduler task shape.

Family 52 is a separate holdout proposal. It repeats the fresh independent TD
E1 baseline (candidate, balanced, identity, matched shuffle, pure T and pure
D), including fixed g6/g7 E1 depth cells; it also repeats all fixed E2/E3
controls and the E4 densified/fixed points. Only its E5 transfer arm is grammar
C, across every fixed schedule, initial graph, root and branch. E5/E6/E7 probe
rows are included. Family 51 E5 training arms use grammars A/B. The generator
rejects A/B within family 52 and C in family 51; it permits TD for family 52
E1–E4.

Family 51 and 52 history ranges remain 301–399 and 401–499. If n exceeds 99,
the planner requires an approved, hash-pinned new namespace addendum. Since
the frozen `Task` schema currently accepts only families 50/51/52, an accepted
addendum returns `BLOCKED_NAMESPACE_SCHEMA_EXTENSION` with no task IDs until a
separately versioned schema and sealed release implementation are prepared.

For held-out size checks, family 52 includes E1–E5 g8/g9 extension proposal
rows with `metrics="growth"` and `include_cheap=false`. Family 51 also carries
the E5 A/B g8/g9 extensions. These rows have a
distinct `growth_extension` proposal kind and are not directly runnable by
the frozen campaign schema. They cannot imply cheap metrics, depth results or
probe outputs exist at g8/g9. A future release must explicitly implement and
review that extension contract. E4 family 52 also asks for g6/g7 growth; E1
and E5 retain their fixed measured cells through g7.

The family manifests are only proposed in memory. A later sealed release
implementation must independently verify sample-size and densification
artifacts, freeze predictions, analysis/runtime hashes and source inputs,
create separate release manifests, and pass independent review before any
real ledger or execution is allowed.

The E1 growth readout's exploratory 83-contrast family is not the future
confirmatory family. Its bootstrap critical value is retained only with that
readout; future power must use the protocol's fixed primary contrast families
and declared target effects.

## Synthetic validation

The test helper marks inputs `synthetic_test_only=True`. It preserves a toy
planned n of 32 but builds only history 301 and history 401, and marks the
result `SYNTHETIC_TEST_ONLY`. These IDs are structural fixtures only and have
not been materialized or run. Tests check canonical IDs, family separation,
family 52 TD baselines and controls, C-only E5 transfer, dependencies, E4
control inclusion, explicit growth-only g8/g9 extensions, frozen-input checks
and n>99 namespace-addendum behavior.

Command:

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 \
python -m pytest -q docs/material-time/mg-rel-05/tests/test_confirm_holdout_plan.py
```

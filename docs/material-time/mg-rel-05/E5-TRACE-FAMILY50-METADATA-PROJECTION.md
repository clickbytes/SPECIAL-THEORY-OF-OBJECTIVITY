# E5 family50 trace manifest metadata projection

**Metadata only. No state/outcome, graph/probe, family51, or family52 artifact was opened. No trace job was run and no manifest was released.** Counts below are task-ledger rows, not successful/completed outputs.

The frozen release is `MG5-PILOT-20261220-01`. Both task-ledger files match the SHA-256 values recorded in `PILOT-RELEASE.json`. Filtering only family50 task lines, then selecting E5 probe rows with training task grammar labels `TD` or `B`, `kernel=candidate`, and `tag=base`, gives:

| Ledger | Rows | Schedule × initial graph | Generations |
| --- | ---: | --- | --- |
| `tasks.jsonl` | 160 | uniform edge × single edge: 160 | g3–g7, 32 per generation |
| `tasks-addendum.jsonl` | 800 | five non-baseline schedule/initial cells, 160 each | g3–g7, 160 per generation |
| **Current release total** | **960** | six cells × 160 | g3–g7 |

Each 160-row cell is `2` training task labels × `8` histories (201–208) × `2` roots × `5` released generations. Base tags and candidate kernel are counted. The addendum cells are uniform edge with path-2 or triangle starts, and synchronous generation with single-edge, path-2, or triangle starts. The task ledger omits baseline schedule and initial-graph fields; their defaults are uniform edge and single edge.

There are no g8 or g9 E5 trace task rows in either frozen family50 ledger. The narrow historical core cell would add 32 rows at each of g8 and g9 if later proposed. Extending all six schedule/initial cells would add 192 rows at each generation. Those are future proposal counts, not present tasks.

## Scope and protocol label

The E5 protocol and `models.json` name training grammars A and B, while the family50 ledger stores `TD` and `B`. The alias is verified by genealogy: `models.json` A and the legacy `mechanisms.mg4.run.GADGETS['T'][0]` have the same T/D edge lists, and `campaign.py` routes ledger label `TD` through `m.TD`. The projection records this as `TD → A`; the alias itself is not a task-row field.

The current narrow core is exactly 160 rows through g7. The earlier 192-row projection through g8 is superseded; no g8/g9 expectation is frozen. The other five schedule/initial cells contribute 800 rows, for 960 across all six cells, but remain outside the current narrow proposal. This projection does not authorize or release a real manifest.

## Provenance and reproduction

The projection script verifies the two ledger hashes against the release metadata and uses `rg` to parse only lines whose task family is 50. It does not open state directories or scientific outputs.

```bash
python docs/material-time/mg-rel-05/e5_trace_manifest_metadata_projection.py
```

Release ID: `MG5-PILOT-20261220-01`
Projection script SHA-256: `002b37b4aa816532bb95fd2c72c16711c8da86cce4d4a0bc86d39b2f86e29cee`
Projection JSON SHA-256: `d315a83fd1153f10eb87c086a9f9bc53e6a2f9145b5a160e7e390df61e3a88dd`

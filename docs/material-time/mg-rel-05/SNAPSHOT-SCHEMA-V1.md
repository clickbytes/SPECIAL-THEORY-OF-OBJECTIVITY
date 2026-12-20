# MG-REL-05 graph snapshot metadata v1

Native graph JSON/NPZ files retain their existing formats and hashes. For each native `g{generation}-base` or `g{generation}-10` snapshot, the optional metadata sidecar is `<stem>.meta-v1.json` with aligned payload `<stem>.meta-v1.npz`.

The NPZ stores `edges[M,2]`, `tags[M]`, `edge_birth[M]`, `vertex_birth[n]`, `vertex_tags[n]`, `events[t]`, `event_edges[t]`, `event_ages[t]`, `event_parent_tags[t]`, and `event_parent_edges[t,2]`. Graph arrays use the exact native NPZ edge order. `event_parent_edges` preserves each selected parent edge tuple as it appeared in the generator at that event; it is the stable ancestry reference. `event_edges` is an auxiliary index in the event's frozen list for synchronous schedule or current list for uniform-edge schedule. The history is cumulative from the initial graph through the checkpoint.

The JSON sidecar records `schema=mgrel05.graph-snapshot`, `schema_version=1`, task ID and serialized task, generation, event index, n, M, native graph hash, native NPZ hash, metadata NPZ hash, individual array hashes, aggregate event history hash, schedule and initial graph. Baseline task serialization and key are unchanged; nonbaseline variants use `-sched-<schedule>-init-<initial_graph>`.

Base snapshots have `metadata_status=COMPLETE`. For 10% rewires, the native rewired graph remains usable for graph probes, but edge tags and genealogy are not transferred because the degree-preserving switch process does not return a verifiable edge ancestry map. Its sidecar has `metadata_status=BLOCKED_TRANSFER`, references the base native snapshot hash, and has no aligned payload; callers must retain this status rather than infer ancestry.

Initial graph sizes are single edge `(n0,M0)=(2,1)`, path of length two `(3,2)`, and triangle `(3,3)`. Replacement count at generation g is `M0*(6^g-1)/5`, with `n=n0+4t` and `M=M0+5t`. `synchronous_generation` freezes the graph, decides one child tag for every starting edge from the frozen tags/neighbors/degrees, then applies each replacement once. `uniform_edge` selects one current edge per event. Asynchronous drift accounting is unavailable for synchronous decisions.

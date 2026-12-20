# E7 event-level growth synthetic fixture

**Scope.** Added a separate, small synthetic test utility. It does not import the deployed propagation runtime, read campaign files, or change pinned code. The graph starts as a three-vertex path; two ordered events append a vertex at its endpoint. The fixture uses a source impulse and nine second-order wave updates.

## Explicit clocks and transfer

Each event carries three distinct coordinates: a monotonically increasing `growth_index` label, a `probe_time` metadata label, and an `apply_step` at which the graph topology changes during integration. The reported `integrator_time` is `apply_step * dt`. In the fixture these pairs are growth indices 41/73, probe times 0.30/0.70, and update steps 2/5 at integrator times 0.2/0.5. The probe label does not control wave integration.

At birth, a new vertex receives zero field and zero velocity; existing vertex states are unchanged. Under the fixture’s declared unweighted vertex convention this preserves `sum(u)` (“heat sum”) and `sum(v)` at each topology event. The physical wave energy diagnostic is `E = 1/2 ||v||² + κ/2 uᵀLu`, with `v = (u_k-u_{k-1})/dt`. Since changing the graph changes `L`, the before/after energy difference is recorded as topology work. No energy conservation across graph changes is claimed.

The front diagnostic reports a threshold-defined radius and below-threshold squared-amplitude fraction. Separately, a strict nearest-neighbor cone check measures squared-amplitude outside the maximum graph distance reachable in the number of integration steps. In this fixture, the threshold tail is nonzero while outside-cone mass is zero. This distinguishes weak local tails from propagation beyond the discrete update cone.

## Verification

```bash
pytest -q docs/material-time/mg-rel-05/tests/test_e7_event_growth_synthetic.py
```

Result: **4 passed**. Tests check event ordering and clock separation, mass/momentum-preserving transfer, explicit topology work, distinct tail and locality diagnostics, append-only parent validation, and rejection of reversed event order.

## Limits and cost

- This is a declared synthetic transfer rule, not evidence that the campaign generator uses zero-state births or preserves this unweighted mass. A native event-level state-transfer contract is still required.
- There is no adaptive step control, heterogeneous vertex mass, source ensemble, physical length calibration, ancestry distance, long-time stability study, or direct campaign tolerance validation.
- This fixture uses a dense Laplacian for a tiny graph, with approximately `O(V²)` storage/matvec per wave step. A sparse production implementation would cost `O(T(V+E))` for `T` integration steps, plus `O(V+E)` per graph search. Persisting every field is `O(TV)` memory/storage; streaming summary diagnostics can reduce that but would need separate parity tests.
- The nine-step run and two events only verify code paths. Its energy work values and front behavior are not scientific estimates.

## Hashes

- `e7_event_growth_synthetic.py`: `2d17c371887ce9ed57ccb6374853a36844adfef67339e2fcda1e98dfa89f2afb`
- `tests/test_e7_event_growth_synthetic.py`: `a4c35aea4ae9b30fb532cb4835084785779fc29016298d254fa531409fb99b23`

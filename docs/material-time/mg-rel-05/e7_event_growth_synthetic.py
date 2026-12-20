"""Small synthetic event-level wave propagation on a growing graph.

No campaign files or native solver are used. New vertices enter at zero field
and zero velocity, preserving the unweighted heat sum and momentum. Graph
changes can alter wave energy; that jump is recorded as topology work.
"""
from __future__ import annotations

from collections import deque

import numpy as np


def _laplacian(n, edges):
    a = np.zeros((n, n), dtype=float)
    for u, v in edges:
        if u == v or min(u, v) < 0 or max(u, v) >= n:
            raise ValueError("invalid graph edge")
        a[u, v] = a[v, u] = 1.0
    return np.diag(a.sum(axis=1)) - a


def _distances(n, edges, source):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    d = [-1] * n
    d[source] = 0
    q = deque([source])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if d[v] < 0:
                d[v] = d[u] + 1
                q.append(v)
    return np.asarray(d, dtype=int)


def _energy(u, velocity, edges, kappa):
    L = _laplacian(len(u), edges)
    return float(0.5 * np.dot(velocity, velocity) + 0.5 * kappa * (u @ L @ u))


def simulate_event_growth(*, n0, edges0, initial_field, initial_velocity,
                          events, dt, steps, kappa, source=0, threshold=1e-7):
    """Integrate leapfrog while appending vertices at specified step boundaries.

    Each event has strictly increasing `growth_index`, `apply_step`, and an
    independent `probe_time` label. `apply_step` selects the integrator boundary
    at which topology changes; `probe_time` is recorded metadata, not used as
    an integration coordinate. Events add one vertex and one parent edge.
    """
    u0 = np.asarray(initial_field, dtype=float)
    v0 = np.asarray(initial_velocity, dtype=float)
    if u0.shape != (n0,) or v0.shape != (n0,) or not (0 <= source < n0):
        raise ValueError("initial states/source do not match n0")
    if dt <= 0 or steps < 1 or kappa <= 0:
        raise ValueError("dt, steps, and kappa must be positive")
    ordered = sorted(events, key=lambda e: e["apply_step"])
    if list(events) != ordered:
        raise ValueError("events must be supplied in apply-step order")
    if any(not (0 < e["apply_step"] < steps) for e in events):
        raise ValueError("event apply_step must be an interior integration boundary")
    if any(events[i]["growth_index"] >= events[i + 1]["growth_index"] for i in range(len(events) - 1)):
        raise ValueError("growth_index must increase strictly")
    if any(events[i]["probe_time"] >= events[i + 1]["probe_time"] for i in range(len(events) - 1)):
        raise ValueError("probe_time labels must increase strictly")

    edges = [tuple(e) for e in edges0]
    n = n0
    # First leapfrog step from displacement/velocity initial conditions.
    u_prev = u0.copy()
    u = u0 + dt * v0 - 0.5 * kappa * dt * dt * (_laplacian(n, edges) @ u0)
    states = [u0.copy(), u.copy()]
    event_rows = []
    by_step = {int(e["apply_step"]): e for e in events}
    for step in range(1, steps):
        if step in by_step:
            event = by_step[step]
            parent = int(event["parent"])
            if parent < 0 or parent >= n or int(event["new_vertex"]) != n:
                raise ValueError("events must append a new vertex to an existing parent")
            old_edges = list(edges)
            old_u, old_prev = u.copy(), u_prev.copy()
            v_before = (u - u_prev) / dt
            mass_before = float(u.sum())
            momentum_before = float(v_before.sum())
            energy_before = _energy(u, v_before, old_edges, kappa)
            # Conservative zero-state insertion: preserve sum(u) and sum(v).
            u_prev = np.append(u_prev, 0.0)
            u = np.append(u, 0.0)
            edges.append((parent, n))
            n += 1
            v_after = (u - u_prev) / dt
            energy_after = _energy(u, v_after, edges, kappa)
            event_rows.append({
                "event_order": len(event_rows), "growth_index": int(event["growth_index"]),
                "probe_time": float(event["probe_time"]), "apply_step": int(step),
                "integrator_time": float(step * dt), "new_vertex": n - 1, "parent": parent,
                "heat_sum_before": mass_before, "heat_sum_after": float(u.sum()),
                "momentum_sum_before": momentum_before, "momentum_sum_after": float(v_after.sum()),
                "wave_energy_before": energy_before, "wave_energy_after": energy_after,
                "topology_work": energy_after - energy_before,
                "transfer": "new vertex zero field and velocity; existing states unchanged"})

        u_next = 2.0 * u - u_prev - kappa * dt * dt * (_laplacian(n, edges) @ u)
        # A nearest-neighbor second-order update cannot create support outside
        # the previous two states plus one graph edge.
        u_prev, u = u, u_next
        states.append(u.copy())

    final_n = n
    padded = np.zeros((steps + 1, final_n), dtype=float)
    for i, state in enumerate(states):
        padded[i, :len(state)] = state
    final_edges = list(edges)
    dist = _distances(final_n, final_edges, source)
    fronts, tails, outside = [], [], []
    for step, field in enumerate(padded):
        active = np.abs(field) >= threshold
        fronts.append(None if not np.any(active) else int(np.max(dist[active])))
        energy_mass = field * field
        total = float(energy_mass.sum())
        tails.append(None if total == 0 else float(energy_mass[~active].sum() / total))
        unreachable = dist > step
        outside.append(0.0 if total == 0 else float(energy_mass[unreachable].sum() / total))
    locality = all((radius is None or radius <= step)
                   for step, radius in enumerate(fronts))
    return {
        "schema": "mgrel05.e7-event-growth-synthetic", "schema_version": 1,
        "scope": "small synthetic graph fixture only",
        "clock_definitions": {"growth_index": "event-order label", "probe_time": "independent event metadata label",
                              "integrator_step": "integer wave-update count", "integrator_time": "step * dt"},
        "parameters": {"n0": n0, "final_n": final_n, "dt": float(dt), "steps": steps,
                       "kappa": float(kappa), "threshold": float(threshold)},
        "events": event_rows,
        "mass_transfer": {"definition": "unweighted heat sum sum_v u_v", "preserved_at_each_event": all(
            np.isclose(e["heat_sum_before"], e["heat_sum_after"], rtol=0, atol=1e-13) for e in event_rows),
            "momentum_preserved_at_each_event": all(np.isclose(e["momentum_sum_before"], e["momentum_sum_after"], rtol=0, atol=1e-13) for e in event_rows)},
        "energy_accounting": {"definition": "E = 1/2 ||v||^2 + kappa/2 u^T L u with v=(u_k-u_{k-1})/dt",
                              "growth_work": "post-event minus pre-event energy under the changed topology",
                              "event_work_sum": float(sum(e["topology_work"] for e in event_rows))},
        "front_tail": {"threshold": float(threshold), "front_radius_by_step": fronts,
                       "subthreshold_squared_amplitude_fraction": tails,
                       "outside_reachable_cone_squared_amplitude_fraction": outside,
                       "continuous_front_is_threshold_defined": True},
        "strict_locality": {"nearest_neighbor_cone_respected": locality,
                            "max_outside_cone_fraction": float(max(outside, default=0.0)),
                            "meaning": "support cannot outrun one graph edge per integrator step; below-threshold tails remain separately reported"},
        "final_edges": [list(e) for e in final_edges],
        "fields": padded.tolist(),
    }


def synthetic_fixture():
    """Two ordered vertex-birth events on a path, with all clocks distinct."""
    result = simulate_event_growth(
        n0=3, edges0=[(0, 1), (1, 2)], initial_field=[1.0, 0.0, 0.0],
        initial_velocity=[0.0, 0.0, 0.0],
        events=[{"growth_index": 41, "probe_time": 0.30, "apply_step": 2,
                 "new_vertex": 3, "parent": 2},
                {"growth_index": 73, "probe_time": 0.70, "apply_step": 5,
                 "new_vertex": 4, "parent": 3}],
        dt=0.1, steps=9, kappa=0.2, source=0, threshold=0.1)
    assert result["mass_transfer"]["preserved_at_each_event"]
    assert result["mass_transfer"]["momentum_preserved_at_each_event"]
    assert result["strict_locality"]["nearest_neighbor_cone_respected"]
    assert result["strict_locality"]["max_outside_cone_fraction"] == 0.0
    assert max(result["front_tail"]["subthreshold_squared_amplitude_fraction"]) > 0.0
    assert [e["growth_index"] for e in result["events"]] == [41, 73]
    assert [e["apply_step"] for e in result["events"]] == [2, 5]
    assert [e["probe_time"] for e in result["events"]] == [0.3, 0.7]
    return result

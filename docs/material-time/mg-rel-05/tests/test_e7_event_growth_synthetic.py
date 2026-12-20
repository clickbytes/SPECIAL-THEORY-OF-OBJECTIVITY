"""Synthetic event-level growth propagation checks; no campaign inputs."""
from __future__ import annotations

import importlib.util
from pathlib import Path

import numpy as np
import pytest


MODULE_PATH = Path(__file__).resolve().parents[1] / "e7_event_growth_synthetic.py"
SPEC = importlib.util.spec_from_file_location("e7_event_growth_synthetic", MODULE_PATH)
e7 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(e7)


def _run(threshold=0.1):
    return e7.simulate_event_growth(
        n0=3, edges0=[(0, 1), (1, 2)], initial_field=[1.0, 0.0, 0.0],
        initial_velocity=[0.0, 0.0, 0.0],
        events=[{"growth_index": 41, "probe_time": 0.30, "apply_step": 2,
                 "new_vertex": 3, "parent": 2},
                {"growth_index": 73, "probe_time": 0.70, "apply_step": 5,
                 "new_vertex": 4, "parent": 3}],
        dt=0.1, steps=9, kappa=0.2, source=0, threshold=threshold)


def test_ordered_events_keep_three_clocks_distinct_and_preserve_heat_mass():
    result = _run()
    assert [e["growth_index"] for e in result["events"]] == [41, 73]
    assert [e["probe_time"] for e in result["events"]] == [0.3, 0.7]
    assert [e["apply_step"] for e in result["events"]] == [2, 5]
    assert [e["integrator_time"] for e in result["events"]] == [0.2, 0.5]
    assert result["mass_transfer"]["preserved_at_each_event"]
    assert result["mass_transfer"]["momentum_preserved_at_each_event"]
    assert result["parameters"]["final_n"] == 5


def test_event_energy_jumps_are_explicit_topology_work():
    result = _run()
    for event in result["events"]:
        assert np.isclose(event["topology_work"],
                          event["wave_energy_after"] - event["wave_energy_before"],
                          rtol=0, atol=1e-14)
    assert result["energy_accounting"]["growth_work"]


def test_local_update_cone_and_threshold_tail_are_separate_diagnostics():
    result = _run(threshold=0.1)
    assert result["strict_locality"]["nearest_neighbor_cone_respected"]
    assert result["strict_locality"]["max_outside_cone_fraction"] == 0.0
    tails = result["front_tail"]["subthreshold_squared_amplitude_fraction"]
    assert max(tails) > 0.0
    assert result["front_tail"]["continuous_front_is_threshold_defined"]


def test_event_order_and_append_only_parent_are_validated():
    base = _run()
    # Reversed event clocks are rejected, rather than silently reordered.
    with pytest.raises(ValueError, match="apply-step order"):
        e7.simulate_event_growth(
            n0=3, edges0=[(0, 1), (1, 2)], initial_field=[1., 0., 0.],
            initial_velocity=[0., 0., 0.],
            events=[{"growth_index": 73, "probe_time": .7, "apply_step": 5, "new_vertex": 3, "parent": 2},
                    {"growth_index": 41, "probe_time": .3, "apply_step": 2, "new_vertex": 4, "parent": 3}],
            dt=.1, steps=9, kappa=.2)
    assert base["final_edges"][-2:] == [[2, 3], [3, 4]]

"""Synthetic-only readiness counterexamples for E4 phase analysis."""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import identity_root_memory as irm
import phase_analysis as phase


def test_constant_surface_is_returned_as_computed_by_all_finite_size_models():
    # This is an intentional gap detector: the current helpers fit a flat null
    # successfully, so a caller must classify no variation before peak/crossing
    # or phase discrimination.
    sizes = np.asarray([100.0, 200.0, 400.0, 800.0])
    q = np.linspace(0.1, 0.9, 9)
    values = np.full((len(sizes), len(q)), 0.25)
    one_curve = phase.finite_size_fit(sizes, np.full(len(sizes), 0.25))
    alternatives = phase.compare_phase_models(q, sizes, values, holdout_size=-1)
    assert one_curve["status"] == "COMPUTED"
    assert all(m["training_rmse"] < 1e-10 and abs(m["holdout_error"]) < 1e-10
               for m in one_curve["models"])
    assert alternatives["status"] == "COMPUTED"
    assert all(m.get("status") == "DESCRIPTIVE_POINT_ERROR_ONLY"
               for m in alternatives["models"])
    assert all(m.get("training_rmse", 1.0) < 1e-4 and m.get("holdout_rmse", 1.0) < 1e-4
               for m in alternatives["models"])


def test_exact_identity_root_memory_matches_paired_root_gap_at_finite_event_counts():
    q, a, b = 0.5, 0.25, 0.25
    for events in (0, 1, 7, 43, 259):
        observed = (irm.identity_share(1, q, a, b, events)
                    - irm.identity_share(0, q, a, b, events))
        assert observed == pytest.approx(irm.memory_product(q, a, b, events), abs=1e-14)
    # Degenerate controls are exact and must not be presented as transition fits.
    for root in (0, 1):
        assert irm.identity_share(root, 1.0, 0.25, 0.25, 259) == root
        assert irm.identity_share(root, 0.5, 0.0, 0.0, 259) == root


def test_growth_spatial_correlation_reader_does_not_condition_on_genealogy():
    edges = np.asarray([(i, (i + 1) % 12) for i in range(12)])
    tags = (np.arange(12) // 3) % 2
    base = dict(q=50, a=25, b=25, kernel="candidate", grammar="A",
                schedule="uniform_edge", initial_graph="single_edge",
                generation=3, history=1, root=0,
                metadata=dict(metadata_status="COMPLETE", n=12),
                arrays=dict(edges=edges, tags=tags))
    first = dict(base, genealogy=dict(mean_pair_distance=2.0))
    second = dict(base, genealogy=dict(mean_pair_distance=20.0))
    a = phase.summarize_growth_metadata([first])["groups"][0]["individual"][0]
    b = phase.summarize_growth_metadata([second])["groups"][0]["individual"][0]
    assert a == b
    assert a["status"] == "COMPUTED"
    assert "genealogy" not in a


import pytest

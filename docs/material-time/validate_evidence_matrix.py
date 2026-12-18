"""Structural checks only; no physical inference."""
import csv
import math
from pathlib import Path

path = Path(__file__).with_name("evidence-matrix.csv")
expected = ["id","carrier","state","process","setting","beta","gamma","velocity_basis","observable","value","unc_minus","unc_plus","unit","frame_basis","tier","lineage","source","prior_locator","gate","limitation"]
gates = {"single-channel","missing-matched-channel","missing-second-boost","dependent","low-leverage","control-only","state-confounded","stationary-only","controls-missing","different-observable","not-eligible"}
with path.open(encoding="utf-8", newline="") as handle:
    reader = csv.DictReader(handle)
    assert reader.fieldnames == expected
    rows = list(reader)
assert rows and len({row["id"] for row in rows}) == len(rows)
for row in rows:
    assert None not in row and all(v is not None for v in row.values()), row
    for field in expected:
        if field not in {"beta","gamma","value","unc_minus","unc_plus"}:
            assert row[field], (row["id"], field)
    for field in ("beta","gamma","value","unc_minus","unc_plus"):
        if row[field]:
            assert math.isfinite(float(row[field])), (row["id"], field)
    if row["beta"]:
        assert 0 <= float(row["beta"]) < 1
    if row["gamma"]:
        assert float(row["gamma"]) >= 1
    for field in ("unc_minus", "unc_plus"):
        if row[field]:
            assert float(row[field]) >= 0 and row["value"]
    assert row["source"].startswith("https://")
    assert (path.parent / row["prior_locator"]).is_file(), row["prior_locator"]
    assert row["gate"] in gates
print(f"{len(rows)} rows; {len({r['lineage'] for r in rows})} lineage groups; structural checks passed; no complete calibrated pair asserted.")

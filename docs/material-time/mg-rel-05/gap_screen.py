"""Conservative screening of archived relaxation fields, never a proof."""
from collections import Counter
import json
import math


def screen(value):
    if not isinstance(value, dict) or value.get('status') != 'COMPUTED':
        return 'NO_GAP'
    try:
        gap = value['gap']
        zero, positive = value['eigenvalues']
        r0, r1 = value['residuals']
        numbers = (gap, zero, positive, r0, r1, value['relaxation_time'])
        if not all(type(x) in (float, int) and math.isfinite(x) for x in numbers):
            return 'INVALID'
        if gap <= 1e-12 or positive != gap or not math.isclose(value['relaxation_time'] * gap, 1, rel_tol=1e-10):
            return 'INVALID'
        if abs(zero) >= min(1e-12, gap * 1e-4):
            return 'MISSING_NULL'
        if min(r0, r1) < 0 or max(r0, r1) >= min(1e-10, gap * 1e-4):
            return 'RESIDUAL'
    except (KeyError, ValueError, TypeError, OverflowError):
        return 'INVALID'
    return 'NEEDS_INDEPENDENT_CHECK'


def inventory(rows, campaign):
    import scaling
    import mechanisms
    results = {}
    for row in rows:
        if row['kind'] != 'probe':
            continue
        path = campaign.state_path(row)
        if not path.exists() or json.loads(path.read_text())['status'] != 'COMPUTED':
            continue
        target = scaling.result_path(mechanisms.Task(**row['task']), row['generation'], row['tag'])
        doc = json.loads(target.read_text())
        results[row['id']] = screen(doc.get('E6', {}).get('relaxation'))
    return dict(counts=dict(Counter(results.values())), decisions=results,
                scope='All frozen E6 gaps withheld from inference until independent verification')

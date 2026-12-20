"""E4-R01 grid construction. Returns design coordinates only, never a release."""
from e4_paired_edges import rank_edges
from confirm_holdout_plan import E4_FIXED_POINTS_BP


def design(records):
    ranking = rank_edges(records)
    points = {}
    for edge in ranking['selected']:
        left, right = edge['edge_pct']
        midpoint = tuple((x+y)//2 for x, y in zip(left, right))
        for center in (left, midpoint, right):
            for dq, de in ((0, 0), (0, 5), (0, -5), (5, 0), (-5, 0)):
                xy = center[0]+dq, center[1]+de
                if min(xy) >= 0 and max(xy) <= 100:
                    bp = tuple(100 * x for x in xy)
                    points.setdefault(bp, set()).add((tuple(left), tuple(right)))
    return dict(status='DESIGN_ONLY', ranking=ranking,
                e4_densified_points_bp=[list(p) for p in sorted(points)],
                combined_points_bp=[list(p) for p in sorted(set(points) | set(E4_FIXED_POINTS_BP))])

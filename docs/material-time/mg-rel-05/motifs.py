"""Exhaustive two-terminal simple motif enumeration, fixed before growth tests."""
from itertools import combinations, permutations
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent


def canonical(edges, swap=False):
    start = (1, 0) if swap else (0, 1)
    return min(tuple(sorted(tuple(sorted((p[a], p[b]))) for a, b in edges))
               for p in (start + suffix for suffix in permutations(range(2, 6))))


def enumerate_motifs():
    representatives = {}
    for edges in combinations(combinations(range(6), 2), 6):
        degrees = [sum(i in edge for edge in edges) for i in range(6)]
        if degrees[:2] != [1, 1] or sorted(degrees[2:]) != [2, 2, 3, 3]:
            continue
        reached = {0}
        for _ in range(6):
            for a, b in edges:
                if a in reached or b in reached:
                    reached.update((a, b))
        if len(reached) != 6:
            continue
        fixed, swapped = canonical(edges), canonical(edges, swap=True)
        representatives[min(fixed, swapped)] = fixed == swapped
    return [dict(edges=edges, terminal_exchange_symmetric=symmetric)
            for edges, symmetric in sorted(representatives.items())]


def main():
    classes = enumerate_motifs()
    symmetric = [x for x in classes if x['terminal_exchange_symmetric']]
    assert len(classes) == 4 and len(symmetric) == 3
    output = dict(vertices=6, edges=6, simple=True, connected=True, terminal_degrees=[1, 1],
                  interior_degrees=[2, 2, 3, 3], labeled_subsets=5005, classes=classes,
                  class_count=len(classes), symmetric_count=len(symmetric))
    (HERE/'motif-enumeration.json').write_text(json.dumps(output,indent=2)+'\n')
    print(output)


if __name__ == '__main__':
    main()

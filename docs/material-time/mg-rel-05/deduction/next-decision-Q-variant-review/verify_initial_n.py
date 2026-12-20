"""Read-only validator threshold experiment on frozen native source."""
import argparse
import collections
import copy
import inspect
import itertools
import json
from pathlib import Path
import sys
import textwrap

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',type=Path,required=True)
    args=parser.parse_args()
    sys.path.insert(0,str(args.repo.resolve()/'docs/material-time/mg-rel-05'))
    import mechanisms as m
    src=textwrap.dedent(inspect.getsource(m.TrackedGraph.verify))
    assert src.count('shared >= 2')==2
    scope=dict(vars(m))
    exec(src.replace('shared >= 2','shared >= self.initial_n'),scope)
    verify=scope['verify']
    stats={}
    for initial,L0 in [('single_edge',0),('path_2',2),('triangle',6)]:
        counts=collections.Counter()
        for root in (0,1):
            current=[m.TrackedGraph(root,initial_graph=initial)]
            for depth in range(4):
                next_states=[]
                for graph in current:
                    corrected=verify(graph)
                    total=sum(graph.line_degree(e) for e in graph.edges)
                    assert total==16*graph.t+L0 and corrected['degree_weighted_total']==16*graph.t
                    assert corrected['degree_weighted_D']==sum(graph.line_degree(e)*graph.tags[e] for e in graph.edges)
                    if graph.t:
                        assert abs(graph.delta)<=(4*graph.t/6+4/3)/len(graph.edges)+1e-14
                    try:
                        old=graph.verify()
                    except AssertionError:
                        counts['old_assertion']+=1
                    else:
                        assert old==corrected
                        counts['old_identical']+=1
                    counts['verified']+=1
                    if depth<3:
                        for i,b in itertools.product(range(len(graph.edges)),(0,1)):
                            child=copy.deepcopy(graph)
                            child.replace(i,b)
                            next_states.append(child)
                current=next_states
        stats[initial]=dict(counts,initial_line_degree=L0)
    print(json.dumps(stats,indent=2))
if __name__=='__main__':main()

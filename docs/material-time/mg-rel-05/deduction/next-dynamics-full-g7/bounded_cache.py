"""Scoped exact unweighted BFS cache, retaining only uniform-source arrays."""
from pathlib import Path
import sys
import time
from unittest.mock import patch

import numpy as np

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
sys.path.insert(0,str(LAB))
import scaling
import scaling_exact_optimizations as opt


def install(stack):
    original_adj=scaling._adjacency
    original_distance=scaling._distances
    original_ball=scaling._ball_counts
    original_scale=scaling._sampled_distance_scale
    primary_edges=None
    primary_adj=None
    graph=None
    uniform={}
    stats=dict(computations=0,cache_hits=0,peak_entries=0,peak_cache_bytes=0,
               primary_adjacency_reuses=0,nonprimary_distance_fallbacks=0,
               sparse_distance_seconds=0.,uniform_cache_cleared=False)

    def adjacency(n,edges):
        nonlocal primary_edges,primary_adj
        if primary_edges is None:
            primary_edges=edges
            primary_adj=original_adj(n,edges)
            return primary_adj
        if edges is primary_edges and n==len(primary_adj):
            stats["primary_adjacency_reuses"]+=1
            return primary_adj
        return original_adj(n,edges)

    def direct(source):
        nonlocal graph
        if graph is None:
            graph=opt._distance_graph(primary_adj)
        begin=time.perf_counter()
        values=opt.dijkstra(graph,indices=int(source),directed=True,unweighted=True)
        stats["sparse_distance_seconds"]+=time.perf_counter()-begin
        stats["computations"]+=1
        if (not np.isfinite(values).all() or np.any(values<0) or
                np.any(values!=np.floor(values)) or np.max(values)>np.iinfo(np.int32).max):
            raise ValueError("unverified sparse integer distance vector")
        return values.astype(np.int32)

    def distance(adj,source):
        if adj is not primary_adj:
            stats["nonprimary_distance_fallbacks"]+=1
            return original_distance(adj,source)
        source=int(source)
        if source in uniform:
            stats["cache_hits"]+=1
            return uniform[source]
        return direct(source)

    def balls(adj,sources,radii):
        if adj is not primary_adj:
            return original_ball(adj,sources,radii)
        for source in map(int,sources):
            if source not in uniform:
                if len(uniform)>=scaling.SOURCES:
                    raise ValueError("uniform cache capacity exceeded")
                uniform[source]=direct(source)
        stats["peak_entries"]=max(stats["peak_entries"],len(uniform))
        stats["peak_cache_bytes"]=max(stats["peak_cache_bytes"],sum(v.nbytes for v in uniform.values()))
        return opt.ball_counts_cached(adj,sources,radii,uniform)

    def scale(adj,sources):
        if adj is not primary_adj:
            return original_scale(adj,sources)
        values=np.concatenate([distance(adj,source) for source in sources])
        value=float(np.quantile(values,.9))
        uniform.clear()
        stats["uniform_cache_cleared"]=True
        return value

    for name,function in (("_adjacency",adjacency),("_distances",distance),("_ball_counts",balls),
                          ("_sampled_distance_scale",scale)):
        stack.enter_context(patch.object(scaling,name,function))
    return stats

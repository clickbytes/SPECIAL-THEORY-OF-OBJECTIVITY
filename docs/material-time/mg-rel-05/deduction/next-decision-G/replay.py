"""Reconstruct fixed g3 switches, forecast with untreated partitions, and score g6."""
import csv
import hashlib
import json
from pathlib import Path
import sys

import numpy as np
from scipy.linalg import eigh
from scipy.sparse.csgraph import connected_components
from scipy.sparse import csr_matrix

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[1]
ARCHIVE = LAB / "runs/NEXT-96/hour1/A"
sys.path.insert(0, str(LAB))
from recovery01.experiment import Draws, Growth


def digest(data):
    return hashlib.sha256(data).hexdigest()


def manifest_check(folder):
    for line in (folder / "EVIDENCE.sha256").read_text().splitlines():
        expected, name = line.split(None, 1)
        assert digest((folder / name).read_bytes()) == expected, name


def graph_laplacian(edges, d):
    a = np.zeros((len(d), len(d)))
    u, v = edges.T
    weights = 1 / np.sqrt(d[u] * d[v])
    a[u, v] = a[v, u] = weights
    return np.eye(len(d)) - a


def canonical(side):
    return ~side if side[0] else side.copy()


def bridge_partitions(edges, n):
    # Small graph only: directly delete each edge and test components.
    for i in range(len(edges)):
        u, v = np.delete(edges, i, axis=0).T
        a = csr_matrix((np.ones(len(u)), (u, v)), shape=(n, n))
        count, labels = connected_components(a, directed=False)
        if count == 2:
            yield canonical(labels == labels[0])
        else:
            assert count == 1


def conductance(cuts, edges, d):
    mass = cuts @ d
    assert np.all((mass > 0) & (mass < d.sum()))
    u, v = edges.T
    boundary = np.count_nonzero(cuts[:, u] != cuts[:, v], axis=1)
    assert np.all(boundary > 0)
    return boundary / np.minimum(mass, d.sum() - mass)


def library(edges):
    d = np.bincount(edges.ravel())
    assert d.min() > 0
    values, vectors = eigh(graph_laplacian(edges, d), subset_by_index=[0, 9])
    assert abs(values[0]) < 1e-12 and values[1] > 0
    assert np.all(np.diff(values[1:9]) > 1e-8 * values[1:8]), values
    subsets = {}
    first = set()
    for j in range(1, 5):
        order = np.lexsort((np.arange(len(d)), vectors[:, j] / np.sqrt(d)))
        side = np.zeros(len(d), dtype=bool)
        for i in order[:-1]:
            side[i] = True
            part = canonical(side)
            subsets[part.tobytes()] = part
            if j == 1:
                first.add(part.tobytes())
    for part in bridge_partitions(edges, len(d)):
        subsets[part.tobytes()] = part
    keys = sorted(subsets)
    cuts = np.stack([subsets[key] for key in keys])
    phi = conductance(cuts, edges, d)
    single = min((i for i, key in enumerate(keys) if key in first),
                 key=lambda i: (phi[i], keys[i]))
    return d, cuts, single, vectors[:, 1:9]


def replay_prefix(namespace, h, root):
    rng = [np.random.default_rng([namespace, h, s]) for s in range(4)]
    draws = Draws(np.array([rng[0].integers(1 + 5 * i) for i in range(43)]),
                  *(s.random(43) for s in rng[1:]))
    graph = Growth(root)
    graph.grow(draws, 3)
    return np.asarray(graph.edges, dtype="<i4")


def switched(edges, switches):
    edges = edges.copy()
    for i,j in switches:
        edges[i,1], edges[j,1] = edges[j,1], edges[i,1]
    assert len(set(map(tuple, np.sort(edges, axis=1)))) == len(edges)
    assert np.all(edges[:,0] != edges[:,1])
    return edges


def score(edges, d, cuts, single, vectors):
    assert np.array_equal(d, np.bincount(edges.ravel()))
    phi = conductance(cuts, edges, d)
    winner = int(np.argmin(phi))
    ritz = eigh(vectors.T @ graph_laplacian(edges, d) @ vectors,
                eigvals_only=True, subset_by_index=[0, 0])[0]
    assert ritz > 0
    return dict(single=float(phi[single]), multiple=float(phi[winner]), ritz=float(ritz),
                winning_cut=digest(cuts[winner].tobytes()), library_size=len(cuts))


def cases():
    folder = ARCHIVE / "A4r2"
    manifest_check(folder)
    for h in range(1, 129):
        wrapped = json.loads((folder / "history" / f"h{h:03d}.json").read_text())
        record = wrapped["record"]
        assert digest(json.dumps(record, sort_keys=True).encode()) == wrapped["sha256"]
        assert record["eligible"] and not record["errors"]
        index = {(r["root"],r["g"],r["band"]):r for r in record["measurements"]}
        for choice in record["selection"]:
            root = choice["root"]
            switches = {band:[tuple(map(int, token.split("-"))) for token
                              in choice[band+"_switches"].split()]
                        for band in ("short","middle","far")}
            yield "A4r2", h, root, record["namespace"], switches, index, None
    folder = ARCHIVE / "cut8pilot"
    manifest_check(folder)
    for h in range(1,17):
        record = json.loads((folder / f"h{h:02d}.json").read_text())
        assert record["complete"] and not record["errors"]
        index = {(r["root"],r["g"],r["arm"]):r for r in record["rows"]}
        for choice in record["selections"]:
            root = choice["root"]
            w = choice["witness"]
            yield "cut8pilot", h, root, 0x4e394138, {
                band:w[band]["switches"] for band in ("low","high")}, index, w["cut"]


def forecasts():
    rows = []
    for cohort, h, root, ns, switches, index, original in cases():
        control = replay_prefix(ns,h,root)
        assert digest(control.tobytes()) == index[root,3,"control"]["edges_sha256"]
        d,cuts,single,vectors = library(control)
        arms = {}
        for band, edits in switches.items():
            raw = switched(control, edits)
            assert digest(raw.tobytes()) == index[root,3,band]["edges_sha256"]
            arms[band] = score(raw,d,cuts,single,vectors)
            if original is not None:
                side = np.isin(np.arange(len(d)),original)
                arms[band]["original"] = float(conductance(side[None,:],raw,d)[0])
                assert abs(arms[band]["original"]-index[root,3,band]["conductance"]) < 1e-14
        comparisons = (("middle","short"),("far","middle"),("far","short")) if cohort=="A4r2" else (("high","low"),)
        for high,low in comparisons:
            a,b=arms[high],arms[low]
            row=dict(cohort=cohort,history=h,root=root,contrast=high+"/"+low,
                     target=float(np.log(index[root,6,high]["gap"]/index[root,6,low]["gap"])),
                     gap3=float(np.log(index[root,3,high]["gap"]/index[root,3,low]["gap"])),
                     zero=0., library_size=a["library_size"],
                     cut_high=a["winning_cut"],cut_low=b["winning_cut"])
            for name in ("single","multiple","ritz"):
                row[name]=float(np.log(a[name]/b[name]))
            row["original"]=float(np.log(a["original"]/b["original"])) if original else ""
            row["distance"]={"middle/short":np.log(1.193993246324474),
                             "far/middle":np.log(1.364687281252182),
                             "far/short":np.log(1.6294273971600128)}.get(row["contrast"],"")
            rows.append(row)
    return rows


def summarize(rows):
    results={}
    for cohort, contrasts in (("A4r2",("middle/short","far/middle","far/short")),
                               ("cut8pilot",("high/low",))):
        for contrast in contrasts:
            selected=[r for r in rows if r["cohort"]==cohort and r["contrast"]==contrast]
            selected.sort(key=lambda r:(r["history"],r["root"]))
            assert len(selected)%2==0
            keys=["target","single","multiple","ritz","zero","gap3",
                  "original" if cohort=="cut8pilot" else "distance"]
            data=np.array([[r[k] for k in keys] for r in selected]).reshape(-1,2,len(keys)).mean(axis=1)
            target=data[:,0]
            losses=(data[:,1:]-target[:,None])**2
            n=len(target)
            idx=np.random.default_rng(20261220).integers(n,size=(20000,n))
            def sign(x):
                return np.where(abs(x)<=1e-12,0,np.sign(x))
            scores={}
            for j,name in enumerate(keys[1:]):
                predicted=sign(data[:,j+1])
                actual=sign(target)
                difference=losses[:,j]-losses[:,0]
                scores[name]=dict(rmse=float(np.sqrt(losses[:,j].mean())),
                                  mse_delta_vs_single=float(difference.mean()),
                                  mse_delta_ci95=np.quantile(difference[idx].mean(axis=1),[.025,.975]).tolist(),
                                  correct=int(np.sum(predicted==actual)),
                                  negative_detected=int(np.sum((predicted<0)&(actual<0))),
                                  false_alarm=int(np.sum((predicted<0)&(actual>=0))),
                                  ties=int(np.sum(predicted==0)))
            results[cohort+" "+contrast]=dict(histories=n,negative=int(np.sum(sign(target)<0)),
                                              changed_winner_roots=sum(r["cut_high"]!=r["cut_low"] for r in selected),
                                              scores=scores)
    return results


def main():
    rows=forecasts()
    assert len(rows)==800
    with (HERE/"forecasts.csv").open("w") as f:
        writer=csv.DictWriter(f,fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    (HERE/"summary.json").write_text(json.dumps(summarize(rows),indent=2,sort_keys=True)+"\n")


if __name__=="__main__":
    main()

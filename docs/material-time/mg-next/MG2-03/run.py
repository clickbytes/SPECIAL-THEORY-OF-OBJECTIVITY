"""MG2-03 growth with matter-dependent local Gibbs rules."""
import argparse
import hashlib
import importlib.util
import json
from pathlib import Path
import time

import numpy as np

HERE = Path(__file__).resolve().parent


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


local = load("mg2_local", HERE.parent / "MG2-02/run.py")
GEOMETRY_SOURCE = HERE.parent / "MG2-01/initial-run.py"
geometry = load("mg2_geometry", GEOMETRY_SOURCE)
TARGETS = (174, 1038, 6222, 37326)
HISTORIES = tuple(range(51, 59))


def rng(model, history, stream):
    return np.random.default_rng(np.random.SeedSequence([20261220, 3, model, history, stream]))


geometry.rng = rng


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def write_json(path, value):
    temp = path.with_suffix(".tmp")
    temp.write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")
    temp.replace(path)


def grow(variant, history, beta, lam, targets, matched=None):
    """Yield snapshots and cumulative event records at each requested size."""
    # All variants share the uniform edge and independent matter streams
    # within a history, even when C4 requires extra proposals.
    edge_rng, spin_rng, gadget_rng, heat_rng, schedule_rng = [
        rng(1, history, stream) for stream in range(5)]
    energy = local.edge_energy(lam)
    heat_weight = np.exp(-beta * energy)
    edge_weight = np.exp(-.25 * energy)
    states = spin_rng.integers(4, size=2).tolist()
    edges = [(0, 1)]
    neighbors = [{1}, {0}]
    n = 2
    event_log = []
    counts = np.zeros((4, 4, 2), dtype=int)
    block_order = None
    if matched is not None:
        block_order = np.array(matched, dtype=int)
        old = 0
        for target in targets:
            now = (target - 2) // 4
            block_order[old:now] = schedule_rng.permutation(block_order[old:now])
            old = now
    total_energy = energy[states[0], states[1]]
    tables = {}
    for a in range(4):
        for b in range(4):
            z, probabilities = local.partition(beta, lam, a, b)
            tables[a, b] = z[0] / z.sum(), np.cumsum(probabilities, axis=1)
    for target in targets:
        while n < target:
            for attempts in range(1, 1001):
                index = int(edge_rng.integers(len(edges)))
                a, b = edges[index]
                sa, sb = states[a], states[b]
                if variant != "C4" or edge_rng.random() < edge_weight[sa, sb]:
                    break
            else:
                raise RuntimeError(f"C4 blocked after 1000 proposals at n={n}")
            pD, cdfs = tables[sa, sb]
            draw = gadget_rng.random()
            if variant == "C2":
                kind = block_order[len(event_log)]
            elif variant in ("C1", "C3"):
                kind = int(draw >= pD)
            else:
                kind = int(draw >= .5)
            counts[sa, sb, kind] += 1
            removed = float(energy[sa, sb])
            config = min(255, np.searchsorted(cdfs[kind], spin_rng.random()))
            states.extend(local.INTERNAL[config].tolist())
            vertices = [a, b, n, n+1, n+2, n+3]
            neighbors.extend([set() for _ in range(4)])
            edges[index] = edges[-1]
            edges.pop()
            neighbors[a].remove(b)
            neighbors[b].remove(a)
            added = 0.
            for u, v in local.EDGES[("D", "T")[kind]]:
                u, v = vertices[u], vertices[v]
                edges.append((u, v))
                neighbors[u].add(v)
                neighbors[v].add(u)
                added += energy[states[u], states[v]]
            heat_delta = 0.
            if variant != "C3":
                update_set = vertices
            else:
                # The protocol excludes updates of old nodes in C3.
                update_set = vertices[2:]
            for _ in range(4):
                v = update_set[int(heat_rng.integers(len(update_set)))]
                other = [states[w] for w in sorted(neighbors[v])]
                local_energies = energy[:, other].sum(axis=1)
                weights = heat_weight[:, other].prod(axis=1)
                chosen = min(3, np.searchsorted(np.cumsum(weights), heat_rng.random() * weights.sum()))
                heat_delta += local_energies[chosen] - local_energies[states[v]]
                states[v] = chosen
            total_energy += added - removed + heat_delta
            event_log.append((a, b, kind, sa, sb, config, attempts, removed, added, heat_delta, total_energy))
            n += 4
        edge_array = np.array(edges)
        spin_array = np.array(states)
        check_energy = energy[spin_array[edge_array[:, 0]], spin_array[edge_array[:, 1]]].sum()
        assert check_energy == total_energy
        assert n == len(neighbors) == len(states) and len(edges) == 1 + 5*(n-2)//4
        assert max(map(len, neighbors)) <= 3
        yield n, edge_array, spin_array, np.array(event_log), counts.copy()


def snapshot(d, variant, history, beta, lam, n, edges, states, events, counts):
    path = d / f"{n}.npz"
    np.savez_compressed(path, edges=edges, states=states, events=events, terminal_counts=counts)
    A, degree = geometry.adjacency(edges, n)
    trap, _ = geometry.bridges(A, degree)
    s = local.STATES[states]
    disagreements = s[edges[:, 0]] != s[edges[:, 1]]
    sample = rng(1, history, 6).choice(n, size=32, replace=False)
    distances = geometry.shortest_path(A, directed=False, unweighted=True, indices=sample)
    radii = 2 ** np.arange(0, int(np.ceil(np.log2(distances.max())))+1)
    corr = {}
    products = s[sample, None, :] * s[None, :, :]
    for radius in radii:
        mask = (distances >= radius) & (distances < 2 * radius)
        if mask.any():
            corr[str(radius)] = products[mask].mean(axis=0).tolist()
    value = {"variant": variant, "history": history, "beta": beta, "lambda": lam, "n": n,
             "snapshot": str(path.relative_to(HERE)), "sha256": digest(path),
             "D_fraction": float(np.mean(events[:, 2] == 0)), "terminal_counts": counts.tolist(),
             "magnetizations": s.mean(axis=0).tolist(), "spin_correlations_by_distance": corr,
             "edge_disagreement_fractions": disagreements.mean(axis=0).tolist(),
             "joint_disagreement_fraction": float(disagreements.all(axis=1).mean()),
             "energy": float(events[-1, -1]), "bridge_diagnostics": trap,
             "mean_distance": float(distances.sum(axis=1).mean()/(n-1)),
             "source_distance_se": float(distances.sum(axis=1).std(ddof=1)/(n-1)/np.sqrt(32)),
             "median_ball_volumes": {str(r): float(np.median((distances <= r).sum(axis=1))) for r in radii},
             "full_geometry_status": "PENDING", "robustness_status": "PENDING"}
    write_json(d / f"{n}.json", value)
    return value


def run_growth(main_only=False):
    for beta in (.5, 0., 1.):
        for lam in (1, 0):
            if main_only and (beta, lam) != (.5, 1):
                continue
            targets = TARGETS if (beta, lam) == (.5, 1) else TARGETS[:2]
            for history in HISTORIES:
                matched = None
                for variant in ("C1", "C2", "C0", "C3", "C4"):
                    d = HERE / "data" / f"b{beta}-l{lam}" / str(history) / variant
                    d.mkdir(parents=True, exist_ok=True)
                    if all((d / f"{n}.json").exists() for n in targets):
                        if variant == "C1":
                            matched = np.load(d / f"{targets[-1]}.npz")["events"][:, 2].astype(int)
                        continue
                    started = time.perf_counter()
                    try:
                        for n, edges, states, events, counts in grow(variant, history, beta, lam, targets, matched if variant == "C2" else None):
                            row = snapshot(d, variant, history, beta, lam, n, edges, states, events, counts)
                            if variant == "C1":
                                matched = events[:, 2].astype(int)
                            if variant == "C2":
                                for block_low, block_high in zip((2, *targets), targets):
                                    if block_high > n:
                                        break
                                    sl = slice((block_low-2)//4, (block_high-2)//4)
                                    assert np.array_equal(np.sort(events[sl, 2]), np.sort(matched[sl]))
                        print(beta, lam, history, variant, row["D_fraction"], row["bridge_diagnostics"]["F64"],
                              round(time.perf_counter()-started, 2), flush=True)
                    except RuntimeError as err:
                        write_json(d / "blocked.json", {"status": "BLOCKED", "reason": str(err)})


class MatterPerturbation(geometry.Perturbation):
    def __init__(self, edges, n, generator, states, beta, lam, use_energy):
        super().__init__(edges, n, generator)
        self.states = states
        self.beta = beta
        self.energy = local.edge_energy(lam)
        self.use_energy = use_energy

    def advance(self, fraction):
        accepted = attempts = invalid = rejected_energy = 0
        m = len(self.edges)
        while self.changed / m < fraction and attempts < 20 * m:
            attempts += 1
            b, c = self.edges[int(self.generator.integers(m))]
            if self.generator.integers(2):
                b, c = c, b
            left = sorted(self.neighbors[b] - {c})
            right = sorted(self.neighbors[c] - {b})
            if not left or not right:
                invalid += 1
                continue
            a = left[int(self.generator.integers(len(left)))]
            d = right[int(self.generator.integers(len(right)))]
            if a == d or c in self.neighbors[a] or d in self.neighbors[b]:
                invalid += 1
                continue
            sa, sb, sc, sd = self.states[[a, b, c, d]]
            delta = (self.energy[sa, sc] + self.energy[sb, sd]
                     - self.energy[sa, sb] - self.energy[sc, sd])
            draw = self.generator.random()
            if self.use_energy and draw >= np.exp(-self.beta * max(0, delta)):
                rejected_energy += 1
                continue
            self.replace(geometry.canonical(a, b), geometry.canonical(a, c))
            self.replace(geometry.canonical(c, d), geometry.canonical(b, d))
            accepted += 1
        assert [len(v) for v in self.neighbors] == self.degrees
        assert self.changed == len(self.original - set(self.edges))
        assert attempts == accepted + invalid + rejected_energy
        return dict(target=fraction, achieved=self.changed/m, attempts=attempts,
                    accepted=accepted, invalid=invalid, rejected_energy=rejected_energy,
                    changed=self.changed, reached=self.changed/m >= fraction)


def geometry_diagnostics(edges, n, model, history, generation, spectral):
    A, degree = geometry.adjacency(edges, n)
    inverse = geometry.diags(1/np.sqrt(degree))
    L = (geometry.eye(n) - inverse @ A @ inverse).tocsr()
    bridge, masks = geometry.bridges(A, degree)
    values = {"distance_diffusion": geometry.distance_and_diffusion(A, degree, model, history, generation),
              "bridges": bridge,
              "modes": geometry.projectors(L, A, degree, masks, model, history, generation),
              "spectrum": geometry.spectrum(L, degree, model, history, generation) if spectral
              else {"status": "NOT_SCHEDULED", "reason": "Costly spectral histories restricted to 51–54."}}
    return geometry.gs.serial(values)


def basic_perturbation_geometry(edges,n,model,history):
    A, degree = geometry.adjacency(edges,n)
    bridge,_ = geometry.bridges(A,degree)
    sources = rng(model, history, 106).choice(n,32,replace=False)
    distances = geometry.shortest_path(A, directed=False, unweighted=True, indices=sources)
    radii = 2 ** np.arange(0,int(np.ceil(np.log2(distances.max())))+1)
    volumes = np.array([(distances<=r).sum(axis=1) for r in radii]).T
    volume = np.median(volumes,axis=0)
    means = distances.sum(axis=1)/(n-1)
    return dict(bridges=bridge, sources=sources.tolist(), radii=radii.tolist(),
                volumes=volumes.tolist(), dh=geometry.contiguous_fit(radii,volume,n,volume),
                mean_distance=float(means.mean()), source_se=float(means.std(ddof=1)/np.sqrt(32)))


def run_basic_robustness(budget):
    start = time.monotonic()
    paths = sorted((HERE / "data/b0.5-l1").glob("*/*/37326.json"),
                   key=lambda p: (p.parent.name not in ("C1","C2"), p.parent.parent.name,p.parent.name))
    for path in paths:
        row = json.loads(path.read_text())
        with np.load(HERE / row["snapshot"]) as data:
            edges, states = data["edges"], data["states"]
        n, history = len(states), row["history"]
        model = int(row["variant"][1:])
        cases = row.setdefault("robustness",{})
        baseline = None
        for use_energy in (False,True):
            branch = cases.setdefault(str(use_energy),{})
            operation = MatterPerturbation(edges,n,rng(1,history,10),states,row["beta"],row["lambda"],use_energy)
            for fraction in (0.,.02,.10,.25):
                info = operation.advance(fraction)
                if str(fraction) in branch and "basic_geometry" in branch[str(fraction)]:
                    continue
                if time.monotonic()-start >= budget:
                    return
                result = branch.setdefault(str(fraction),{"perturbation":info})
                if info["reached"]:
                    if fraction == 0:
                        if baseline is None:
                            baseline = basic_perturbation_geometry(operation.edges,n,model,history)
                        result["basic_geometry"] = baseline
                        result["geometry_reference"] = "full_geometry"
                        result["snapshot_sha256"] = row["sha256"]
                    else:
                        result["basic_geometry"] = basic_perturbation_geometry(operation.edges,n,model,history)
                        path_graph = path.with_name(f"perturb-{int(use_energy)}-{fraction}.npz")
                        np.savez_compressed(path_graph,edges=operation.edges)
                        result["snapshot"] = str(path_graph.relative_to(HERE))
                        result["snapshot_sha256"] = digest(path_graph)
                else:
                    result["status"] = "BLOCKED"
                write_json(path,row)
        row["robustness_basic_status"] = "COMPUTED"
        write_json(path,row)
        print("robustness basic",history,row["variant"],round(time.monotonic()-start,2),flush=True)


def run_diagnostics(budget):
    start = time.monotonic()
    for path in sorted((HERE / "data/b0.5-l1").glob("*/*/*.json"), key=lambda p: (int(p.stem) if p.stem.isdigit() else 0, p.parent.parent.name, p.parent.name)):
        if path.stem == "blocked":
            continue
        row = json.loads(path.read_text())
        if row.get("full_geometry_status") == "COMPUTED":
            continue
        if time.monotonic() - start > budget:
            return
        with np.load(HERE / row["snapshot"]) as data:
            edges, states = data["edges"], data["states"]
        n = len(states)
        generation = TARGETS.index(n)+3
        model, history = int(row["variant"][1:]), row["history"]
        try:
            row["full_geometry"] = geometry_diagnostics(edges, n, model, history, generation, n <= 1038 or history <= 54)
            row["full_geometry_status"] = "COMPUTED"
            write_json(path, row)
        except (RuntimeError, ValueError, MemoryError) as err:
            row["full_geometry_status"] = "UNVERIFIED"
            row["full_geometry_reason"] = str(err)
            write_json(path, row)
    paths = sorted((HERE / "data/b0.5-l1").glob("*/*/37326.json"),
                   key=lambda p: (p.parent.name not in ("C1","C2"), p.parent.parent.name,p.parent.name))
    for target in (.10, .02, .25):
        for path in paths:
            row = json.loads(path.read_text())
            with np.load(HERE / row["snapshot"]) as data:
                edges, states = data["edges"], data["states"]
            n, history = len(states), row["history"]
            model = int(row["variant"][1:])
            cases = row.setdefault("robustness", {})
            for use_energy in (False, True):
                branch = cases.setdefault(str(use_energy), {})
                if "geometry" in branch.get(str(target),{}) or branch.get(str(target),{}).get("status") == "BLOCKED":
                    continue
                if time.monotonic() - start > budget:
                    return
                operation = MatterPerturbation(edges, n, rng(1, history, 10), states, row["beta"], row["lambda"], use_energy)
                if "0.0" not in branch:
                    branch["0.0"] = {"perturbation": operation.advance(0.),
                                     "geometry_reference": "full_geometry",
                                     "snapshot_sha256": row["sha256"], "status":row["full_geometry_status"]}
                for fraction in (.02,.10,.25):
                    info = operation.advance(fraction)
                    if fraction == target:
                        break
                result = branch.setdefault(str(target), {"perturbation": info})
                assert result["perturbation"] == info
                if info["reached"]:
                    if "snapshot" in result:
                        saved_path = HERE / result["snapshot"]
                        assert digest(saved_path) == result["snapshot_sha256"]
                        with np.load(saved_path) as saved:
                            assert np.array_equal(saved["edges"], operation.edges)
                    result["geometry"] = geometry_diagnostics(operation.edges, n, model, history, 6, history <= 54)
                else:
                    result["status"] = "BLOCKED"
                branch[str(target)] = result
                if all(all("geometry" in cases[str(x)].get(str(f), {}) or cases[str(x)].get(str(f), {}).get("status")=="BLOCKED" for f in (.02,.10,.25)) for x in (False,True)):
                    row["robustness_status"] = "COMPUTED"
                write_json(path, row)


def summarize():
    rows = []
    expected = []
    for beta in (.5, 0., 1.):
        for lam in (1, 0):
            for history in HISTORIES:
                for variant in ("C0", "C1", "C2", "C3", "C4"):
                    for n in TARGETS if (beta, lam) == (.5, 1) else TARGETS[:2]:
                        path = HERE / "data" / f"b{beta}-l{lam}" / str(history) / variant / f"{n}.json"
                        expected.append(str(path.relative_to(HERE)))
                        if path.exists():
                            row = json.loads(path.read_text())
                            rows.append({**row, "record": str(path.relative_to(HERE))})
    differences = []
    main = {(r["history"], r["variant"], r["n"]): r for r in rows if (r["beta"], r["lambda"]) == (.5, 1)}
    for history in HISTORIES:
        for n in TARGETS:
            a = main.get((history, "C1", n))
            b = main.get((history, "C2", n))
            if a is not None and b is not None:
                assert a["D_fraction"] == b["D_fraction"]
                differences.append({"history": history, "n": n,
                                    "F64_improvement": b["bridge_diagnostics"]["F64"] - a["bridge_diagnostics"]["F64"]})
    bootstrap = {}
    gen = rng(1, 0, 900)
    for n in TARGETS:
        values = np.array([r["F64_improvement"] for r in differences if r["n"] == n])
        if len(values) >= 2:
            means = gen.choice(values, size=(10000,len(values)), replace=True).mean(axis=1)
            bootstrap[str(n)] = {"paired_histories": len(values), "mean": float(values.mean()),
                                 "95_percentile_interval": np.quantile(means,[.025,.975]).tolist()}
    present = {row["record"] for row in rows}
    local_dependence = {}
    for variant in ("C0", "C1", "C2", "C3", "C4"):
        counts = np.zeros((2,2,2), dtype=int)
        for history in HISTORIES:
            row = main.get((history, variant, TARGETS[-1]))
            if row is not None:
                tab = np.array(row["terminal_counts"])
                for a in range(4):
                    for b in range(4):
                        xor = a ^ b
                        counts[(xor >> 1)&1, xor&1] += tab[a,b]
        local_dependence[variant] = {"disagreement_counts_s_t_D_T": counts.tolist(),
                                     "conditional_D_fractions": {(str(s)+str(t)): float(counts[s,t,0]/counts[s,t].sum())
                                                                 if counts[s,t].sum() else None
                                                                 for s in (0,1) for t in (0,1)}}
    zero_controls = []
    for lam in (0,1):
        for history in HISTORIES:
            for n in TARGETS[:2]:
                d = HERE / "data" / f"b0.0-l{lam}" / str(history)
                a, b = d/"C0"/f"{n}.npz", d/"C1"/f"{n}.npz"
                if a.exists() and b.exists():
                    with np.load(a) as aa, np.load(b) as bb:
                        identical = all(np.array_equal(aa[k],bb[k]) for k in aa.files)
                    zero_controls.append({"lambda":lam,"history":history,"n":n,"identical":identical})
                    assert identical
    paired_summary = bootstrap.get(str(TARGETS[-1]), {})
    screen = ("REFUTED" if paired_summary.get("paired_histories") == 8
              and paired_summary["95_percentile_interval"][1] < .10 else "OPEN")
    previous = json.loads((HERE/"results.json").read_text()) if (HERE/"results.json").exists() else {}
    growth_hash = previous.get("growth_code_sha256", previous.get("hashes", {}).get("MG2-03/run.py", digest(Path(__file__))))
    analyses = {}
    for key, name in (("robustness_analysis","robustness-results.json"),
                      ("geometry_analysis","geometry-results.json"),
                      ("source_history","execution-sources.json")):
        path = HERE/name
        if path.exists():
            analyses[key] = {"path":name,"sha256":digest(path)}
    robustness_report = json.loads((HERE/"robustness-results.json").read_text()) if "robustness_analysis" in analyses else {}
    robust_screen = robustness_report.get("robustness_F64_improvement_screen","OPEN")
    distinction = [f"unperturbed N={n}" for n, b in bootstrap.items()
                   if b["95_percentile_interval"][1] < 0 or b["95_percentile_interval"][0] > 0]
    for key, b in robustness_report.get("bootstrap_summary",{}).items():
        bounds = b["F64_improvement"]["95_percentile_interval"]
        if bounds[1]<0 or bounds[0]>0:
            distinction.append(key)
    g2 = {"disposition":"FAIL" if screen==robust_screen=="REFUTED" else "OPEN",
          "Q1":"COMPUTED local terminal dependence in MG2-02",
          "Q2":{"status":"COMPUTED" if distinction else "OPEN",
                "F64_intervals_excluding_zero":distinction,
                "scope":"Finite matched histories, no geometry promotion"},
          "Q3":{"growth_F64_improvement_screen":screen,
                "robustness_F64_improvement_screen":robust_screen,
                "scope":"Preregistered +0.10 benefit, G1 prerequisite separately evaluated"}}
    expensive_pending = []
    expensive_completed = []
    baselines = 0
    for history in HISTORIES:
        for variant in ("C0","C1","C2","C3","C4"):
            row = main.get((history,variant,TARGETS[-1]), {})
            for branch in ("False","True"):
                cases = row.get("robustness",{}).get(branch,{})
                baselines += int("geometry_reference" in cases.get("0.0",{}))
                for fraction in (.02,.1,.25):
                    cell = {"history":history,"variant":variant,"energy_accepted":branch=="True","fraction":fraction}
                    result = cases.get(str(fraction),{})
                    if "geometry" in result or result.get("status")=="BLOCKED":
                        expensive_completed.append({**cell,"status":result.get("status","COMPUTED")})
                    else:
                        expensive_pending.append({**cell,"status":"PENDING","reason":"Expensive geometry stage not yet executed"})
    unperturbed_pending = [{"history":h,"variant":v,"n":n} for h in HISTORIES
                           for v in ("C0","C1","C2","C3","C4") for n in TARGETS
                           if main.get((h,v,n),{}).get("full_geometry_status")!="COMPUTED"]
    metadata = {"model_id": "MG2-SPIN-GROWTH", "parent_model": "MG2-SPIN-LOCAL",
                "variants": ["C0","C1","C2","C3","C4"],
                "parameters": {"J_s": 1, "J_t": 4, "beta": [0,.5,1], "lambda": [0,1], "eta": .25},
                "sizes": TARGETS, "seeds": {"namespace": [20261220,3,1], "histories": HISTORIES,
                                           "streams": {"edge": 0, "matter":1, "gadget":2, "heatbath":3,
                                                       "schedule":4, "sampling":6, "perturbation":10}},
                "events_columns": ["a","b","gadget_0D_1T","old_a","old_b","new_state_code","attempts",
                                   "removed_energy","added_energy","heatbath_delta","total_energy"],
                "assumptions": "Dimensionless open growth; common random numbers within histories, C3 updates only new vertices.",
                "completed_growth_cells": len(rows), "expected_growth_cells": len(expected),
                "missing_growth_cells": sorted(set(expected)-present),
                "full_geometry_cells": sum(r["full_geometry_status"] == "COMPUTED" for r in rows),
                "robustness_cells": sum(r["robustness_status"] == "COMPUTED" for r in rows),
                "robustness_basic_cells": sum(r.get("robustness_basic_status") == "COMPUTED" for r in rows),
                "paired_F64": differences, "bootstrap_F64_improvement": bootstrap,
                "G2": g2, **analyses,
                "unperturbed_geometry_pending": unperturbed_pending,
                "robustness_baseline_references": baselines,
                "expensive_robustness_expected": len(expensive_completed)+len(expensive_pending),
                "expensive_robustness_completed": expensive_completed,
                "expensive_robustness_pending": expensive_pending,
                "growth_F64_improvement_screen": screen,
                "growth_code_sha256": growth_hash,
                "local_dependence": local_dependence, "beta_zero_control": zero_controls,
                "status": "OPEN" if expensive_pending or unperturbed_pending or len(rows)<len(expected) else "COMPUTED", "command": "OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py",
                "hashes": {str(p.relative_to(HERE.parent)): digest(p) for p in (HERE/"PROTOCOL.md", Path(__file__).resolve(), GEOMETRY_SOURCE, HERE.parent/"MG2-02/run.py")},
                "realizations": [{"record": r["record"], "sha256": digest(HERE/r["record"]), "snapshot_sha256": r["sha256"],
                                  "variant":r["variant"],"history":r["history"],"beta":r["beta"],"lambda":r["lambda"],"n":r["n"],
                                  "F64":r["bridge_diagnostics"]["F64"],"D_fraction":r["D_fraction"],"energy":r["energy"],
                                  "mean_distance":r["mean_distance"],"source_distance_se":r["source_distance_se"],
                                  "magnetizations":r["magnetizations"],"full_geometry_status":r["full_geometry_status"],
                                  "robustness_status":r["robustness_status"],"robustness_basic_status":r.get("robustness_basic_status","NOT_SCHEDULED")}
                                 for r in rows]}
    metadata["previous_elapsed_seconds"] = previous.get("elapsed_seconds", 0.)
    write_json(HERE / "results.json", metadata)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--main-only", action="store_true")
    parser.add_argument("--diagnostics", action="store_true")
    parser.add_argument("--robustness-basic", action="store_true")
    parser.add_argument("--budget", type=float, default=1200)
    parser.add_argument("--summarize", action="store_true")
    args = parser.parse_args()
    start = time.monotonic()
    try:
        if args.robustness_basic:
            run_basic_robustness(args.budget)
        elif args.diagnostics:
            run_diagnostics(args.budget)
        elif not args.summarize:
            run_growth(args.main_only)
    finally:
        summarize()
        result_path = HERE/"results.json"
        report = json.loads(result_path.read_text())
        report["elapsed_seconds"] = report["previous_elapsed_seconds"] + time.monotonic()-start
        write_json(result_path,report)
        print("Elapsed seconds:", time.monotonic()-start, flush=True)

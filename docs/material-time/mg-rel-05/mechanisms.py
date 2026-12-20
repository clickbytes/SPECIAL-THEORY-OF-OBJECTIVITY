"""MG-REL-05 local copy kernels, exact drift accounting and tracked D/T growth."""
from collections import Counter
from dataclasses import asdict, dataclass, replace
from itertools import combinations
from pathlib import Path
import math
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
LEGACY = HERE.parent / "mg-rel-04"
sys.path.insert(0, str(LEGACY))
import successor as mg4

GENERATIONS = (3, 4, 5, 6, 7)
TARGETS = (174, 1038, 6222, 37326, 223950)
ALL_GENERATIONS = tuple(range(3,10))


def targets_through(gmax):
    if gmax not in ALL_GENERATIONS:
        raise ValueError("Supported growth checkpoints are g3..g9")
    return tuple(2+4*(6**g-1)//5 for g in ALL_GENERATIONS if g<=gmax)


KERNELS = ("candidate", "balanced", "identity", "plus", "minus", "zero")
MATCHES = ("shuffle", "age_shuffle")
REFERENCES = ("pure_t", "pure_d")
LATTICE = 12  # Exact common denominator of reciprocal line degrees 1,2,3,4.
LAZY = .25


def basis_points(percent):
    if isinstance(percent, bool) or not isinstance(percent, (int, float)) or not math.isfinite(percent):
        raise ValueError("Parameter must be a finite percentage")
    value = round(100*percent)
    if not 0 <= value <= 10000 or not math.isclose(value,100*percent,rel_tol=0,abs_tol=1e-8):
        raise ValueError("Percentage must be between 0 and 100 at basis-point resolution")
    return value


@dataclass(frozen=True)
class Task:
    family: int
    history: int
    root: int
    q: int | float = 50
    a: int | float = 25  # T -> D flip probability after rejecting inheritance, percent.
    b: int | float = 25  # D -> T flip probability after rejecting inheritance, percent.
    kernel: str = "candidate"
    match_kernel: str | None = None
    grammar: str = "TD"
    schedule: str = "uniform_edge"
    initial_graph: str = "single_edge"

    def __post_init__(self):
        if self.family not in (50, 51, 52):
            raise ValueError("MG5 fresh families are 50,51,52")
        start = {50: 201, 51: 301, 52: 401}[self.family]
        if not start <= self.history <= ({50: 208, 51: 399, 52: 499}[self.family]):
            raise ValueError("History outside its reserved family range")
        if self.root not in (0, 1):
            raise ValueError("Root must be binary")
        for field in ("q", "a", "b"):
            value = basis_points(getattr(self,field))
            object.__setattr__(self,field,value//100 if value%100 == 0 else value/100)
        if self.kernel not in KERNELS + MATCHES + REFERENCES:
            raise ValueError("Unknown local kernel")
        if self.kernel in MATCHES and self.match_kernel not in KERNELS:
            raise ValueError("Matched control must name its stochastic source kernel")
        if self.kernel not in MATCHES and self.match_kernel is not None:
            raise ValueError("match_kernel is only meaningful for matched controls")
        if self.kernel in REFERENCES and self.root != int(self.kernel == "pure_d"):
            raise ValueError("Pure reference uses corresponding root tag")
        if not self.grammar or any(not (ch.isalnum() or ch in "_-") for ch in self.grammar):
            raise ValueError("Grammar ID must be a nonempty safe identifier")
        if self.schedule not in ("uniform_edge", "synchronous_generation"):
            raise ValueError("Unknown parent schedule")
        if self.initial_graph not in ("single_edge", "path_2", "triangle"):
            raise ValueError("Unknown initial graph")

    @property
    def key(self):
        suffix = f"-{self.match_kernel}" if self.match_kernel else ""
        base=(f"f{self.family}-h{self.history}-r{self.root}-q{basis_points(self.q):05}-"
                f"a{basis_points(self.a):05}-b{basis_points(self.b):05}-"
                f"{self.grammar}")
        if self.schedule != "uniform_edge" or self.initial_graph != "single_edge":
            base += f"-sched-{self.schedule}-init-{self.initial_graph}"
        return base+f"-{self.kernel}{suffix}"

    @property
    def source(self):
        if self.kernel not in MATCHES:
            raise ValueError("Only matched controls have source tasks")
        return replace(self, kernel=self.match_kernel, match_kernel=None)

    @property
    def model_word(self):
        # Equal across paired kernels. Grammar string is encoded separately in the RNG.
        q,a,b = (basis_points(p) for p in (self.q,self.a,self.b))
        return 10_000_000 + 2*((10001*q+a)*10001+b)+self.root

    def as_dict(self):
        data=asdict(self)
        if self.schedule == "uniform_edge": data.pop("schedule")
        if self.initial_graph == "single_edge": data.pop("initial_graph")
        return data


# Stable words, no Python hash randomization. Pairing is deliberately shared across
# grammar alternatives in the growth streams. Diagnostic grammar codes are explicit.
def grammar_word(name):
    if name in ("TD", "A"):
        return 0
    if name in ("B", "C"):
        return {"A": 1, "B": 2, "C": 3}[name]
    raise ValueError("Reserve an explicit grammar RNG word before running a new ID")


def rng(task, stream, diagnostic=False):
    words = [20261222, task.family, task.history, int(stream)]
    if diagnostic:
        words.extend((task.model_word, grammar_word(task.grammar)))
    return np.random.default_rng(np.random.SeedSequence(words))


@dataclass(frozen=True)
class Grammar:
    name: str
    zero: tuple
    one: tuple

    def __post_init__(self):
        for edges in (self.zero, self.one):
            if len(edges) != 6 or len({tuple(sorted(e)) for e in edges}) != 6:
                raise ValueError("Each grammar patch must have six distinct undirected edges")
            if any(len(e) != 2 or e[0] == e[1] or min(e) < 0 or max(e) > 5 for e in edges):
                raise ValueError("Patch uses six vertices with terminal IDs 0,1")
            degree = Counter(v for e in edges for v in e)
            if degree[0] != 1 or degree[1] != 1 or sorted(degree[v] for v in range(2, 6)) != [2, 2, 3, 3]:
                raise ValueError("Patch must preserve terminal degree and internal 2,2,3,3")
            if any(degree[e[1] if e[0] in (0, 1) else e[0]] != 3 for e in edges if 0 in e or 1 in e):
                raise ValueError("Each terminal must attach to internal degree-three vertex")
            seen = {0}
            while True:
                reached = seen | {v for e in edges if any(v in seen for v in e) for v in e}
                if reached == seen:
                    break
                seen = reached
            if len(seen) != 6:
                raise ValueError("Patch must be connected")

    def patch(self, tag):
        return self.one if tag else self.zero


TD = Grammar("TD", tuple(mg4.run.GADGETS["T"][0]), tuple(mg4.run.GADGETS["D"][0]))


def acceptance(kernel, k_e, k_f):
    """Acceptance of uniform neighbor proposal, preserving MG4 draw order."""
    if kernel == "candidate":
        return 1.0
    if kernel == "balanced":
        return min(1.0, k_e/k_f)
    if kernel == "identity":
        return 0.0
    if kernel == "plus":
        return LAZY
    if kernel == "minus":
        return LAZY*k_e/k_f
    if kernel == "zero":
        return LAZY*(1+k_e/k_f)/2
    raise ValueError(kernel)


def offdiag(kernel, k_e, k_f):
    return acceptance(kernel, k_e, k_f)/k_e


def cross_masses(kernel, u, v, balanced):
    """U,V on a graph, from candidate directional mismatch fluxes u,v."""
    if kernel == "candidate":
        return u, v
    if kernel == "balanced":
        return balanced, balanced
    if kernel == "identity":
        return 0., 0.
    if kernel == "plus":
        return LAZY*u, LAZY*v
    if kernel == "minus":
        return LAZY*v, LAZY*u
    if kernel == "zero":
        return LAZY*(u+v)/2, LAZY*(u+v)/2
    raise ValueError(kernel)


def drift_terms(q, a, b, x, u, v, M):
    """Exact conditional mean Δactive share, including asymmetric copy gating."""
    factor = 6*(1-q)/(M+5)
    innovation = a*(1-x)-b*x
    normalized = (1-(a+b)/2)*(u-v)
    gate = (b-a)*(u+v)/2
    copy = (1-a)*u-(1-b)*v
    assert math.isclose(copy, normalized+gate, abs_tol=1e-14)
    return dict(innovation=factor*innovation, copy=factor*copy,
                normalized_copy=factor*normalized, asymmetric_copy_gate=factor*gate)


def identity_expected(root, q, a, b, t, initial_m=1):
    if a+b == 0:
        return float(root)
    fixed = a/(a+b)
    gap = math.prod(1-6*(1-q)*(a+b)/(6+5*j+initial_m-1) for j in range(t))
    return fixed+(root-fixed)*gap


def age_bin(age):
    if age < 1:
        raise ValueError("Parent-edge age starts at 1")
    return int(age).bit_length()-1


class TrackedGraph:
    """MG4 oriented-list grammar with integer directional interface accounting."""

    def __init__(self, root, grammar=TD, initial_graph="single_edge"):
        self.grammar = grammar
        if initial_graph == "single_edge":
            self.edges = [(0,1)]; self.n=2; self.initial_n=2; self.initial_m=1
        elif initial_graph == "path_2":
            self.edges = [(0,1),(1,2)]; self.n=3; self.initial_n=3; self.initial_m=2
        elif initial_graph == "triangle":
            self.edges = [(0,1),(1,2),(0,2)]; self.n=3; self.initial_n=3; self.initial_m=3
        else: raise ValueError("Unknown initial graph")
        self.tags = {e:root for e in self.edges}
        self.edge_birth = {e:0 for e in self.edges}
        self.vertex_birth = [0]*self.n
        self.vertex_tags = [-1]*self.n
        self.incident = [set() for _ in range(self.n)]
        for edge in self.edges:
            for v in edge: self.incident[v].add(edge)
        self.t = 0
        self.d_count = root*len(self.edges)
        self.degree_weighted_D = sum((len(self.incident[u])+len(self.incident[v])-2)*root for u,v in self.edges)
        self.counts = Counter()  # integer units for fluxes; pair counts unscaled
        initial_edges=set(self.edges)
        for edge in self.edges:
            for other in self.neighbors(edge):
                if other in initial_edges and edge < other:
                    self._update_pair(edge,other,1)

    def neighbors(self, edge):
        u, v = edge
        return (self.incident[u] | self.incident[v]) - {edge}

    def line_degree(self, edge):
        return len(self.incident[edge[0]]) + len(self.incident[edge[1]]) - 2

    def _pair_values(self, e, f):
        if self.tags[e] == self.tags[f]:
            return {"adjacent": 1}
        te, de = (e, f) if self.tags[e] == 0 else (f, e)
        k_t, k_d = self.line_degree(te), self.line_degree(de)
        wt, wd = LATTICE//k_t, LATTICE//k_d
        out = dict(adjacent=1, unlike=1, u=wt, v=wd, symmetric=min(wt, wd))
        if wt == wd:
            return out
        out["qualifying"] = 1
        shared = te[0] if te[0] in de else te[1]
        opposite_t = te[1] if te[0] == shared else te[0]
        opposite_d = de[1] if de[0] == shared else de[0]
        h = wt-wd
        if opposite_t < self.initial_n or opposite_d < self.initial_n:
            out["boundary"] = h
        elif self.vertex_tags[shared] == 0:
            assert h > 0
            out["positive"] = h
        else:
            assert self.vertex_tags[shared] == 1 and h < 0
            out["negative"] = -h
        return out

    def _update_pair(self, e, f, sign):
        for name, value in self._pair_values(e, f).items():
            self.counts[name] += sign*value

    @property
    def delta(self):
        return (self.counts["u"]-self.counts["v"])/(LATTICE*len(self.edges))

    def masses(self, kernel="candidate"):
        M = LATTICE*len(self.edges)
        return cross_masses(kernel, self.counts["u"]/M, self.counts["v"]/M, self.counts["symmetric"]/M)

    def parent_age(self, index):
        return self.t+1-self.edge_birth[self.edges[index]]

    def snapshot_arrays(self, events=(), event_edges=(), event_ages=(), event_parent_tags=(), event_parent_edges=()):
        """Return version-1 ordered graph arrays and aligned event history."""
        edges = np.asarray(self.edges, dtype="<i8").reshape((-1, 2))
        tags = np.asarray([self.tags[e] for e in self.edges], dtype="u1")
        edge_birth = np.asarray([self.edge_birth[e] for e in self.edges], dtype="<i8")
        arrays = dict(edges=edges, tags=tags, edge_birth=edge_birth,
                      vertex_birth=np.asarray(self.vertex_birth, dtype="<i8"),
                      vertex_tags=np.asarray(self.vertex_tags, dtype="i1"),
                      events=np.asarray(events, dtype="u1"),
                      event_edges=np.asarray(event_edges, dtype="<i8"),
                      event_ages=np.asarray(event_ages, dtype="<i8"),
                      event_parent_tags=np.asarray(event_parent_tags, dtype="i1"),
                      event_parent_edges=np.asarray(event_parent_edges, dtype="<i8").reshape((-1,2)))
        if not (len(arrays["events"]) == len(arrays["event_edges"]) == len(arrays["event_ages"]) == len(arrays["event_parent_tags"]) == len(arrays["event_parent_edges"]) == self.t):
            raise ValueError("Event metadata must cover every completed replacement")
        return arrays

    def replace(self, index, birth):
        e = self.edges[index]
        old = self.tags[e]
        k = self.line_degree(e)
        for f in self.neighbors(e):
            self._update_pair(e, f, -1)
        old_degrees = [len(self.incident[v]) for v in e]
        for v in e:
            self.incident[v].remove(e)
        self.edges[index] = self.edges[-1]
        self.edges.pop()
        del self.tags[e]
        del self.edge_birth[e]
        patch, next_n = mg4.run.insert(e, self.grammar.patch(birth), self.n)
        self.t += 1
        self.incident.extend(set() for _ in range(next_n-self.n))
        self.vertex_tags.extend([birth]*(next_n-self.n))
        self.vertex_birth.extend([self.t]*(next_n-self.n))
        self.edges.extend(patch)
        for child in patch:
            self.tags[child] = birth
            self.edge_birth[child] = self.t
            for v in child:
                self.incident[v].add(child)
        assert old_degrees == [len(self.incident[v]) for v in e]
        patch_set = set(patch)
        for child in patch:
            for f in self.neighbors(child):
                if f not in patch_set or child < f:
                    self._update_pair(child, f, 1)
        self.d_count += 6*birth-old
        self.degree_weighted_D += (k+16)*birth-k*old
        self.n = next_n

    def frozen_intervention(self, q, a, b):
        share = self.d_count/len(self.edges)
        M = len(self.edges)
        offdiag_rate = 0. if M == 1 else LAZY
        result = {}
        for kernel in KERNELS:
            u, v = self.masses(kernel)
            result[kernel] = dict(U=u, V=v, delta=u-v, drift=drift_terms(q,a,b,share,u,v,M))
            if kernel in ("plus", "minus", "zero"):
                result[kernel]["mean_offdiagonal_probability"] = offdiag_rate
        assert math.isclose(result["plus"]["delta"], LAZY*self.delta, abs_tol=1e-14)
        assert math.isclose(result["minus"]["delta"], -LAZY*self.delta, abs_tol=1e-14)
        assert result["zero"]["delta"] == 0
        return result

    def verify(self, detailed=True):
        """Independent star-based reconstruction of exact flux and age masses."""
        n0=self.initial_n; m0=self.initial_m
        assert len(self.edges) == len(self.tags) == len(self.edge_birth) == m0+5*self.t
        assert self.n == n0+4*self.t and self.d_count == sum(self.tags.values())
        assert all(1 <= len(s) <= 3 for s in self.incident)
        assert sum(self.line_degree(e)*self.tags[e] for e in self.edges) == self.degree_weighted_D
        totals = Counter()
        by_degree = Counter()
        by_age = Counter()
        for shared, incident in enumerate(self.incident):
            m = len(incident)
            for e, f in combinations(sorted(incident), 2):
                totals["adjacent"] += 1
                if self.tags[e] == self.tags[f]:
                    continue
                totals["unlike"] += 1
                te, de = (e, f) if self.tags[e] == 0 else (f, e)
                ot = te[1] if te[0] == shared else te[0]
                od = de[1] if de[0] == shared else de[0]
                dt, dd = len(self.incident[ot]), len(self.incident[od])
                wt, wd = LATTICE//(m+dt-2), LATTICE//(m+dd-2)
                totals.update(u=wt, v=wd, symmetric=min(wt, wd))
                if dt == 2 and shared >= 2:
                    assert self.vertex_tags[shared] == 0 and self.edge_birth[te] == self.vertex_birth[shared]
                if dd == 2 and shared >= 2:
                    assert self.vertex_tags[shared] == 1 and self.edge_birth[de] == self.vertex_birth[shared]
                h = wt-wd
                if h == 0:
                    continue
                totals["qualifying"] += 1
                group = "boundary" if ot < self.initial_n or od < self.initial_n else ("positive" if self.vertex_tags[shared] == 0 else "negative")
                if group == "positive":
                    assert h > 0
                if group == "negative":
                    assert h < 0
                totals[group] += -h if group == "negative" else h
                if detailed:
                    by_degree[f"m{m}-T{dt}-D{dd}:count"] += 1
                    by_degree[f"m{m}-T{dt}-D{dd}:signed_units"] += h
                    at, ad = self.t+1-self.edge_birth[te], self.t+1-self.edge_birth[de]
                    key = f"T{age_bin(at)}-D{age_bin(ad)}"
                    by_age[key+":count"] += 1
                    by_age[key+":signed_units"] += h
        for key in set(totals) | set(self.counts):
            assert totals[key] == self.counts[key], (key, totals[key], self.counts[key])
        M = len(self.edges)
        p, q, boundary = (totals[k]/LATTICE for k in ("positive", "negative", "boundary"))
        assert math.isclose((p-q+boundary)/M, self.delta, abs_tol=1e-14)
        if self.t:
            assert abs(self.delta) <= (4*self.t/6+4/3)/M+1e-14
        return dict(unlike_pairs=totals["unlike"], adjacent_pairs=totals["adjacent"],
                    qualifying_pairs=totals["qualifying"], positive_mass=p, negative_mass=q, boundary_mass=boundary,
                    normalized_absolute_mass=(p+q)/M, cancellation_ratio=abs(p-q)/(p+q) if p+q else None,
                    U=totals["u"]/(LATTICE*M), V=totals["v"]/(LATTICE*M), delta=self.delta,
                    degree_classes=dict(by_degree), age_classes=dict(by_age), degree_weighted_D=self.degree_weighted_D,
                    degree_weighted_total=16*self.t)

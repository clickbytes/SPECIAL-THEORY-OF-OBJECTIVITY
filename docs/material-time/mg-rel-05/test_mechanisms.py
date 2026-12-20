"""Exhaustive small conditional cases and microscopic compatibility tests."""
from dataclasses import replace
from itertools import product
import numpy as np
import mechanisms as m
import runner as r


def matrix(edges, kernel):
    n = len(edges)
    neighbors = [[j for j,f in enumerate(edges) if i!=j and set(e)&set(f)] for i,e in enumerate(edges)]
    K = np.zeros((n,n))
    for i,adjacent in enumerate(neighbors):
        for j in adjacent:
            K[i,j] = m.offdiag(kernel,len(adjacent),len(neighbors[j]))
        K[i,i] = 1-K[i].sum()
    return K


def small_graphs():
    yield [(0,1)]
    for first in (0,1):
        graph = m.TrackedGraph(0)
        graph.replace(0,first)
        yield graph.edges.copy()
        for selected,second in product(range(6),(0,1)):
            graph = m.TrackedGraph(0)
            graph.replace(0,first)
            graph.replace(selected,second)
            yield graph.edges.copy()


def test_exhaustive_small_graph_labelings():
    # 1 root, both one-step gadgets, all 24 two-step edge/type choices;
    # all binary edge-label assignments even when impossible genealogically.
    configs = 0
    for edges in small_graphs():
        M = len(edges)
        labels = ((np.arange(2**M)[:,None] >> np.arange(M)) & 1).astype(float)
        x = labels.mean(axis=1)
        matrices = {k:matrix(edges,k) for k in m.KERNELS}
        for K in matrices.values():
            np.testing.assert_allclose(K.sum(axis=1),1,atol=1e-14)
            assert np.min(K) >= -1e-14
        for k in ("balanced","identity","zero"):
            np.testing.assert_allclose(matrices[k],matrices[k].T,atol=1e-14)
        rates = [1-np.trace(matrices[k])/M for k in ("plus","minus","zero")]
        np.testing.assert_allclose(rates,0 if M==1 else .25,atol=1e-14)
        base = (labels@matrices["candidate"].T-labels).mean(axis=1)
        predictions = {"plus":.25*base,"minus":-.25*base,"zero":np.zeros(len(labels))}
        for kernel,K in matrices.items():
            a_neighbor = labels@K.T
            U = ((1-labels)*a_neighbor).mean(axis=1)
            V = (labels*(1-a_neighbor)).mean(axis=1)
            if kernel in predictions:
                np.testing.assert_allclose(U-V,predictions[kernel],atol=1e-14)
            if kernel in ("balanced","zero","identity"):
                np.testing.assert_allclose(U,V,atol=1e-14)
            for a,b in ((.05,.45),(.125,.375),(.25,.25),(.375,.125),(.45,.05),(0,0),(0,.5),(.5,0)):
                # Exact conditional expectation using parent-specific flip before copy.
                eps = np.where(labels>0,b,a)
                q = .50
                birth = q*labels+(1-q)*(eps*(1-labels)+(1-eps)*a_neighbor)
                exact = ((M*x[:,None]-labels+6*birth)/(M+5)).mean(axis=1)-x
                copy = (1-a)*U-(1-b)*V
                np.testing.assert_allclose(copy,(1-(a+b)/2)*(U-V)+(b-a)*(U+V)/2,atol=1e-14)
                formula = 6*(1-q)/(M+5)*(a*(1-x)-b*x+copy)
                np.testing.assert_allclose(exact,formula,atol=1e-14)
        configs += len(labels)
    assert configs == 2+2*64+24*2048


def test_new_seed_namespace_and_exact_mg4_rule(monkeypatch):
    targets = (6,10,14,18,22,26)
    for root in (0,1):
        for kernel in ("candidate","balanced","identity"):
            task=m.Task(50,201,root,kernel=kernel)
            monkeypatch.setattr(m.mg4,"rng",lambda rep,stream,model=None:m.rng(task,stream))
            old=list(m.mg4.growth((50,25),root,201,kernel,targets=targets))
            new=list(r.growth(task,targets))
            for (n0,edges0,events0,local0),(n1,edges1,events1,ages1,local1) in zip(old,new):
                assert n0==n1 and edges0==edges1
                np.testing.assert_array_equal(events0,events1)
                assert local0["active_D_count"]==local1["active_D_count"]
                assert abs(local0["delta"]-local1["delta"])<1e-12
                assert abs(local0["cumulative_drift"]["innovation"]-local1["cumulative_drift"]["innovation"])<1e-12
                assert abs(local0["cumulative_drift"]["interface"]-local1["cumulative_drift"]["copy"])<1e-12
                np.testing.assert_array_equal(ages1,r.schedule_ages(task,len(events1)))
    for family,history in ((50,201),(51,301),(52,401)):
        task=m.Task(family,history,0)
        seeds=[int(m.rng(task,i).integers(2**63)) for i in range(6)]
        assert len(set(seeds))==len(seeds)
    assert len({int(m.rng(m.Task(f,h,0),0).integers(2**63)) for f,h in ((50,201),(51,301),(52,401))})==3
    fractional=m.Task(50,201,0,a=12.5,b=37.5)
    assert fractional.key.endswith("q05000-a01250-b03750-TD-candidate")
    assert fractional.as_dict()["a"]==12.5 and fractional.as_dict()["b"]==37.5
    assert isinstance(fractional.model_word,int)
    assert int(m.rng(fractional,703,diagnostic=True).integers(2**63)) != int(m.rng(m.Task(50,201,0),703,diagnostic=True).integers(2**63))
    assert m.targets_through(7)==m.TARGETS
    assert m.targets_through(9)[-2:] == tuple(2+4*(6**g-1)//5 for g in (8,9))


def test_absorbing_identity_and_age_matching(tmp_path):
    targets=(6,14,30,50,82)
    for root in (0,1):
        for kernel in m.KERNELS:
            for q,a,b in ((100,50,50),(50,0,0),(50,0,50) if root==0 else (50,50,0)):
                task=m.Task(50,202,root,q=q,a=a,b=b,kernel=kernel)
                for _,_,events,_,local in r.growth(task,targets):
                    assert np.all(events==root)
                    assert local["active_D_share"]==root and local["delta"]==0
    task=m.Task(50,202,0,kernel="candidate")
    candidate=list(r.growth(task,targets))[-1]
    for kernel in m.MATCHES:
        match=replace(task,kernel=kernel,match_kernel="candidate")
        sequence,strata=r.make_matched_sequence(match,candidate[2],targets)
        replay=list(r.growth(match,targets,sequence))[-1]
        np.testing.assert_array_equal(replay[2],sequence)
        np.testing.assert_array_equal(replay[3],candidate[3])
        start=0
        for n in targets:
            stop=r.event_count(n)
            assert sequence[start:stop].sum()==candidate[2][start:stop].sum()
            if kernel=="age_shuffle":
                bins=np.array([m.age_bin(int(age)) for age in candidate[3][start:stop]])
                for k in np.unique(bins):
                    assert sequence[start:stop][bins==k].sum()==candidate[2][start:stop][bins==k].sum()
            start=stop
        path=tmp_path/f"{kernel}.npy"
        r.atomic_sequence(path,sequence,dict(strata=strata))
        np.testing.assert_array_equal(sequence,r.load_sequence(path))
    identity0=list(r.growth(replace(task,kernel="identity"),targets))[-1]
    identity1=list(r.growth(replace(task,kernel="identity",root=1),targets))[-1]
    np.testing.assert_array_equal(identity0[2],1-identity1[2])
    for t in (0,1,7,30):
        assert np.isclose(m.identity_expected(0,.5,.25,.25,t)+m.identity_expected(1,.5,.25,.25,t),1)
        assert m.identity_expected(0,.5,0,.5,t)==0
        assert m.identity_expected(1,.5,.5,0,t)==1


def test_grammar_alternative_and_structural_identities():
    C=((0,2),(1,3),(2,3),(2,4),(3,5),(4,5))
    grammar=m.Grammar("B",m.TD.zero,C)
    graph=m.TrackedGraph(0,grammar)
    for index,birth in ((0,1),(3,0),(4,1),(6,0)):
        before=graph.degree_weighted_D-16/5*graph.d_count
        e=graph.edges[index]
        old,k=graph.tags[e],graph.line_degree(e)
        graph.replace(index,birth)
        after=graph.degree_weighted_D-16/5*graph.d_count
        assert np.isclose(after-before,(k-16/5)*(birth-old))
        graph.verify()
        frozen=graph.frozen_intervention(.5,.125,.375)
        assert np.isclose(frozen["plus"]["delta"],.25*graph.delta)
        assert np.isclose(frozen["minus"]["delta"],-.25*graph.delta)
        assert frozen["zero"]["delta"]==0


def test_snapshot_metadata_and_schedule_variant_sizes():
    import runner as r
    baseline=m.Task(50,201,0)
    assert baseline.key=="f50-h201-r0-q05000-a02500-b02500-TD-candidate"
    assert "schedule" not in baseline.as_dict() and "initial_graph" not in baseline.as_dict()
    for initial in ("single_edge","path_2","triangle"):
        for schedule in ("uniform_edge","synchronous_generation"):
            task=m.Task(50,201,0,initial_graph=initial,schedule=schedule)
            pairs=r.targets_for_initial(3,initial)
            result=list(r.growth(task,tuple(n for _,n in pairs)))
            n,edges,events,ages,local=result[-1]
            n0,m0={"single_edge":(2,1),"path_2":(3,2),"triangle":(3,3)}[initial]
            assert n==n0+4*m0*(6**3-1)//5
            arrays=local["_snapshot_arrays"]
            assert arrays["edges"].shape==(len(edges),2)
            assert arrays["event_parent_edges"].shape==(len(events),2)
            assert len(arrays["events"])==len(ages)==len(events)
            if schedule=="synchronous_generation":
                # Each frozen pass replaces each starting edge exactly once.
                sizes=[m0,6*m0,36*m0]
                offset=0
                for size in sizes:
                    parents=[tuple(e) for e in arrays["event_parent_edges"][offset:offset+size]]
                    assert len(parents)==len(set(parents))==size
                    offset+=size
                assert offset==len(events)


def test_synchronous_first_two_passes_match_independent_reference():
    import runner as r
    task=m.Task(50,201,0,kernel="pure_t",schedule="synchronous_generation")
    graph=m.TrackedGraph(task.root,initial_graph=task.initial_graph)
    for _pass in range(2):
        parents=sorted(graph.edges)
        births=[0 for _ in parents]  # independent pure-T rule
        index={edge:i for i,edge in enumerate(graph.edges)}
        for edge,birth in zip(parents,births):
            i=index[edge]; last=graph.edges[-1]
            if last!=edge: index[last]=i
            del index[edge]
            graph.replace(i,birth)
    target=2+4*(1+6)
    n,edges,events,ages,local=list(r.growth(task,(target,)))[-1]
    assert m.mg4.run.hash_edges(edges)==m.mg4.run.hash_edges(graph.edges)
    assert len(events)==7 and np.all(events==0)
    assert np.all(local["_snapshot_arrays"]["event_ages"]==1)


def test_matched_shuffle_preserves_exact_initial_graph_blocks():
    import runner as r
    task=m.Task(50,202,0,kernel="shuffle",match_kernel="candidate",initial_graph="path_2")
    events=np.asarray([0,1,1,0,1,0,0,1,1,0,1,0,1],dtype=np.uint8)
    shuffled,blocks=r.make_matched_sequence(task,events,(3+4*len(events),))
    assert len(shuffled)==len(events) and int(shuffled.sum())==int(events.sum())
    assert [(b["start"],b["stop"],b["D_count"]) for b in blocks]==[(0,13,int(events.sum()))]
    age_events=np.resize(events,14)
    for schedule in ("uniform_edge","synchronous_generation"):
        age_task=m.Task(50,202,0,kernel="age_shuffle",match_kernel="candidate",
                        initial_graph="path_2",schedule=schedule)
        ages=r.schedule_ages(age_task,len(age_events))
        aged,age_blocks=r.make_matched_sequence(age_task,age_events,(3+4*len(age_events),))
        assert int(aged.sum())==int(age_events.sum())
        assert sum(b["count"] for b in age_blocks)==len(age_events)
        if schedule=="synchronous_generation":
            assert np.all(ages==1) and len(age_blocks)==1

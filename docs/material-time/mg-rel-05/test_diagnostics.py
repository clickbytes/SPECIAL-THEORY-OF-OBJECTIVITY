"""Read-only A4 gate compatibility and fixed-plan checks; no diagnostic solves."""
from dataclasses import replace
import diagnostics as d
import mechanisms as m
import runner as r
import depth as archived_depth
import summarize as archived_summary


def test_fixed_plan_independent_of_cheap_results():
    tasks=[]
    for rep in range(201,209):
        tasks.extend((m.Task(50,rep,0,kernel="pure_t"),m.Task(50,rep,1,kernel="pure_d")))
        for root in (0,1):
            for k in ("candidate","balanced","identity","shuffle"):
                tasks.append(m.Task(50,rep,root,kernel=k,match_kernel="candidate" if k=="shuffle" else None))
    cells=list(d.planned_cells(tasks))
    assert len(tasks)==80
    assert len(cells)==len(set(cells))==752
    assert sum(c[0].kernel=="pure_t" for c in cells)==32
    assert sum(c[2]=="random" for c in cells)==144


def test_native_gate_matches_archived_a4(monkeypatch):
    # Use immutable prior rows only. Changing the path resolver does not run any
    # diagnostics or alter the frozen prior module or its evidence.
    legacy=m.mg4
    def old_folder(task, rep):
        if task.kernel in ("pure_t","pure_d"):
            return legacy.folder(None,task.root,rep,task.kernel)
        return legacy.folder((50,25),task.root,rep,task.kernel)
    # New Task validation reserves new history IDs. Map by replacing the legacy
    # file lookup index while retaining a valid new Task schema.
    for rep in (121,122,126):
        monkeypatch.setattr(r,"cheap_path",lambda task,g,tag,_rep=rep:old_folder(task,_rep)/f"g{g}-{tag}.json")
        monkeypatch.setattr(d,"depth_path",lambda task,g,tag,kind,_rep=rep:old_folder(task,_rep)/f"g{g}-{tag}-{kind}.json")
        task=m.Task(50,201,0)
        for root in (0,1):
            for branch in ("candidate","balanced","identity","shuffle"):
                t=replace(task,root=root,kernel=branch,match_kernel="candidate" if branch=="shuffle" else None)
                assert d.cheap_gate(t)==archived_summary.gate((50,25),root,rep,branch)
                assert d.full_gate(t)==archived_depth.full_gate((50,25),root,rep,branch)

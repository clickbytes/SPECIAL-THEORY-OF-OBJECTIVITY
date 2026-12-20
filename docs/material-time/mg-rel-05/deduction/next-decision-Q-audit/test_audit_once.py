from collections import Counter
import pytest
from audit_once import summarize


def test_native_decision_parity_and_one_visit():
    statuses=["COMPUTED","STALE","CORRUPT","PENDING","BLOCKED","FAILED","UNVERIFIED_MODES","COMPUTED"]
    rows=[dict(id=str(i),experiments=["E1","E4"] if i%2 else ["E3"]) for i in range(len(statuses))]
    calls=Counter()
    def state(row,revision):
        assert revision=="pinned"
        calls[row["id"]]+=1
        return dict(status=statuses[int(row["id"])],reason="fixture")
    def check(row):
        return row["id"]!="7"
    audit,report=summarize(rows,"pinned",state,check,"plan")
    assert set(calls.values())=={1}
    expected=[]
    checked=0
    for i,status in enumerate(statuses):
        if status=="COMPUTED":
            try:
                if not check(rows[i]):
                    raise AssertionError()
                checked+=1
            except Exception as exc:
                expected.append(dict(id=str(i),error=repr(exc)))
        elif status in ("STALE","CORRUPT"):
            expected.append(dict(id=str(i),status=status,reason="fixture"))
    expected_by={f"E{i}":dict(Counter(statuses[int(r["id"])] for r in rows if f"E{i}" in r["experiments"]))
                 for i in range(1,8)}
    assert audit==dict(checked=checked,errors=expected)
    assert report==dict(pilot_tasks=len(rows),counts=dict(Counter(statuses)),by_experiment=expected_by,
                        confirm="NOT_RELEASED",blind="NOT_RELEASED",plan_sha256="plan")


def test_duplicate_ids_rejected():
    with pytest.raises(ValueError,match="duplicate"):
        summarize([{"id":"a"},{"id":"a"}],"x",lambda *_:None,lambda _:True,"p")

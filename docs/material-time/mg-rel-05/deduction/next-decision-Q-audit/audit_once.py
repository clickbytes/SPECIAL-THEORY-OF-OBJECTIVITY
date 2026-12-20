"""Read-only verified single-pass coverage report for a drained task set."""
from collections import Counter


def summarize(rows, revision, state, check_output, plan_sha256):
    ids=[row["id"] for row in rows]
    if len(set(ids))!=len(ids):
        raise ValueError("duplicate task IDs")
    counts=Counter()
    experiments={f"E{i}":Counter() for i in range(1,8)}
    errors=[]
    checked=0
    for row in rows:
        current=state(row,revision)
        status=current["status"]
        counts[status]+=1
        for experiment in row["experiments"]:
            experiments[experiment][status]+=1
        if status=="COMPUTED":
            try:
                assert check_output(row)
                checked+=1
            except Exception as exc:
                errors.append(dict(id=row["id"],error=repr(exc)))
        elif status in ("STALE","CORRUPT"):
            errors.append(dict(id=row["id"],status=status,reason=current.get("reason")))
    report=dict(pilot_tasks=len(rows),counts=dict(counts),
                by_experiment={name:dict(values) for name,values in experiments.items()},
                confirm="NOT_RELEASED",blind="NOT_RELEASED",plan_sha256=plan_sha256)
    return dict(checked=checked,errors=errors),report

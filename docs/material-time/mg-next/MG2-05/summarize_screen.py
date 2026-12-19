"""Descriptive analysis of the frozen conditional heat-bath screen."""
import collections
import hashlib
import itertools
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).parent
rows=[json.loads(path.read_text()) for path in sorted((HERE/"data").glob("*.json"))]
models=["D","T"]
sizes=[174,1038,6222]
betas=[.1,.2,.4,.6,.8,1.,1.2,1.6,2.]
status=collections.Counter(row["status"] for row in rows)
attempts=collections.Counter((a["warmup"],a["passed"]) for r in rows for a in r["attempts"])
failures=collections.Counter()
for row in rows:
    a=row["attempts"][-1]
    if not a["passed"]:
        if any(x is None or x>1.1 for x in a["split_rhat"]):
            failures["split_Rhat"]+=1
        if any(x is None or x<20 for c in a["chains"] for x in c["effective_samples"]):
            failures["ESS"]+=1

def stats(numeric):
    valid=[x for x in numeric if x is not None]
    if not valid:
        return None
    return {"count":len(valid),"mean":float(np.mean(valid)),"min":float(min(valid)),"max":float(max(valid))}

groups=[]
for model,n,beta in itertools.product(models,sizes,betas):
    cell=[r for r in rows if (r["model"],r["n"],r["beta"])==(model,n,beta)]
    pass_rows=[r["attempts"][-1] for r in cell if r["status"]=="COMPUTED"]
    groups.append(dict(model=model,n=n,beta=beta,status=dict(collections.Counter(r["status"] for r in cell)),
                       missing=4-len(cell),
                       quantities={k:[stats([a["observables"][k][j] for a in pass_rows]) for j in range(2)]
                                   for k in ["magnetization","abs_magnetization","susceptibility","binder"]},
                       xi_over_L=[stats([a["correlation"]["xi_over_L"][j] for a in pass_rows]) for j in range(2)],
                       xi_unavailable=[sum(a["correlation"]["xi_over_L"][j] is None for a in pass_rows) for j in range(2)]))
out=dict(status=dict(status),attempt_counts={f"{k[0]}_{k[1]}":v for k,v in attempts.items()},
         terminal_failure_reasons=dict(failures),total_cells=len(rows),missing=216-len(rows),groups=groups,
         analysis_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
(HERE/"screen-summary.json").write_text(json.dumps(out,indent=2)+"\n")
print(out["status"],out["attempt_counts"],out["terminal_failure_reasons"],"missing",out["missing"])

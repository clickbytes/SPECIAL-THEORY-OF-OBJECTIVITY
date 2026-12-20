"""Recompute trace-probe bootstrap mass against finite-window and continuum targets.

Reads only the archived synthetic trace benchmark artifact; never campaign data.
It does not modify the source JSON/CSV/Markdown artifacts.
"""
from __future__ import annotations
import hashlib,json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
SOURCE=HERE/"e5-trace-return-benchmark.json"

def _ds(curve,times,mask):
    t=np.asarray(times,float)[mask];y=np.asarray(curve,float)[mask]
    if len(t)<2 or np.any(y<=0):return None
    return float(-2*np.polyfit(np.log(t),np.log(y),1)[0])

def main():
    data=json.loads(SOURCE.read_text()); nboot=int(data["probes"]["bootstrap_replicates"]);seed=int(data["probes"]["seed"])
    rows=[]
    for graph in data["graphs"]:
        for nprobe,curves0 in graph["raw_probe_curves"].items():
            curves=np.asarray(curves0,float);times=np.asarray(graph["times"],float);mask=np.asarray(graph["fit_mask"],bool)
            rng=np.random.default_rng(np.random.SeedSequence([seed,curves.shape[0],len(graph["exact_return"])]))
            idx=rng.integers(0,curves.shape[0],size=(nboot,curves.shape[0]))
            estimates=[]
            for sample in idx:
                ds=_ds(curves[sample].mean(axis=0),times,mask)
                if ds is not None:estimates.append(ds)
            estimates=np.asarray(estimates,float); continuum=float(graph["target_ds"]);finite=float(graph["exact_finite_window_ds"])
            rows.append({"graph":graph["name"],"n":graph["n"],"m_adjacency_nonzeros":graph["m"],
                "m_semantics":"directed nonzero adjacency entries = 2 × undirected edges",
                "nprobes":int(nprobe),"bootstrap_valid":len(estimates),"continuum_target_ds":continuum,
                "exact_finite_window_ds":finite,
                "bootstrap_mass_within_5pct_continuum":float(np.mean(np.abs(estimates/continuum-1)<=.05)),
                "bootstrap_mass_within_5pct_finite_window":float(np.mean(np.abs(estimates/finite-1)<=.05)),
                "bootstrap_ci95":np.quantile(estimates,[.025,.975]).tolist()})
    out={"schema":"mgrel05.e5-trace-target-correction","schema_version":1,
         "source_file":"e5-trace-return-benchmark.json","source_sha256":hashlib.sha256(SOURCE.read_bytes()).hexdigest(),
         "bootstrap_method":"reused the archived raw per-probe curves, frozen fit masks, 2000 replicate count, seed sequence and probe bootstrap; no solver rerun",
         "rows":rows,"edge_count_note":"regular trace benchmark m counts directed adjacency nonzeros; irregular tree extension m counts undirected edges. Compare N/m only after converting regular m to undirected edges by dividing by two."}
    path=HERE/"e5-trace-target-correction.json";path.write_text(json.dumps(out,indent=2,allow_nan=False)+"\n")
    print(json.dumps({"output":str(path),"sha256":hashlib.sha256(path.read_bytes()).hexdigest(),"rows":len(rows)},indent=2))

if __name__=="__main__":main()

"""Audit stored shared-probability traces independently without new acquisition."""
import hashlib
import json
import math
from pathlib import Path

HERE=Path(__file__).parent
files=["shared-probabilities.json","rng-2.2.4.json","rng-2.5.5.json","results.json","locked-results.json"]
shared,old,new,old_run,new_run=[json.loads((HERE/file).read_text()) for file in files]
def compare(sample,run):
    counts=sample["counts"]
    bins=sample["bins"]
    frequencies=[count/15000 for count in counts]
    tails=[sum(bins[j:])/300000 for j in range(1,len(bins))]
    original=run["input_samples"]
    return dict(binomial_count=len(counts),binomial_max_frequency_error=max(abs(a-b) for a,b in zip(frequencies,original["frequencies"]["values"])),
                multinomial_count=len(bins),multinomial_total=sum(bins),
                radial_tail_max_error=max(abs(a-b) for a,b in zip(tails,original["tails"]["values"])),
                candidate_count=run["current_seed30"]["size"],
                summary=run["summary"])
assert len(shared["rest"])==len(old["counts"])==len(new["counts"])==327
assert len(shared["tail"])+1==len(old["bins"])==len(new["bins"])==7
record=dict(raw_identical=old["raw"]==new["raw"],raw_count=len(old["raw"]),
            binomial_differing=sum(a!=b for a,b in zip(old["counts"],new["counts"])),
            multinomial_differing=sum(a!=b for a,b in zip(old["bins"],new["bins"])),
            thresholds_identical=(old_run["er"],old_run["es"])==(new_run["er"],new_run["es"]),
            system=compare(old,old_run),locked=compare(new,new_run),
            shared_rest_max_fixed_input_diff_system=max(abs(a+.002*(-1)**i-b) for i,(a,b) in enumerate(zip(shared["rest"],old_run["input_samples"]["fixed"]["values"]))),
            shared_rest_max_fixed_input_diff_locked=max(abs(a+.002*(-1)**i-b) for i,(a,b) in enumerate(zip(shared["rest"],new_run["input_samples"]["fixed"]["values"]))),
            shared_caps_match_system=[math.ceil(1000*t)/1000 for t in shared["tail"]]==old_run["input_samples"]["caps"]["values"],
            shared_caps_match_locked=[math.ceil(1000*t)/1000 for t in shared["tail"]]==new_run["input_samples"]["caps"]["values"],
            file_hashes={p:hashlib.sha256((HERE/p).read_bytes()).hexdigest() for p in files})
(HERE/"independent-rng-review-results.json").write_text(json.dumps(record,indent=2)+"\n")
print(json.dumps(record,indent=2))

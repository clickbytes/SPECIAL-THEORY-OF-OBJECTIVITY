"""Audit packed sequences, matching blocks, root complement and stored mask receipts."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent


def sha(data):return hashlib.sha256(data).hexdigest()


def decode(record):
    seq=np.unpackbits(np.frombuffer(bytes.fromhex(record["packed_hex"]),dtype=np.uint8),bitorder="little")[:record["length"]]
    assert sha(seq.tobytes())==record["sha256"]
    return seq


def audit(root):
    count=0;masks=0;independent=0;blocks=0;old={}
    for g,N in ((6,32),(7,8)):
        index=json.loads((root/f"g{g}-index.json").read_text())
        assert len(index["histories"])==N
        for item in index["histories"]:
            path=root/f"g{g}"/f"h{item['h']:02d}.json"
            assert sha(path.read_bytes())==item["sha256"]
            result=json.loads(path.read_text())
            complement={}
            for r in result["rows"]:
                assert r["status"]=="COMPUTED"
                a,b=(decode(r[k+"_sequence"]) for k in ("candidate","shuffle"))
                assert len(a)==len(b)==(6**g-1)//5
                for c in r["block_counts"]:
                    l,h=c["start"],c["stop"]
                    assert sum(map(int,a[l:h]))==sum(map(int,b[l:h]))==c["D_count"]
                    assert np.count_nonzero(a[l:h]!=b[l:h])==c["changed"]
                    blocks+=1
                key=(result["h"],r["q"],r["epsilon"],r["root"])
                if g==6:old[key]=(a,b)
                else:
                    n=len(old[key][0])
                    assert np.array_equal(a[:n],old[key][0]) and np.array_equal(b[:n],old[key][1])
                if r["q"]==0 and r["epsilon"]==100:complement[r["root"]]=a
                for k in ("candidate","shuffle"):
                    arm=r[k];assert 0<=arm["active_D_count"]<=arm["M"]
                    assert arm["active_D_share"]==arm["active_D_count"]/arm["M"]
                    assert arm["disturbed"]["perturbation"]["reached"]
                    assert arm["disturbed"]["perturbation"]["achieved"]>=.10
                    for tag in ("base","disturbed"):
                        masks+=1;independent+=arm[tag]["independent_mask_check"]
                count+=1
            assert np.all(complement[0]+complement[1]==1)
    return dict(paired_root_condition_rows=count,exact_block_count_checks=blocks,graph_masks=masks,
                independently_compared_masks=independent,g7_prefix_pairs=48)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--out",type=Path,default=HERE)
    args=parser.parse_args();result=audit(args.out)
    (args.out/"audit.json").write_text(json.dumps(result,indent=2,sort_keys=True)+"\n")
    print(result)

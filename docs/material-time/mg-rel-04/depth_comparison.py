"""Paired rank-16 and spectral plateau diagnostics for the focused MG4 pair."""
import depth
import successor as s
from summarize import interval, measured

PAIR = (50, 25)


def main():
    groups = []
    for root in s.ROOTS:
        for g in (6,7):
            for tag in ("base","10"):
                rows = []
                for rep in s.HISTORIES:
                    modes = [depth.get(PAIR,root,rep,b,g,tag,"modes") for b in ("candidate","shuffle")]
                    spectra = [depth.get(PAIR,root,rep,b,g,tag,"spectrum") for b in ("candidate","shuffle")]
                    if not all(measured(r) for r in modes+spectra):
                        continue
                    a,b = [r["modes"]["16"] for r in modes]
                    if a["status"]!="COMPUTED" or b["status"]!="COMPUTED":
                        continue
                    pa,pb = [r["spectrum"]["plateau"] for r in spectra]
                    rows.append(dict(history=rep,PR_candidate=a["PR"],PR_shuffle=b["PR"],
                                     share_candidate=a["trap_share"]["64"],share_shuffle=b["trap_share"]["64"],
                                     plateau_candidate=pa,plateau_shuffle=pb,
                                     PR_benefit=a["PR"]-b["PR"],trap_share_benefit=b["trap_share"]["64"]-a["trap_share"]["64"],
                                     octave_difference=pa["octaves"]-pb["octaves"]))
                code = 900000 + root*1000 + g*10 + (tag=="10")
                summary = {k:interval([r[k] for r in rows],code) for k in ("PR_benefit","trap_share_benefit","octave_difference")}
                groups.append(dict(root=root,generation=g,tag=tag,records=rows,**summary))
    s.run.atomic_json(s.HERE/"depth-comparison.json",dict(pair=PAIR,groups=groups,code_sha256=s.run.hash_file(s.HERE/"depth_comparison.py")))
    for g in groups:
        print(g["root"],g["generation"],g["tag"],{k:g[k] for k in ("PR_benefit","trap_share_benefit","octave_difference")})


if __name__ == "__main__":
    main()

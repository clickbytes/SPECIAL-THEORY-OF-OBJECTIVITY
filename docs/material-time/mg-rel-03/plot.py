"""Finite graph diagnostics with whole-history bootstrap intervals."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

HERE=Path(__file__).resolve().parent
primary=json.loads((HERE/"results.json").read_text())["primary"]
memory=json.loads((HERE/"memory-results.json").read_text())["grid"]
trap=json.loads((HERE/"trap-audit.json").read_text())["paired"]

def errorbars(values):
    mean=np.asarray([v["mean"] for v in values])
    bounds=np.asarray([v["ci95"] for v in values])
    return mean,np.vstack((mean-bounds[:,0],bounds[:,1]-mean))

plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False})
fig,axs=plt.subplots(1,3,figsize=(13,4.2),layout="constrained")
p=np.array([v["p"] for v in primary])/100
for tag,color,description in (("base","#246C89","Baseline"),("10","#D16A36","10% changed edges")):
    y,e=errorbars([v["sizes"][-1]["observations"][tag]["F64"] for v in primary])
    axs[0].errorbar(p,y,yerr=e,color=color,marker="o",capsize=3,label=description)
axs[0].set(xlabel="Probability of D substitution, p",ylabel="$F_{64}$",title="Independent mixture · N=37,326",ylim=(-.02,1))
axs[0].legend(frameon=False,fontsize=9)
q=np.array([r["q"] for r in memory])/100
for offset,idx,color,description in ((-.008,-2,"#246C89","Baseline"),(.008,-1,"#D16A36","10% changed edges")):
    y,e=errorbars([v["sizes"][idx]["F64"] for v in memory])
    axs[1].errorbar(q+offset,y,yerr=e,color=color,marker="o",capsize=3,label=description)
axs[1].axhline(.1,ls="--",lw=1,color="#777",label="Prior +0.10 screen")
axs[1].axhline(0,color="#999",lw=.8)
axs[1].set(xlabel="Inheritance probability, q",ylabel="$F_{64}$ (shuffle − lineage)",title="Matched composition · nominal p=.75")
axs[1].legend(frameon=False,fontsize=9)
large=next(r for r in trap if r["family"]==5 and r["generation"]==7 and r["fraction"]==.1)
cutoffs=sorted(map(int,large["benefit"]))
y,e=errorbars([large["benefit"][str(r)] for r in cutoffs])
axs[2].errorbar(cutoffs,y,yerr=e,marker="o",color="#41794F",capsize=3)
axs[2].set_xscale("log")
axs[2].axhline(0,color="#999",lw=.8)
axs[2].set(xlabel="Smaller-side vertex cutoff, R",ylabel="$F_R$ (shuffle − lineage)",title="Fresh histories · N=223,950")
fig.suptitle("Mixed D/T geometry: composition, local memory and trap scales",fontsize=13,fontweight="bold")
fig.savefig(HERE/"diagnostics.png",dpi=180)

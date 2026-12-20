"""Render complete regular E4 grid from audited rows, retaining sign uncertainty."""
import csv
import sys
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import TwoSlopeNorm
import numpy as np

HERE=Path(__file__).resolve().parent
DATA=Path(sys.argv[1]) if len(sys.argv)>1 else HERE/"full-readout"
matplotlib.rcParams["svg.hashsalt"]="E4-20261220"
intervals=list(csv.DictReader((DATA/"intervals.csv").open()))
summary=list(csv.DictReader((DATA/"moments-readout.csv").open()))
grid=list(range(0,101,10))

def matrix(rows,field):
    index={(int(r["q"]),int(r["epsilon"])):float(r[field]) for r in rows}
    return np.array([[index[q,e] for q in grid] for e in grid])

f=[r for r in intervals if r["metric"]=="F64_shuffle_minus_candidate" and r["g"]=="6"]
g=[r for r in intervals if r["metric"]=="gap_minus_identity" and r["g"]=="6" and r["kernel"]=="candidate"]
identity=[r for r in summary if r["g"]=="6" and r["kernel"]=="identity"]
fig,axes=plt.subplots(2,2,figsize=(11,9),layout="constrained")
labels=[("F64(shuffle) − F64(candidate)",matrix(f,"estimate"),"signed benefit"),
        ("Candidate root gap − identity root gap",matrix(g,"estimate"),"signed gap difference"),
        ("Identity fixed-root variance (m)",matrix(identity,"mean_fixed_root_variance"),"pilot estimate"),
        ("Exact identity fixed-root variance",matrix(identity,"null_fixed_variance"),"finite count-law expectation")]
for i,(ax,(title,data,cbar)) in enumerate(zip(axes.ravel(),labels)):
    if i<2:
        bound=max(abs(data.min()),abs(data.max()))
        im=ax.imshow(data,origin="lower",extent=(-5,105,-5,105),aspect="equal",
                     cmap="RdBu_r",norm=TwoSlopeNorm(0,-bound,bound),interpolation="nearest")
    else:
        im=ax.imshow(data,origin="lower",extent=(-5,105,-5,105),aspect="equal",cmap="viridis",
                     vmin=0,vmax=max(matrix(identity,"mean_fixed_root_variance").max(),matrix(identity,"null_fixed_variance").max()),
                     interpolation="nearest")
    ax.set_xticks(grid[::2]);ax.set_yticks(grid[::2]);ax.set_xlabel("q (%)");ax.set_ylabel("ε (%)");ax.set_title(title,fontsize=11)
    fig.colorbar(im,ax=ax,label=cbar,shrink=.75)
    if i<2:
        src=f if i==0 else g
        for r in src:
            q,e=int(r["q"]),int(r["epsilon"])
            if q%10 or e%10:continue
            if float(r["max_low"])>0:ax.scatter(q,e,marker="+",s=26,color="black",linewidths=.8)
            elif float(r["max_high"])<0:ax.scatter(q,e,marker="x",s=22,color="black",linewidths=.8)
        if i==0:
            ax.plot([0,0],[0,10],color="gold",lw=3)
            ax.plot([10,10],[0,10],color="gold",lw=3)
fig.suptitle("E4 g6 complete pilot • 8 histories, both paired roots\n+ / ×: descriptive max band wholly positive / negative; gold: frozen refinement edges",fontsize=14)
fig.savefig(DATA/"phase-map.png",dpi=180)
fig.savefig(DATA/"phase-map.svg",metadata={"Date":None})
svg=DATA/"phase-map.svg"
svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")

from pathlib import Path
from fractions import Fraction
import csv
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HERE=Path(__file__).resolve().parent
def plot(directory):
    with (directory/"moments.csv").open() as stream:
        data={(float(Fraction(int(r["numerator"]),int(r["denominator"]))),int(r["g"])):r
              for r in csv.DictReader(stream)}
    p=sorted(set(f for f,g in data))
    levels=(3,5,7,9)
    colors=["#9caec0","#51829b","#127873","#193b5a"]
    plt.rcParams.update({"font.size":10,"axes.spines.top":False,"axes.spines.right":False,
                         "svg.hashsalt":"mg5-urn-moments"})
    fig,axes=plt.subplots(1,3,figsize=(13.6,4.6),layout="constrained")
    for g,c in zip(levels,colors):
        subset=[f for f in p if f<=.5]
        axes[0].plot(subset,[0 if f==0 else float(data[f,g]["variance"]) for f in subset],label=f"g{g}",color=c)
        axes[1].plot(subset,[2/3 if f==0 else float(data[f,g]["binder"]) for f in subset],label=f"g{g}",color=c)
    for g,c in zip((4,6,8,9),colors):
        slope=[-np.log(float(data[f,g]["m2"])/float(data[f,g-1]["m2"]))/np.log(6) for f in p if f<=.5]
        axes[2].plot([f for f in p if f<=.5],slope,label=f"g{g-1}→g{g}",color=c)
    f=np.linspace(0,.5,301)
    axes[2].plot(f,np.minimum(24*f/5,1),linestyle="--",color="#a44c34",label="Asymptotic exponent")
    for ax in axes:
        ax.axvline(5/24,linestyle=":",color="#a44c34",linewidth=1.5)
        ax.set_xlabel(r"Flip probability $f=(1-q)\varepsilon$")
        ax.grid(alpha=.15)
        ax.legend(frameon=False,fontsize=8)
    axes[0].set_ylabel(r"$\mathrm{Var}(m)$")
    axes[0].set_title("Variance peak moves toward zero")
    axes[1].set_ylabel(r"$1-E[m^4]/(3E[m^2]^2)$")
    axes[1].set_title("Composition Binder cumulant")
    axes[2].set_ylabel("Effective second-moment exponent")
    axes[2].set_title("Analytic fluctuation crossover")
    fig.suptitle("Topology-independent identity control (dotted line: f = 5/24)",fontsize=13)
    fig.savefig(directory/"composition-null.svg",metadata={"Date":None})
    svg=directory/"composition-null.svg"
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
    fig.savefig(directory/"composition-null.png",dpi=150)
    plt.close(fig)
if __name__=="__main__":
    plot(HERE)

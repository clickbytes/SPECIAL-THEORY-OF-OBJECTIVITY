"""Plot the frozen exploratory E1 growth readout, without recomputing estimates."""
from pathlib import Path
import json
import numpy as np
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['svg.hashsalt']='mg5-e1-growth'
import matplotlib.pyplot as plt

HERE=Path(__file__).resolve().parent
DATA=HERE/'e1-growth-readout'


def main():
    report=json.loads((DATA/'e1-growth-readout.json').read_text())
    rows=report['contrast_means_and_intervals']
    fig,axes=plt.subplots(1,2,figsize=(10,4.3),layout='constrained')
    ax=axes[0]; ax.axhspan(-.1,.1,color='#dceee0',label='Declared ±0.10 band');ax.axhline(0,color='#9a9a9a',lw=.8)
    generations=np.arange(3,8)
    for metric,color in [('active','#2166ac'),('cumulative','#b35806')]:
        data=[rows[f'{metric}_root_gap:candidate:g{g}'] for g in generations]
        mean=np.array([r['mean'] for r in data]);lo,hi=np.array([r['simultaneous_max_t_ci95'] for r in data]).T
        ax.plot(generations,mean,'o-',color=color,label=metric.capitalize());ax.fill_between(generations,lo,hi,color=color,alpha=.16)
    ax.set(title='Candidate composition: T-root minus D-root',xlabel='Growth checkpoint',ylabel='D fraction difference',xticks=generations);ax.legend(fontsize=8,loc='lower right')
    ax=axes[1];keys=['root0','root1','both_roots'];labels=['T root','D root','Paired pooled'];data=[rows['f64_10:shuffle-minus-candidate:'+k] for k in keys]
    mean=np.array([r['mean'] for r in data]);lo,hi=np.array([r['simultaneous_max_t_ci95'] for r in data]).T
    ax.errorbar(mean,np.arange(3),xerr=[mean-lo,hi-mean],fmt='o',color='#2166ac',capsize=4);ax.axvline(.10,color='#b35806',ls='--',label='Declared mean threshold');ax.set(yticks=np.arange(3),yticklabels=labels,xlabel='F64(shuffle) − F64(candidate)',title='After 10% degree-preserving disturbance');ax.invert_yaxis();ax.legend(fontsize=8,loc='lower right');ax.set_xlim(0.085,max(hi)*1.04)
    fig.suptitle('MG-REL-05 E1 exploratory growth pilot • 8 independent history blocks')
    out=DATA/'e1-growth-summary.svg'
    fig.savefig(out,metadata={'Date':None});plt.close(fig)
    out.write_text('\n'.join(line.rstrip() for line in out.read_text().splitlines())+'\n')

if __name__=='__main__':main()

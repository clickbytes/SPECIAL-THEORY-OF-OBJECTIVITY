"""Replot all 27 low-spectrum summaries from the immutable score table."""
from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
results = json.loads((HERE/'summary.json').read_text())['results']
fig,axes = plt.subplots(1,3,figsize=(14,4.7))
fig.subplots_adjust(left=.06,right=.985,wspace=.31,bottom=.22,top=.75)
fig.text(.06,.91,'A single gap ratio overpredicts the higher levels',fontsize=18,weight='bold',color='#192e43')
fig.text(.06,.835,'ARC-C3    /    passive g6    /    32 paired starts, two roots each',fontsize=11,color='#50627b')
for a in axes:
    a.spines[['top','right']].set_visible(False)
    a.spines[['bottom','left']].set_color('#9da7b4')
    a.tick_params(colors='#40546c')
    a.set_axisbelow(True)
    a.grid(axis='y',color='#e8edf2')
    a.set_xticks(range(1,9))
    a.set_xlabel('Ordered level',color='#40546c')


def layer(ax,field,ids,color,label=None,offset=0):
    values = [results[f'{field}_{j}'] for j in ids]
    mid = np.array([v['estimate'] for v in values])
    err = np.abs(np.array([v['simultaneous'] for v in values]).T-mid)
    ax.errorbar(np.array(ids)+offset,mid,err,fmt='o-',ms=5,lw=1.6,capsize=3,color=color,label=label)


axes[0].set_title('Far / local',loc='left',weight='bold')
layer(axes[0],'heat',range(1,9),'#14618b','Heat rate',-.06)
layer(axes[0],'wave',range(1,9),'#bd5428','Wave frequency',.06)
axes[0].axhline(1,lw=.8,ls='--',color='#52627b')
axes[0].legend(frameon=False)
axes[1].set_title('Heat ratio / gap ratio',loc='left',weight='bold')
axes[1].axhspan(.9,1.1,color='#e1eced')
axes[1].text(4.5,1,'±10% forecast band',ha='center',va='center',fontsize=9,color='#28565a')
layer(axes[1],'relative',range(2,9),'#14618b')
axes[1].set_ylim(.3,1.14)
axes[1].set_xticks(range(2,9))
axes[2].set_title('Subspace overlap',loc='left',weight='bold')
layer(axes[2],'overlap',[1,2,4,8],'#13796f')
axes[2].set_ylim(0,1)
axes[2].set_xticks([1,2,4,8])
axes[2].set_xlabel('Rank')
fig.text(.06,.045,'Bars show simultaneous percentile intervals over 27 summaries. Wave factors are square roots of the heat factors.',color='#50627b',fontsize=10)
fig.savefig(HERE/'modes.png',dpi=150)

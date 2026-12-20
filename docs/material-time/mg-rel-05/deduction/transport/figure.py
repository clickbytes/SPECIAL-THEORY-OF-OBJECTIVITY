"""Descriptive figure. The two roots of a history are paired."""
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FixedLocator, StrMethodFormatter

HERE = Path(__file__).resolve().parent
navy,sea,rust,grey = '#142e48','#06776c','#af3d1c','#526776'
plt.rcParams.update({'text.color':navy,'font.family':'DejaVu Sans','axes.labelcolor':grey,
                     'xtick.color':grey, 'ytick.color':grey, 'font.size':10})
fig,axs = plt.subplots(1,3,figsize=(14,5.25),gridspec_kw={'width_ratios':[1,1,1.3]})
fig.subplots_adjust(left=.055,right=.978,bottom=.215,top=.72,wspace=.31)
fig.text(.032,.898,'Long links cut the average number of unavoidable bridges',fontsize=20,weight='bold')
fig.text(.033,.824,'REC05   /   Matched deletions and passive replay   /   32 histories with two roots each',fontsize=12,color=grey)
data = json.loads((HERE/'laws.json').read_text())['passive']['REC05']
for ax in axs:
    ax.spines[['top','right','left']].set_visible(False)
    ax.spines['bottom'].set_color('#97abb6')
    ax.tick_params(length=0,pad=6)
    ax.grid(axis='y',color='#dbe5e8',lw=.8)
    ax.set_axisbelow(True)
for j,ax in enumerate(axs[:2]):
    title = ('Bridge share difference','Unavoidable bridges saved')[j]
    ax.set_title(title,loc='left',pad=14,fontsize=12,weight='bold')
    gs = np.arange(3,6)
    values = [-data[str(g)]['observed'][j]*(1 if j else 100) for g in gs]
    ax.set_ylim(0,6.6)
    ax.set_xticks(gs,[f'g{g}' for g in gs])
    ax.set_yticks([0,2,4,6])
    ax.bar(gs,values,color=[navy,sea][j],width=.58)
    for x,y in zip(gs,values):
        ax.text(x,y+.13,f'{y:.2f}',ha='center',va='bottom',weight='bold')
    ax.set_xlabel(['Short − long, percentage points','Short − long, mean per pair'][j],labelpad=9)
ax=axs[2]
ax.set_title('The gap can still fall',loc='left',pad=14,fontsize=12,weight='bold')
with (HERE/'rec05-contrasts.csv').open() as f:
    rows=[r for r in csv.DictReader(f) if r['mode']=='passive' and r['g']=='5']
ax.set_yscale('log')
ax.yaxis.set_major_locator(FixedLocator([1,2,4,8]))
ax.yaxis.set_major_formatter(StrMethodFormatter('{x:g}×'))
ax.minorticks_off()
ax.axhline(1,color=grey,lw=1,ls='--')
ax.set_xlim(-2.2,27)
ax.set_ylim(.69,14)
for row in rows:
    x,y=-float(row['unavoidable']),np.exp(float(row['log_gap']))
    fail=y<1 or x<0
    ax.scatter(x,y,s=45 if fail else 24,color=rust if fail else sea,alpha=1 if fail else .73)
    if fail:
        ax.annotate('h'+row['history']+' · D',(x,y),xytext=(8,0 if y>1 else -3),
                    textcoords='offset points',color=rust,weight='bold')
ax.set_xlabel('Bridges saved at g5  /  y = long-to-short gap ratio',labelpad=9)
fig.text(.033,.035,'Left and middle show averages. Each point at right is a root within a history. Orange marks opposing signs. The two roots are not independent samples.',color=grey,fontsize=10)
fig.savefig(HERE/'bridge-effects.png',dpi=150)

"""Research checkpoint figure from frozen experiment summaries."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import FixedLocator

ROOT=Path(__file__).resolve().parents[1]
def data(path):return json.loads((ROOT/path).read_text())

navy='#163553';blue='#285aab';teal='#087d74';orange='#b96124';gray='#627583'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.labelcolor':gray,'xtick.color':gray,'ytick.color':gray,'text.color':navy})
fig,axs=plt.subplots(2,2,figsize=(11.5,8.35))
fig.subplots_adjust(left=.095,right=.96,top=.855,bottom=.115,wspace=.31,hspace=.57)
fig.text(.065,.95,'Geometry, memory and the speed of relaxation',fontsize=20,weight='bold',color=navy)
fig.text(.066,.905,'NEXT-96  /  Distinct experiments and uncertainty families  /  20 December 2026',fontsize=10.5,color=gray)
for ax in axs.flat:
    ax.spines[['top','right']].set_visible(False)
    ax.spines['left'].set_color('#c3cdd5');ax.spines['bottom'].set_color('#c3cdd5')
    ax.tick_params(length=0,pad=6);ax.grid(axis='y',color='#e4eaef');ax.set_axisbelow(True)

ax=axs[0,0];ax.set_title('A   Distance response',loc='left',weight='bold',fontsize=13,pad=13)
r=data('A/A4r2/analysis.json')['table']
labels=['g5 M/S','g5 F/M','g6 M/S','g6 F/M']
for i,row in enumerate(r):
    y=row['estimate'];lo,hi=row['simultaneous95'];c=blue if i%2==0 else teal
    ax.errorbar(i,y,yerr=[[y-lo],[hi-y]],fmt='o',ms=7,lw=2,capsize=4,color=c)
ax.axhline(1,color=gray,lw=1,ls='--');ax.axhline(1.10,color=orange,lw=1,ls=':')
ax.set_xticks(range(4),labels);ax.set_ylim(.94,1.43);ax.set_ylabel('Geometric gap ratio')
ax.text(.01,.02,'128 new paired histories',transform=ax.transAxes,color=gray,fontsize=9)

ax=axs[0,1];ax.set_title('B   Geometry keeps its past',loc='left',weight='bold',fontsize=13,pad=13)
r=data('B/B3/statistics.json')['cells'];r8=data('B/g8/statistics.json')['cells']['pooled_U'];r9=data('B/canonical/statistics.json')['cells']['pooled_U']
rows=[r['pooled_g6_U'],r['pooled_g7_U'],r8,r9]
g=np.array([6,7,8,9])
p=np.array([-x.get('expected',x.get('prediction')) for x in rows]);y=np.array([-x['estimate'] for x in rows])
lo=np.array([-x['student_mean_ci'][1] for x in rows]);hi=np.array([-x['student_mean_ci'][0] for x in rows])
ax.plot(g,p,'--',color=navy,lw=1.6,label='Exact conditional prediction')
ax.errorbar(g[:3]+.025,y[:3],yerr=[y[:3]-lo[:3],hi[:3]-y[:3]],fmt='o',color=teal,ms=6,capsize=4,label='Event-level conditional mean')
ax.errorbar(g[3]+.025,y[3],yerr=[[y[3]-lo[3]],[hi[3]-y[3]]],fmt='D',color=orange,ms=6,capsize=4,label='Canonical g9 mean')
ax.set_xticks(g,['g6','g7','g8','g9']);ax.set_ylabel('Mean unavoidable bridges saved');ax.set_ylim(6.1,24.5)
ax.legend(frameon=False,fontsize=8,loc='upper left')
ax.text(.01,.02,'128 / 80 / 96 repeats of 32 original pairs',transform=ax.transAxes,color=gray,fontsize=9)

ax=axs[1,0];ax.set_title('C   Different modes, different rates',loc='left',weight='bold',fontsize=13,pad=13)
modes=data('C/modes/summary.json')['results'];k=np.arange(1,9)
for name,c,label in [('heat',blue,'Diffusion decay'),('wave',orange,'Wave frequency')]:
    rows=[modes[f'{name}_{i}'] for i in k]
    y=np.array([r['estimate'] for r in rows]);interval=np.array([r['simultaneous'] for r in rows])
    ax.plot(k,y,'o-',color=c,label=label,lw=1.5,ms=4)
    ax.fill_between(k,interval[:,0],interval[:,1],color=c,alpha=.12)
ax.axhline(1,color=gray,ls='--',lw=1);ax.set_xticks(k);ax.set_xlabel('Ordered nonzero mode');ax.set_ylabel('Far / short rate');ax.set_ylim(.80,3.55)
ax.legend(frameon=False,fontsize=8)
ax.text(.01,.02,'32 archived starts, fresh g6 continuations',transform=ax.transAxes,color=gray,fontsize=9)

ax=axs[1,1];ax.set_title('Q   Transport across original vertices',loc='left',weight='bold',fontsize=13,pad=13)
old=data('Q/ancestral-transport/summary.json')['summary'];fresh=data('Q/ancestral-transport/g6-summary.json')['summary']
for key,c,label in [('old_mean_resistance',teal,'Electrical resistance'),('old_mean_distance',blue,'Shortest distance')]:
    rows=[old[f'g{i}_{key}'] for i in (3,4,5)]+[fresh[key]]
    y=np.array([r['ratio'] for r in rows]);interval=np.array([r['ci'] for r in rows]);g=np.arange(3,7)
    ax.plot(g,y,'o-',color=c,label=label,lw=1.5,ms=5)
    ax.fill_between(g,interval[:,0],interval[:,1],color=c,alpha=.13)
ax.axhline(1,color=gray,ls='--',lw=1);ax.set_xticks(g,[f'g{i}' for i in g]);ax.set_ylabel('Long / short mean ratio');ax.set_ylim(.43,1.03)
ax.legend(frameon=False,fontsize=8,loc='upper right',bbox_to_anchor=(1,.91))
ax.text(.01,.02,'32 archived starts, old vertex cohort',transform=ax.transAxes,color=gray,fontsize=9)

fig.text(.066,.048,'Intervals follow each registered comparison; panels use different samples and estimands. Graph units only.',fontsize=9,color=gray)
fig.savefig(ROOT/'figures/checkpoint.png',dpi=180)

"""Reproduce the two-scale comparison from published summary statistics."""
from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FuncFormatter

HERE = Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'text.color':'#192C40',
                     'axes.spines.top':False, 'axes.spines.right':False,
                     'axes.spines.left':False, 'axes.edgecolor':'#91a3b3'})
panels = [('Effect of rewiring', [('far/local','Long / short'), ('far/control','Long / untreated'),
                                  ('local/control','Short / untreated')]),
          ('Effect of feedback', [('far/far_passive','Long / long replay'),
                                  ('local/local_passive','Short / short replay')])]
fig,axs = plt.subplots(1,2,figsize=(11.6,4.7))
fig.subplots_adjust(left=.16,right=.97,bottom=.22,top=.72,wspace=.75)
fig.text(.025,.91,'Which connections change the spectral gap?',size=18,weight='bold')
for ax,(title,labels) in zip(axs,panels):
    ax.set_title(title,loc='left',size=12,pad=12,color='#192C40',weight='bold')
    ax.axvline(1,color='#7e8890',linestyle='--',linewidth=1)
    ax.set_yticks(range(len(labels)), [s for _,s in labels])
    ax.set_ylim(len(labels)-.5,-.5)
    ax.tick_params(length=0,pad=7)
    for name,color,marker,offset in [('recovery04','#126b7b','o',-.12),('recovery05','#b94725','s',.12)]:
        data=json.loads((HERE.parent/name/'analysis.json').read_text())['primary']
        for j,(key,_) in enumerate(labels):
            rec=data[key]
            lo,hi=rec['interval']
            ax.plot([lo,hi],[j+offset]*2,color=color,lw=2)
            ax.plot(rec['ratio'],j+offset,marker=marker,color=color,ms=6)
    ax.xaxis.set_major_formatter(FuncFormatter(lambda x,pos:f'{x:g}'))
axs[0].set_xlim(.5, max(5,axs[0].get_xlim()[1]))
axs[0].xaxis.set_major_locator(FixedLocator([1,2,3,4,5]))
fig.text(.025,.813,'●  REC04   Separate deletions',color='#126b7b',weight='bold')
fig.text(.36,.813,'■  REC05   Matched deletions',color='#b94725',weight='bold')
fig.text(.025,.087,'Geometric mean ratios at g5 with 99% paired intervals. The dashed line marks equal gaps.',size=10)
fig.text(.025,.035,'32 independent histories per design. Both roots paired within history. The feedback panel uses a finer scale.',size=9,color='#475e72')
fig.savefig(HERE/'comparison.png',dpi=180)

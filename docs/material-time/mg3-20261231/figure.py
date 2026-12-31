"""Generate the descriptive charts from archived numbers only."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, NullLocator

plt.rcParams.update({'svg.fonttype':'none','svg.hashsalt':'MGIII',
                     'font.family':'DejaVu Sans','font.size':10,
                     'axes.spines.top':False, 'axes.spines.right':False,
                     'axes.edgecolor':'#A0B1C1','text.color':'#122C44',
                     'xtick.color':'#405368','ytick.color':'#405368'})
fig,axs=plt.subplots(1,2,figsize=(12,5.25))
fig.subplots_adjust(left=.085,right=.97,top=.75,bottom=.22,wspace=.27)
fig.text(.035,.919,'When do the three acoustic speeds agree?',fontsize=19,weight='bold')
fig.text(.035,.858,'Spatial orientation walk   /   1,024 chains per rule, starting at identity',
         fontsize=11,color='#425669')
a,b=axs
data=[json.loads(s) for s in Path('walk.jsonl').read_text().splitlines()]
labels=['Equal chances','Skew chances','One axis only','Longer hold at identity']
palette=['#007672','#2762A3','#A84615','#832765']
for j,x in enumerate(data[::2]):
    target=a if j<2 else b
    u=[r['n'] for r in x['rows']]
    v=[100*r['spread'][0] for r in x['rows']]
    lower=[100*r['spread'][2] for r in x['rows']]
    upper=[100*r['spread'][4] for r in x['rows']]
    target.plot(u,v,marker='o' if j%2==0 else 's',ms=4,lw=2.2,
                color=palette[j],label=labels[j])
    target.fill_between(u,lower,upper,color=palette[j],alpha=.10)
    if j>1:
        target.axhline(100*x['spread'],ls='--',lw=1,color=palette[j])
for ax,heading in zip(axs,['A   /   Common limit','B   /   Persistent difference']):
    ax.set_title(heading,loc='left',pad=12,weight='bold',fontsize=12)
    ax.set_xscale('log')
    ax.set_yscale('log')
    ax.set_ylim(.15,145)
    ax.yaxis.set_major_locator(FixedLocator([.2,1,5,20,100]))
    ax.set_yticklabels(['0.2%','1%','5%','20%','100%'])
    ax.xaxis.set_major_locator(FixedLocator(u[::2]))
    ax.set_xticklabels([f'{v:,}' for v in u[::2]])
    ax.yaxis.set_minor_locator(NullLocator())
    ax.xaxis.set_minor_locator(NullLocator())
    ax.set_xlabel('Links in chain',labelpad=7)
    ax.grid(axis='y',color='#DDE4EA',alpha=.8)
    ax.legend(loc='lower left' if ax is b else 'upper right',fontsize=9,
              frameon=False,handlelength=2.4)
fig.text(.035,.04,'Spread = (fastest − slowest) / mean speed. Lines show means, shading covers the 5th–95th percentiles. Dashed lines show nonzero limits.',
         fontsize=9,color='#405368')
fig.savefig('walk.svg',metadata={'Date':None})
svg=Path('walk.svg')
svg.write_text(''.join(line.rstrip()+'\n' for line in svg.read_text().splitlines()))

"""Selected campaign diagnostics; source JSON files remain authoritative."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

root=Path(__file__).parent
load=lambda name:json.loads((root/name).read_text())
fig,axes=plt.subplots(1,3,figsize=(14.5,4.4),layout='constrained')
# Exact chain-fraction constraint versus synthetic finite observations.
ax=axes[0];q=np.linspace(.28,.72,300);ax.plot(q,q**3,color='#38598c',label=r'CSG limit $t=r^3$')
r=load('causal-csg-results.json')['heldout'][0];rows=r['records'];means=np.array([z['candidate']['mean'] for z in rows]);ses=np.array([z['candidate']['se'] for z in rows]);ax.errorbar(means[:,0],means[:,1],xerr=ses[:,0],yerr=ses[:,1],fmt='o',ms=4,color='#188977',label='Gaussian CSG, n=128…2048');ax.scatter([.5],[1/6],marker='D',s=55,color='#c14c32',label='1+1 diamond limit');ax.set(xlabel='Comparable-pair fraction r',ylabel='Three-chain fraction t',xlim=(.35,.65),ylim=(.04,.28),title='Causal-order obstruction');ax.legend(frameon=False,fontsize=8)
# Free-energy competition in supplied graph families.
ax=axes[1];r=load('fermion-thermodynamic-results.json')['comparisons'];colors={'block_ring':'#a34c29','compact_axis':'#5684a4'}
for model,block in r.items():
 rows=[z for z in block['beta_rows'] if z['beta']>0];xx=[z['beta'] for z in rows];yy=[1000*z['delta_logZ_per_vertex']/z['beta'] for z in rows];ax.plot(xx,yy,'o-',ms=4,color=colors[model],label=model.replace('_',' '))
ax.axhline(0,color='#666',lw=.8);ax.axvspan(6.5,6.515625,color='#a34c29',alpha=.3);ax.set_xscale('log',base=2);ax.set(xlabel=r'Inverse temperature $\beta$ (model units)',ylabel=r'$10^3\Delta\log Z/(\beta N)$',title='Fixed-family fermion competition');ax.text(.03,.04,'Above zero: competitor preferred',transform=ax.transAxes,fontsize=8);ax.legend(frameon=False,fontsize=8)
# Stochastic spectral traces. Only gate-passing starting histories plotted across sizes.
ax=axes[2];r=load('grammar-spectral-results.json')['rows'];eligible={(z['model'],z['schedule'],z['replicate']) for z in r if z.get('n')==1038 and z['validation']['passed']}
for model,schedule,rep in sorted(eligible):
 rows=[z for z in r if z.get('n') and (z['model'],z['schedule'],z['replicate'])==(model,schedule,rep)];color='#2a7f68' if model=='D' else '#d57a37';label=f'{model} {schedule} {rep}' if schedule=='async' else f'{model} synchronous';ax.plot([z['n'] for z in rows],[z['validated_plateau']['octaves'] for z in rows],marker='o',label=label,color=color,alpha=.85,linestyle='--' if schedule=='sync' else '-')
ax.axhline(2,color='#777',lw=.8,ls=':',label='two-octave diagnostic');ax.set_xscale('log');ax.set_xticks([1038,6222,37326],labels=['1,038','6,222','37,326']);ax.set(xlabel='Vertices',ylabel='Validated plateau (octaves)',title='Restricted asynchronous growth');ax.legend(frameon=False,fontsize=8,ncol=1)
for ax in axes:ax.grid(alpha=.22);ax.spines[['top','right']].set_visible(False)
fig.suptitle('MIDDLEGROUND research diagnostics • 19 Dec 2026',fontsize=15,fontweight='bold')
fig.savefig(root/'mg-iteration-diagnostics.png',dpi=180)

"""Finite-grid descriptive flip-rate collapse."""
import json
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['svg.hashsalt']='mg5-e4-rate-20261221'
import matplotlib.pyplot as plt
import numpy as np

HERE=Path(__file__).resolve().parent
x=json.loads((HERE/'result.json').read_text())
c=np.array(x['cells'])
f=(100-c[:,0])*c[:,1]/1e4
r=(100-c[:,0])*(100-c[:,1])/1e4
y=np.array(x['benefit']).mean(0)
fig,ax=plt.subplots(figsize=(8,4.7),layout='constrained')
p=ax.scatter(f,y,c=r,cmap='viridis',s=30,alpha=.85,edgecolor='none')
ax.axhline(0,color='#444',lw=.8)
ax.axvline(.5,color='#888',ls='--',lw=.8)
ax.set(xlabel='Effective identity flip probability f = (1−q)ε',
       ylabel='Mean disturbed F64 benefit (shuffle − candidate)',
       title='E4 g6 • 125 parameter cells, eight history blocks')
fig.colorbar(p,ax=ax,label='Copy opportunity r = (1−q)(1−ε)')
fig.savefig(HERE/'flip-rate.png',dpi=180)
fig.savefig(HERE/'flip-rate.svg',metadata={'Date':None})

svg=HERE/'flip-rate.svg'
svg.write_text('\n'.join(line.rstrip() for line in svg.read_text().splitlines())+'\n')

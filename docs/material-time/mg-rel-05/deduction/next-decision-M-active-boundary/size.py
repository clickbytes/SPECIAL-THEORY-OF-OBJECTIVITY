"""Plan independent boundary challenge with feasibility and variance inflation."""
import json
from pathlib import Path
import numpy as np
from scipy.stats import t
HERE=Path(__file__).resolve().parent
PILOT=HERE.parent/'next-decision-M-active-intervention'
MARGIN=.00011582821179128326
TARGET=3*MARGIN
FEASIBILITY=json.loads((PILOT/'summary.json').read_text())['feasibility_interval95'][0]

def main():
    rows=[json.loads(p.read_text()) for p in sorted((PILOT/'history').glob('*.json'))]
    samples=np.array([np.mean([x['kernels']['candidate']['results']['7776']['source'][0]-x['kernels']['balanced']['results']['7776']['source'][0] for x in r['rows']]) for r in rows if all(len(x.get('kernels',{}))==2 for x in r['rows'])])
    centered=1.25*(samples-samples.mean())
    rng=np.random.default_rng([0x4d334171,9])
    grid=[]
    for attempts in (96,128,160,176,192,208,224,256):
        successes=0
        counts=rng.binomial(attempts,FEASIBILITY,size=20000)
        for n in np.unique(counts):
            size=int(np.sum(counts==n))
            x=TARGET+centered[rng.integers(len(centered),size=(size,n))]
            mu=x.mean(axis=1)
            lower=mu-t.ppf(.95,n-1)*x.std(axis=1,ddof=1)/np.sqrt(n)
            successes+=int(np.sum(lower>MARGIN))
        grid.append(dict(attempts=attempts,power=successes/20000,mean_complete=float(counts.mean())))
    fixed=[]
    for n in (112,128,144,160,176,192):
        x=TARGET+centered[rng.integers(len(centered),size=(20000,n))]
        lower=x.mean(axis=1)-t.ppf(.95,n-1)*x.std(axis=1,ddof=1)/np.sqrt(n)
        fixed.append(dict(n=n,power=float(np.mean(lower>MARGIN))))
    print(json.dumps(dict(margin=MARGIN,target=TARGET,feasibility=FEASIBILITY,inflated_sd=float(centered.std(ddof=1)),replicates=20000,grid=grid,fixed_grid=fixed),indent=2))

if __name__=='__main__':
    main()

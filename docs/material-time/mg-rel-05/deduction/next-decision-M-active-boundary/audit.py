"""Independent boundary challenge telemetry, selection and inference audit."""
import argparse
import importlib.util
import json
from pathlib import Path
import numpy as np
from scipy.stats import t
HERE=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('active_intervention_audit',HERE.parent/'next-decision-M-active-intervention'/'audit.py')
prior=importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)

def primary(rows,summary):
    vals=np.array([np.mean([np.array(x['kernels']['candidate']['results']['7776']['source'])-np.array(x['kernels']['balanced']['results']['7776']['source']) for x in r['rows']],axis=0) for r in rows])
    n=len(rows)
    assert n==summary['complete']
    primary=summary['primary']
    mu=vals[:,0].mean()
    width=t.ppf(.95,n-1)*vals[:,0].std(ddof=1)/np.sqrt(n)
    np.testing.assert_allclose(mu-width,primary['one_sided_lower95'],rtol=3e-12,atol=2e-12)
    assert primary['decision']==('boundary_exceeded' if mu-width>primary['margin'] and n>=144 else 'inconclusive')
    secondary=summary['secondary_U']
    mu=vals[:,1].mean()
    width=t.ppf(.975,n-1)*vals[:,1].std(ddof=1)/np.sqrt(n)
    np.testing.assert_allclose([mu-width,mu+width],secondary['ci95'],rtol=3e-12,atol=2e-12)
    print('Independent one-sided primary and two-sided secondary audit passed',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--replay',action='store_true')
    args=parser.parse_args()
    pairs=prior.common.inspect(HERE,192,lambda h:7776,'Boundary challenge')
    prior.verify_selection([json.loads(p.read_text()) for p in sorted((HERE/'history').glob('*.json'))])
    primary(pairs,json.loads((HERE/'summary.json').read_text()))
    if args.replay:
        prior.common.replay(HERE,'boundary.py')

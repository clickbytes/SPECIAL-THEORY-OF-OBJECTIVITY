"""Independent g6 conditional-source, selection and directional interval audit."""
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
    y=np.array([np.mean([r['kernels']['candidate']['results']['46656']['direct'] for r in x['rows']],axis=0) for x in rows])
    earlier=np.array([np.mean([r['kernels']['candidate']['results']['7776']['direct'] for r in x['rows']],axis=0) for x in rows])
    assert len(rows)==summary['complete']
    for j,key in enumerate(('B_over_M','U')):
        mu=y[:,j].mean()
        width=t.ppf(1-.025/2,len(rows)-1)*y[:,j].std(ddof=1)/np.sqrt(len(rows))
        cell=summary['primary'][key]
        np.testing.assert_allclose(cell['simultaneous_ci'],[mu-width,mu+width],rtol=3e-12,atol=2e-12)
        ratio=summary['g5_g6_ratios'][key]
        if 'ratio' in ratio:
            np.testing.assert_allclose(ratio['ratio'],mu/earlier[:,j].mean(),rtol=3e-12,atol=2e-12)
    print('Independent directional intervals and mean-ratio check passed',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--replay',action='store_true')
    args=parser.parse_args()
    pairs=prior.common.inspect(HERE,32,lambda h:46656,'Targeted g6')
    prior.verify_selection([json.loads(p.read_text()) for p in sorted((HERE/'history').glob('*.json'))])
    primary(pairs,json.loads((HERE/'summary.json').read_text()))
    if args.replay:
        prior.common.replay(HERE,'g6.py')

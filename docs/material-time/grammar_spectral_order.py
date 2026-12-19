"""Higher-order convergence only on previously validated grammar histories."""
import argparse
import json
from pathlib import Path
import sys
import time

import numpy as np
import grammar_spectral as gs
from relational_growth_grammar import GADGETS, step


CASES=(('D',1,12),('D',1,13),('T',2,12),('T',2,14))


def same_history(i,rep,name):
    rng=np.random.default_rng(np.random.SeedSequence([20261219,i,rep]))
    edges=[(0,1)];n=2
    while len(edges)<6**6:
        n=step(edges,n,GADGETS[name][0],rng)
    assert n==37326
    return edges,n


def assess(r,previous,orders,prev_high):
    # Existing reusable routine labels its lower and higher quadrature outputs
    # order128/order256 internally; expose the actual orders in this artifact.
    lower=r.pop('order128');higher=r.pop('order256')
    r['order'+str(orders[0])]=lower;r['order'+str(orders[1])]=higher
    old=previous[prev_high]
    errors={key:float(np.max(abs(np.array(lower[key])-np.array(old[key])))) for key in old}
    assert max(errors.values())<=1e-12 and r['geometry']==previous['geometry']
    mask=np.array(r['robust_mask'])&np.array(r['nested_mask'])&np.array(r['split_mask'])
    t=gs.T
    prior=previous['validated_plateau'];prior_index=(t>=prior['start'])&(t<=prior['end'])
    new=r['validated_plateau'];at=int(np.where(t==new['end'])[0][0]) if new['end'] is not None else -1
    next_point=None
    if 0<=at<len(t)-1:
        j=at+1
        next_point=dict(t=float(t[j]),nominal=bool(r['nominal_mask'][j]),robust=bool(r['robust_mask'][j]),
                        nested=bool(r['nested_mask'][j]),split=bool(r['split_mask'][j]),
                        P_relative_error=abs(lower['P'][j]-higher['P'][j])/higher['P'][j],
                        ds_absolute_error=abs(lower['ds'][j]-higher['ds'][j]),
                        slope_absolute_error=abs(lower['slope'][j]-higher['slope'][j]))
    r['comparison']=dict(reproduction_errors=errors,previous_plateau=prior,
                         previous_points=int(prior_index.sum()),prior_points_retained=int((prior_index&mask).sum()),
                         extension_octaves=new['octaves']-prior['octaves'],next_point=next_point)
    return r


def run(budget):
    start=time.monotonic(); deadline=start+budget
    old=json.loads(Path(__file__).with_name('grammar-spectral-results.json').read_text())
    reference={(r['model'],r['replicate']):r for r in old['rows'] if r['generation']==6 and r['schedule']=='async' and 'gated' not in r}
    stages=[];histories={}; stopped=None
    for order_pair in ((256,512),(512,1024)):
        if order_pair[0]==512 and (time.monotonic()-start>45 or deadline-time.monotonic()<60 or len(stages[0]['rows'])!=4):
            stopped='frozen second-stage budget gate';break
        gs.ORDERS=order_pair;rows=[];stage_start=time.monotonic()
        for name,i,rep in CASES:
            if time.monotonic()>deadline:
                stopped=f'{order_pair} {name} rep{rep} before graph';break
            key=(name,rep)
            if key not in histories:histories[key]=same_history(i,rep,name)
            edges,n=histories[key]
            previous=reference[key] if order_pair[0]==256 else next(r for r in stages[0]['rows'] if (r['model'],r['replicate'])==key)
            try:r=gs.measure(edges,n,i,1,rep,6,deadline)
            except TimeoutError as e:
                stopped=f'{order_pair} {name} rep{rep}: {e}';break
            r=assess(r,previous,order_pair,'order'+str(order_pair[0]));rows.append(r)
            print(order_pair,name,rep,'nominal',r['nominal_plateau']['octaves'],'validated',r['validated_plateau']['octaves'],
                  'seconds',round(time.monotonic()-stage_start,3),file=sys.stderr,flush=True)
        stages.append(dict(orders=list(order_pair),rows=rows))
        if stopped:break
    return dict(schema=1,times=gs.T.tolist(),probes=gs.PROBES,stages=stages,stopped=stopped)


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--budget',type=float,default=120)
    args=parser.parse_args();print(json.dumps(run(args.budget),sort_keys=True,separators=(',',':'),allow_nan=False))

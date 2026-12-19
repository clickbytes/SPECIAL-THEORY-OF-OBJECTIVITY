"""Summarize the frozen geometry screen, including missing cells."""
from pathlib import Path
import json

import numpy as np

HERE = Path(__file__).resolve().parent


def scaling(rows):
    if len(rows) < 4:
        return None
    n = np.asarray([r['n'] for r in rows])
    distance = np.asarray([r['geometry']['mean_distance'] for r in rows])
    log_n = np.log(n)
    power, covariance = np.polyfit(log_n[:3], np.log(distance[:3]), 1, cov=True)
    alternative = np.polyfit(log_n[:3], distance[:3], 1)
    predicted_power = np.exp(np.polyval(power, log_n[-1]))
    predicted_log = np.polyval(alternative, log_n[-1])
    return dict(alpha=power[0], alpha_se=np.sqrt(covariance[0,0]),
                last_distance=distance[-1], prediction_power=predicted_power,
                prediction_logarithmic=predicted_log, power_relative_error=abs(predicted_power/distance[-1]-1),
                logarithmic_relative_error=abs(predicted_log/distance[-1]-1))


def main():
    data=json.loads((HERE/'results.json').read_text())
    rows={tuple(r['key']):r for r in data['rows']}
    fits=[]
    for model in ('D','T'):
        for rep in range(31,37):
            for schedule,fraction in [('async',f) for f in (0,.02,.1,.25)]+[('random',0)]:
                series=[rows.get((model,schedule,rep,g,fraction)) for g in (3,4,5,6)]
                if all(r and 'geometry' in r for r in series):
                    fit=scaling(series)
                    fits.append(dict(model=model,history=rep,schedule=schedule,fraction=fraction,**fit))
    expected_keys=[]
    for generation in (3,4,5,6):
        for model in ('D','T'):
            for rep in (0,*range(31,37)):
                for fraction in (0,.02,.1,.25):
                    expected_keys.append((model,'sync' if rep==0 else 'async',rep,generation,fraction))
                if rep:
                    expected_keys.append((model,'random',rep,generation,0))
        expected_keys.append(('P','path',0,generation,0))
    completed=[r for r in rows.values() if 'geometry' in r]
    paths=[]
    for row in completed:
        if row['key'][0]=='P':
            n=row['n']
            observed=row['modes'].get('starts',[{}])[0].get('eigenvalues')
            exact=(2*np.sin(np.pi*np.arange(1,4)/(2*(n-1)))**2).tolist()
            paths.append(dict(n=n,expected_mean_distance=(n+1)/3,
                              sampled_mean_distance=row['geometry']['mean_distance'],exact_eigenvalues=exact,
                              observed_eigenvalues=observed[1:4] if observed else None))
    result=dict(rows_completed=len(rows),measurement_cells=len(completed),
                blocked_cells=[r['key'] for r in rows.values() if r.get('status')=='BLOCKED'],
                expected=data['expected_cells'],missing_cells=[list(k) for k in expected_keys if k not in rows],
                reproduction=data['controls'],
                unavailable_projectors=[r['key'] for r in completed if r.get('modes',{}).get('status') in ('UNVERIFIED','PENDING') or any(r.get('modes',{}).get(k,{}).get('status')!='COMPUTED' for k in ('8','16'))],
                scaling=fits,path_controls=paths)
    (HERE/'summary.json').write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    print(json.dumps({k:v for k,v in result.items() if k not in ('scaling','blocked_cells','missing_cells')},indent=2))


if __name__=='__main__':
    main()

"""History-paired G1 worksheet. Never treats an unavailable quantity as passing."""
import json
from pathlib import Path

from analyze import scaling

HERE=Path(__file__).resolve().parent


def value(row,name):
    if row is None or 'geometry' not in row:
        return None
    if name in ('dh','dw'):
        fit=row['geometry'][name]
        return fit['exponent'] if fit else None
    if name in ('mean_distance',):
        return row['geometry'][name]
    if name=='ds':
        return row['spectrum']['plateau']['median']
    if name=='plateau_octaves':
        return row['spectrum']['plateau']['octaves']
    return row['bridges'][name]


def delta(a,b):
    if a is None or b is None:
        return None
    return abs(b-a)/abs(a) if a else (0 if b==0 else None)


def main():
    data=json.loads((HERE/'results.json').read_text())
    rows={tuple(x['key']):x for x in data['rows']}
    histories=[]
    for rep in range(31,37):
        def get(model,g,f,schedule='async'):
            return rows.get((model,schedule,rep,g,f))
        base=[get('D',g,0) for g in (3,4,5,6)]
        pert=[get('D',g,.1) for g in (3,4,5,6)]
        f0=scaling(base) if all(x and 'geometry' in x for x in base) else None
        f1=scaling(pert) if all(x and 'geometry' in x for x in pert) else None
        details=[]
        for g in (5,6):
            a,b,t,c=get('D',g,0),get('D',g,.1),get('T',g,0),get('D',g,0,'random')
            observables={}
            for k in ('mean_distance','dh','dw','ds','plateau_octaves'):
                x,y=value(a,k),value(b,k)
                d=delta(x,y)
                observables[k]=dict(baseline=x,perturbed=y,relative_change=d,
                                    within_20_percent=None if d is None else d<=.2)
            def modes(r):
                if r is None or 'modes' not in r:return None
                return {k:r['modes'].get(k,{'status':'UNVERIFIED'}) for k in ('8','16')}
            details.append(dict(generation=g,observables=observables,
                perturbation=b.get('perturbation') if b else None,
                trap_F64={k:value(row,'F64') for k,row in [('D',a),('D10',b),('T',t),('random',c)]},
                plateau_octaves={k:value(row,'plateau_octaves') for k,row in [('D',a),('D10',b),('T',t),('random',c)]},
                modes={'D':modes(a),'D10':modes(b),'T':modes(t),'random':modes(c)}))
        histories.append(dict(history=rep,baseline_scaling=f0,perturbed_scaling=f1,
                             alpha_relative_change=delta(f0['alpha'],f1['alpha']) if f0 and f1 else None,
                             detailed=details))
    def fmt(x):return '—' if x is None else f'{x:.4g}'
    lines=['# G1 criterion worksheet','','The two largest sizes (g5, g6) are required. A dash means unavailable. Size scaling compares the frozen three-size training fit with the held-out fourth size. Positive alpha and the two prediction errors are shown explicitly. No new numerical threshold is assigned to the distinction or trap/localization criteria.','','| History | alpha baseline / perturbed | Power / log prediction error baseline | Power / log prediction error perturbed | alpha relative change |', '|---|---|---|---|---|']
    for h in histories:
        a,b=h['baseline_scaling'],h['perturbed_scaling']
        def field(r,key):return fmt(r[key]) if r else '—'
        lines.append(f"| {h['history']} | {field(a,'alpha')} / {field(b,'alpha')} | {field(a,'power_relative_error')} / {field(a,'logarithmic_relative_error')} | {field(b,'power_relative_error')} / {field(b,'logarithmic_relative_error')} | {fmt(h['alpha_relative_change'])} |")
    lines+=['','| History | g | D/D10 plateau octaves | T/random plateau octaves | F64 D/D10/T/random | D/D10 rank 8,16 verification | change distance / dH / dw / ds / plateau |','|---|---:|---|---|---|---|---|']
    for h in histories:
        for d in h['detailed']:
            p=d['plateau_octaves']; t=d['trap_F64']; o=d['observables']; m=d['modes']
            def mstatus(v):
                return '—' if v is None else '/'.join('ok' if v[r].get('status')=='COMPUTED' else '?' for r in ('8','16'))
            formatted=[]
            for key in ('mean_distance','dh','dw','ds','plateau_octaves'):
                obs=o[key]; x=obs['relative_change']; flag=obs['within_20_percent']
                formatted.append(fmt(x)+('!' if flag is False else ''))
            lines.append(f"| {h['history']} | {d['generation']} | {fmt(p['D'])}/{fmt(p['D10'])} | {fmt(p['T'])}/{fmt(p['random'])} | {'/'.join(fmt(t[k]) for k in ('D','D10','T','random'))} | {mstatus(m['D'])}; {mstatus(m['D10'])} | {' / '.join(formatted)} |")
    lines+=['','| History | Positive alpha both | Power fit beats log on holdout both | Positive dH both g5/g6 | ≥2 octave plateau both g5/g6 | All defined scale changes ≤20% | Rank 8/16 both sizes |','|---|---|---|---|---|---|---|']
    def tri(values):
        return 'fail' if False in values else ('unavailable' if None in values else 'pass')
    joint=[]
    for h in histories:
        fits=(h['baseline_scaling'],h['perturbed_scaling'])
        positive=tri([f['alpha']>0 if f else None for f in fits])
        prediction=tri([f['power_relative_error']<f['logarithmic_relative_error'] if f else None for f in fits])
        dH=[];plateaux=[];changes=[];ranks=[]
        for d in h['detailed']:
            for k in ('baseline','perturbed'):
                x=d['observables']['dh'][k];dH.append(x>0 if x is not None else None)
                x=d['observables']['plateau_octaves'][k];plateaux.append(x>=2 if x is not None else None)
            changes.extend(o['within_20_percent'] for o in d['observables'].values())
            for model in ('D','D10'):
                m=d['modes'][model]
                ranks.extend(m.get(k,{}).get('status')=='COMPUTED' if m else None for k in ('8','16'))
        delta_alpha=h['alpha_relative_change'];changes.append(delta_alpha<=.2 if delta_alpha is not None else None)
        lines.append(f"| {h['history']} | {positive} | {prediction} | {tri(dH)} | {tri(plateaux)} | {tri(changes)} | {tri(ranks)} |")
        distinctions=[]
        for d in h['detailed']:
            p=d['plateau_octaves'];t=d['trap_F64'];m=d['modes']
            complete=all(p[k] is not None and t[k] is not None for k in ('D','D10','T','random'))
            if not complete or not m['D'] or not m['D10'] or not m['T']:
                distinctions.append(None);continue
            # Operational distinction is the observed directions of existing controls,
            # with no newly fitted numerical cutoff.
            projectors=[m[k]['16'] for k in ('D','D10','T')]
            if any(row.get('status')!='COMPUTED' for row in projectors):
                distinctions.append(None);continue
            shares=[row['trap_share']['64'] for row in projectors]
            distinctions.append(p['D']>=2 and p['D10']>=2 and p['random']<2 and
                                t['D']<t['T'] and t['D10']<t['T'] and
                                shares[0]<shares[2] and shares[1]<shares[2])
        flags=[positive,prediction,tri(dH),tri(plateaux),tri(changes),tri(ranks),tri(distinctions)]
        status='fail' if 'fail' in flags else ('unavailable' if 'unavailable' in flags else 'pass')
        joint.append(dict(history=h['history'],status=status,distinction=tri(distinctions)))
    lines+=['','| History | Observed distinction with T and random controls | Joint G1 screen |','|---|---|---|']
    for j in joint:lines.append(f"| {j['history']} | {j['distinction']} | {j['status']} |")
    count=sum(j['status']=='pass' for j in joint)
    lines+=['',f'Joint passing histories: **{count}/6**. '+('**G1 screening criterion met** for the restricted D family under the tested 10% local perturbation.' if count>=4 else '**G1 OPEN**.'),'Random projector status may be pending/unavailable; the distinction uses the existing random spectral/volume control and D/T complete-projector trap contrast.']
    lines+=['','An exclamation mark denotes a relative change above the frozen 20% tolerance. Full projector PR and trap shares, perturbation counts and all volume/exit-time fits are preserved in gate-details.json and results.json.','','Overall G1 requires joint evidence in at least 4/6 independent histories. No pass is claimed where a required observation remains undefined or uncomputed.']
    (HERE/'G1.md').write_text('\n'.join(lines)+'\n')
    (HERE/'gate-details.json').write_text(json.dumps(histories,indent=2,allow_nan=False)+'\n')


if __name__=='__main__':main()

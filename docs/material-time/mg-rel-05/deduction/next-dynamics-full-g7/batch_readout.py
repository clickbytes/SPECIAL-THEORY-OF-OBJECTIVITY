"""Summarize committed full R3 results separately from routed/pending counts."""
import argparse
from collections import Counter,defaultdict
import json
from pathlib import Path
import statistics

import executor as ex


def summarize(workspaces):
    seen=set();rows=[];counts=Counter();group=defaultdict(list);pairs=defaultdict(list)
    for workspace in workspaces:
        root,header,manifest,tasks,_,cat,_=ex.read_manifest(workspace)
        for task in tasks:
            probe=task['identity']['native_probe_id']
            if probe in seen: raise ValueError('duplicate original route')
            seen.add(probe)
            status=ex.inspect(root,task,manifest,active_writer=ex.atomic.writer_active(root))['status']
            counts[status]+=1
            row=dict(id=task['id'],native_id=probe,status=status,manifest_sha256=manifest)
            probe_row=cat.probe(probe);model=probe_row['task']
            row.update(grammar=model['grammar'],root=model['root'],generation=probe_row['generation'],tag=probe_row['tag'])
            if status in ex.TERMINAL:
                value=ex.validate_result(root,task,manifest)
                record=value['native_compatibility_view'];corrected=record['corrected_propagation']
                gap=record['E6']['relaxation']
                row.update(seconds=value['seconds'],peak_kib=value['peak_kib'],gap_status=gap['status'],gap=gap.get('gap'),
                           corrected_status=corrected.get('status','COMPUTED'),result_sha256=ex.sha(ex.paths(root,task)[1]))
                if row['corrected_status']=='COMPUTED':
                    sources=list(corrected['sources'].values())
                    row.update(source_ids={k:v['source_vertex'] for k,v in corrected['sources'].items()},
                        max_heat_mass_error=max(h['mass_check']['relative_mass_error'] for s in sources for h in s['heat']),
                        max_centered_wave_energy_error=max(abs(h['centered_relative_energy_error']) for s in sources for w in s['wave'] for h in w['rows']),
                        max_legacy_wave_energy_error=max(abs(h['legacy_half_step_energy']/h['energy0']-1) for s in sources for w in s['wave'] for h in w['rows']),
                        arrival_census_ok=all(a['detected']+a['censored']==record['n'] for s in sources for name in ('heat_amplitude_arrivals','heat_probability_arrivals') for a in s[name]))
                    pairs[probe.rsplit(':',1)[0]].append(row)
                group[(row['grammar'],row['generation'],row['tag'])].append(row)
            rows.append(row)
    computed=[r for r in rows if r['status'] in ex.TERMINAL]
    corrected=[r for r in computed if r['corrected_status']=='COMPUTED']
    pair_complete=[v for v in pairs.values() if len(v)==2]
    return dict(routed=len(seen),statuses=dict(counts),gap_statuses=dict(Counter(r['gap_status'] for r in computed)),
                corrected_statuses=dict(Counter(r['corrected_status'] for r in computed)),
                complete_source_pairs=len(pair_complete),paired_source_mismatches=sum(v[0]['source_ids']!=v[1]['source_ids'] for v in pair_complete),
                arrival_census_failures=sum(not r['arrival_census_ok'] for r in corrected),
                max_heat_mass_error=max((r['max_heat_mass_error'] for r in corrected),default=None),
                max_centered_wave_energy_error=max((r['max_centered_wave_energy_error'] for r in corrected),default=None),
                max_legacy_wave_energy_error=max((r['max_legacy_wave_energy_error'] for r in corrected),default=None),
                max_peak_kib=max((r['peak_kib'] for r in computed),default=None),
                total_seconds=sum(r['seconds'] for r in computed),groups=[dict(grammar=k[0],generation=k[1],tag=k[2],n=len(v),
                    median_seconds=statistics.median(r['seconds'] for r in v),max_seconds=max(r['seconds'] for r in v),
                    max_peak_kib=max(r['peak_kib'] for r in v),gap_statuses=dict(Counter(r['gap_status'] for r in v))) for k,v in sorted(group.items())],rows=rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--workspace',action='append',required=True)
    args=p.parse_args()
    print(json.dumps(summarize(args.workspace),indent=2,allow_nan=False))

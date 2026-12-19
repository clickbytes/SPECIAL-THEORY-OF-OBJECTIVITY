"""Estimate remaining historical and planned pilot depth cost from measured MG4 timings."""
from collections import Counter, defaultdict
from pathlib import Path
import hashlib
import json
import statistics

HERE = Path(__file__).resolve().parent
LEGACY = HERE.parent / 'mg-rel-04'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    groups = defaultdict(list)
    for kind in ('spectrum', 'modes'):
        for path in (LEGACY / 'data').rglob(f'g*-*-{kind}.json'):
            record = json.loads(path.read_text())
            if record.get('status') == 'COMPUTED':
                groups[(record['generation'], record['tag'], kind)].append(record['seconds'])
    historic = json.loads((LEGACY / 'depth-results.json').read_text())
    tasks = [json.loads(line) for line in (HERE / 'tasks.jsonl').read_text().splitlines()]
    remaining = Counter(tuple(row['task'][4:]) for row in historic['tasks'] if row['status'] == 'PENDING')
    pilot_depth = Counter((row['generation'], row['tag'], row['diagnostic']) for row in tasks if row['kind'] == 'depth')

    def estimate(counts):
        strata = []
        for key, count in sorted(counts.items()):
            records = groups[key]
            mean = statistics.mean(records)
            strata.append(dict(generation=key[0], tag=key[1], diagnostic=key[2], tasks=count,
                               timing_sample_n=len(records), mean_seconds=mean,
                               median_seconds=statistics.median(records), cpu_hours=count*mean/3600))
        cpu = sum(row['cpu_hours'] for row in strata)
        return dict(tasks=sum(counts.values()), cpu_hours=cpu, ideal_wall_hours_three_workers=cpu/3, strata=strata)

    hist, pilot = estimate(remaining), estimate(pilot_depth)
    result = dict(
        source_revision='1dd1627610532a5afd3600468b401a9cc69e34a6',
        historical_status_sha256=digest(LEGACY/'depth-results.json'), pilot_ledger_sha256=digest(HERE/'tasks.jsonl'),
        historical_remaining=hist, pilot_depth=pilot,
        pilot_kind_counts=dict(Counter(row['kind'] for row in tasks)),
        pilot_growth_sizes={str(g):sum(row['kind']=='growth' and row['gmax']==g for row in tasks) for g in (6,7)},
        minimum_E1_confirm_and_blind_depth_ideal_wall_hours=pilot['ideal_wall_hours_three_workers']*8,
        caveats=['Historical MG4 measured timings are single-worker cell wall times, treated as approximate CPU service times.',
                 'New MG5 code has not been benchmarked scientifically. Parallel ideal wall estimates exclude checkpoints, failures, overhead and host contention.',
                 'Minimum E1 confirm/blind extrapolation assumes identical cost and 32+32 blocks, and excludes other experiments and larger sizes.']
    )
    (HERE/'execution-budget.json').write_text(json.dumps(result, indent=2)+'\n')
    print(json.dumps({K:{k:v for k,v in result[K].items() if k!='strata'} for K in ('historical_remaining','pilot_depth')},indent=2))


if __name__ == '__main__':
    main()

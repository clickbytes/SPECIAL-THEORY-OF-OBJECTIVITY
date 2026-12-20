"""Read-only summaries of immutable MG4 replay outputs; never replays archives."""
from pathlib import Path
import hashlib, json, statistics

HERE=Path(__file__).resolve().parent
ARCHIVE=HERE/'historical-replay'
OUTPUT=HERE/'historical-replay-analysis.json'

def sha(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def median(values): return statistics.median(values) if values else None

def main():
    paths=sorted(p for p in ARCHIVE.glob('*.json') if p.name!='tasks.jsonl')
    rows=[]
    for path in paths:
        try: row=json.loads(path.read_text())
        except (OSError,ValueError): continue
        if row.get('status')=='COMPUTED' and len(row.get('checkpoints',[]))==5:
            rows.append((path,row))
    strata={}
    for g in range(3,8):
        groups={}
        for path,row in rows:
            cp=row['checkpoints'][g-3]; d=cp['decomposition']
            key=(row['source_branch'],row['source_root'],json.dumps(row['source_pair'],sort_keys=True))
            rec=groups.setdefault(key,dict(n=0,unlike=[],qualifying=[],ratios=[],mass=[],abs_delta=[],P=[],Q=[],B=[],age_hashes=set()))
            rec['n']+=1; rec['unlike'].append(d['unlike_pairs']); rec['qualifying'].append(d['qualifying_pairs'])
            if d['unlike_pairs']: rec['ratios'].append(d['qualifying_pairs']/d['unlike_pairs'])
            if d['cancellation_ratio'] is not None: rec.setdefault('cancel',[]).append(d['cancellation_ratio'])
            rec['mass'].append(d['normalized_absolute_mass']); rec['abs_delta'].append(abs(d['delta']))
            rec['P'].append(d['positive_mass']); rec['Q'].append(d['negative_mass']); rec['B'].append(d['boundary_mass'])
            rec['age_hashes'].add(cp['parent_age_sha256'])
        strata[str(g)]={str(k):dict(n=v['n'],zero_unlike=sum(x==0 for x in v['unlike']),
          zero_qualifying=sum(x==0 for x in v['qualifying']),unlike_median=median(v['unlike']),
          qualifying_median=median(v['qualifying']),qualifying_per_unlike_median=median(v['ratios']),
          cancellation_n=len(v.get('cancel',[])),cancellation_median=median(v.get('cancel',[])),
          normalized_absolute_mass_median=median(v['mass']),absolute_delta_median=median(v['abs_delta']),
          P_median=median(v['P']),Q_median=median(v['Q']),boundary_median=median(v['B']),
          parent_age_hash_classes=len(v['age_hashes'])) for k,v in sorted(groups.items())}
    result=dict(source_count=len(rows),source_files={p.name:sha(p) for p,_ in rows},
      source_manifest_sha256=sha(HERE.parent/'mg-rel-04'/'artifact-manifest.json'),
      definitions=dict(P='positive interface mass',Q='negative interface mass',boundary='boundary signed mass',
        cancellation_ratio='abs(P-Q)/(P+Q), undefined when P+Q=0',
        normalized_absolute_mass='(P+Q)/M',delta='(U-V)/(12M)',
        qualifying='unlike adjacent pairs with unequal reciprocal-degree lattice weights'),
      age_vectors='unavailable; archived parent_age_sha256 cannot support age-stratified analysis',strata=strata)
    OUTPUT.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(output=str(OUTPUT),sha256=sha(OUTPUT),sources=len(rows))))
if __name__=='__main__': main()

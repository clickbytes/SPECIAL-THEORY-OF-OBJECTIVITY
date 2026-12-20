"""Archived REC05 feasibility only. A2 enters via SHA-256 integrity, without parsing outcomes."""
from pathlib import Path
import sys
import numpy as np
from search import Context, matchings, BANDS, overlap, zvalue

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'A1'))
from evidence import BASE, LAB, dump, finish, inputs, sha, verify

sys.path.insert(0,str(LAB/'review05'))
from selection import first_feasible


def stringify(pairs):
    return ' '.join(f'{i}-{j}' for i,j in pairs)


def fixed(archive,h,r):
    key=f'h{h}_r{r}_g3_'
    original=archive[key+'control_edges']
    tags=archive[key+'control_tags']
    ctx=Context(original)
    groups,_,_=first_feasible(ctx.edges,ctx.distance,np.random.default_rng([0x52564335,h,5]))
    slots=sorted(i for group,_ in groups for i in group)
    matches={}
    rows=[]
    for band in BANDS:
        found,attempts,exhausted=matchings(ctx,slots,band,cap=128)
        archived=''
        if band in ('short','far'):
            arm='local' if band=='short' else 'far'
            pairs=[]
            for (a,b,c,d),far in groups:
                pairs.extend([(a,b),(c,d)] if band=='short' else [(a,far[0]),(b,far[1])])
            edges=ctx.try_order(pairs)
            assert all(ctx.eligible[band][i,j] for i,j in pairs)
            assert np.array_equal(edges,archive[key+arm+'_edges'])
            assert np.array_equal(tags,archive[key+arm+'_tags'])
            archived=zvalue(edges)
            found.setdefault(archived,pairs)
        matches[band]=found
        rows.append(dict(history=h,root=r,band=band,slots=' '.join(map(str,slots)),
                         tags_sha256=sha(tags.tobytes()),Z0=ctx.initial,archived_Z=archived,
                         tested=attempts,enumerated_all=int(exhausted),distinct_Z=len(found),
                         min_Z=min(found,default=''),max_Z=max(found,default=''),
                         status='witness' if found else 'no_matching' if not attempts else 'no_witness'))
    common=overlap([matches[k] for k in ('short','middle','far')])
    for j,row in enumerate(rows):
        found=matches[row['band']]
        z=common[j] if j<3 and common else min(found,default=None)
        row.update(witness_Z=z,witness=stringify(found[z]) if found else '',
                   triple_span_Z0=(max(common)-min(common))/ctx.initial if common else '')
    return rows


def main():
    source=inputs(*verify('A2','cuts.csv'),*verify('B1','law-check.json'),
                  LAB/'review05/selection.py',HERE/'search.py')
    with np.load(BASE/'snapshots.npz',allow_pickle=False) as archive:
        rows=[row for h in range(1,33) for r in range(2) for row in fixed(archive,h,r)]
    counts={band:sum(row['band']==band and row['status']=='witness' for row in rows) for band in BANDS}
    counts['paired_triples']=sum(all(any(row['history']==h and row['root']==r and row['band']=='middle' and row['status']=='witness' for row in rows)
                                     for r in (0,1)) for h in range(1,33))
    counts['smallest_observed_relative_span']=min(row['triple_span_Z0'] for row in rows if row['triple_span_Z0']!='')
    counts['history_roots']=64
    dump(HERE/'eligibility.csv',rows)
    finish(__file__,source,['eligibility.csv'],counts,
           'Rebuilt archived switches. Exhaustive perfect matching existence by residual degree recursion. Replayed prefixes, degrees and endpoint roles.',
           'Fixed REC05 slots. Exact no_matching means impossible before connectivity. Witness Z ranges are sampled, limited to 128 matchings in both traversal orders plus archived arms. No gap selection.',
           'Hold Q1 for revised archival design. No new histories.', 'REC05 stream 5, h1..32, deterministic enumeration')


if __name__=='__main__':
    main()

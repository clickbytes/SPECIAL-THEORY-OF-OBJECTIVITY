"""A3r2, feasibility only. Reuse the archived selection algorithm unchanged."""
from pathlib import Path
import gzip
import json
import sys
import os
from collections import Counter
from unittest.mock import patch
import numpy as np
from scipy.stats import beta

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'A3/revision'))
import redesign
from recheck import check
from evidence import LAB, dump, finish, hashes, sha
sys.path.insert(0,str(LAB/'recovery_review01'))
from rec02_check import Network

NS=1312375090


def grow(history,root):
    streams=[np.random.default_rng(np.random.SeedSequence([NS,history,s])) for s in range(4)]
    network=Network(root)
    slots=[]
    for t in range(43):
        i=int(streams[0].integers(1+5*t))
        slots.append(i)
        birth=network.branch(i,*(s.random() for s in streams[1:]))[1]
        network.change(i,birth)
    assert len(network.edges)==216 and len(network.links)==174
    return dict(edges=network.edges,tags=network.tags(),slots=slots,births=list(network.bits))


def assess(h,r):
    graph=grow(h,r)
    key=f'h{h}_r{r}_g3_control_'
    archive={key+k:np.asarray(v,dtype='<i4') for k,v in graph.items()}
    orders=[]
    statuses=[]
    propose=redesign.propose

    class Logged(redesign.Context):
        def try_order(self,pairs):
            result=super().try_order(pairs)
            orders.append([pairs,result is not None])
            return result

    def logged(*args):
        start=len(orders)
        result,status=propose(*args)
        statuses.append([start,len(orders),status])
        return result,status

    with patch.object(redesign,'Context',Logged),patch.object(redesign,'propose',logged):
        row=redesign.assess(archive,h,r)
    assert len(statuses)==row['attempts']<=512
    assert row['feasible']==sum(s=='feasible' for _,_,s in statuses)
    audit={}
    if row['feasible']:
        audit=dict(check(archive,row,True))
        assert audit=={'witnesses':6,'prefixes':60}
        values=[row[k+'_Z'] for k in redesign.BANDS]
        assert max(values)-min(values)==row['span']
    row['passed']=bool(row['feasible'] and 10*row['span']<=row['Z0'])
    return dict(graph=graph,row=row,checks=audit),dict(h=h,r=r,orders=orders,proposals=statuses)


def main():
    frozen=HERE/'FREEZE.sha256'
    source={name:digest for digest,name in (line.split(None,1) for line in frozen.read_text().splitlines())}
    assert source==hashes([LAB/k for k in source])
    source.update(hashes([frozen]))
    records=[]
    traces=[]
    for h in range(1,9):
        for r in (0,1):
            record,trace=assess(h,r)
            records.append(record)
            traces.append(trace)
        assert records[-1]['graph']['slots']==records[-2]['graph']['slots']
    rows=[x['row'] for x in records]
    paired=lambda predicate:sum(all(predicate(r) for r in rows[i:i+2]) for i in range(0,16,2))
    n=paired(lambda r:r['passed'])
    summary=dict(paired_pass=n,paired_n=8,decision='REVIEW_DISTANCE_ONLY' if n==8 else 'HOLD',
                 interval95=[float(beta.ppf(.025,n,9-n)) if n else 0,
                             float(beta.ppf(.975,n+1,8-n)) if n<8 else 1],
                 attempts=sum(x['attempts'] for x in rows),feasible_proposals=sum(x['feasible'] for x in rows))
    for pct in (0,1,5,10):
        def under(r):
            return bool(r['feasible'] and 100*r['span']<=pct*r['Z0'])
        summary[str(pct)]=dict(roots=sum(map(under,rows)),paired=paired(under))
    for band in (*redesign.BANDS,'all'):
        def varied(r):
            return all(r.get(k+'_distinct_Z',0)>1 for k in (redesign.BANDS if band=='all' else [band]))
        summary[band]=dict(roots=sum(map(varied,rows)),paired=paired(varied))
    dump(HERE/'pilot.json',dict(records=records,summary=summary))
    log=HERE/'trace.json.gz'
    data=gzip.compress(json.dumps(traces,separators=(',',':')).encode(),mtime=0)
    if log.exists():
        assert gzip.decompress(log.read_bytes())==gzip.decompress(data)
    else:
        tmp=log.with_suffix('.tmp')
        tmp.write_bytes(data)
        os.replace(tmp,log)
    finish(__file__,source,['pilot.json','trace.json.gz'],summary,
           'Recomputed witness distances and pre-deletion volumes, all switch prefixes and paired slots.',
           'Eight paired pilot histories only. Exact binomial interval on complete-pair success. Selection measures feasibility only.',
           'Return to Q for review. No release of further growth.',
           '1312375090 h1..8 streams 0..3, deterministic optimizer Random(5)')


if __name__=='__main__':
    main()

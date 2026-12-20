"""Whole-history paired active source telemetry and independent event audit."""
import argparse
import copy
import hashlib
import json
from pathlib import Path
import sys
import traceback
from unittest.mock import patch
import numpy as np
from scipy.stats import beta, t

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
B=LAB/'runs/NEXT-96/hour1/B'
sys.path[:0]=[str(LAB/'recovery05'),str(B/'B3')]
import matched
from independent import solve

rec=matched.parent.rec
KERNELS=('candidate','balanced','identity')
LEVELS=(3,4,5)
N=32
START=0x4d334141
GROWTH=0x4d334142
ANALYSIS=0x4d334143
M0=216
END=7776
STEPS=(END-M0)//5

def rng(namespace,h,role):
    return np.random.default_rng([namespace,h,role])

def draws(h):
    with patch.object(rec,'NS',GROWTH):
        return rec.Draws.make(h),rng(GROWTH,h,4).random((END-1)//5)

def start(h,r):
    with patch.object(rec,'NS',START),patch.object(matched,'NS',START):
        base=rec.Growth(r)
        base.grow(rec.Draws.make(h),3)
        graphs,info=matched.shock(base,h)
    return graphs,info

def neighbors(graph,i):
    u,v=graph.edges[i]
    return (graph.incident[u]|graph.incident[v])-{i}

def contribution(graph,i):
    near=neighbors(graph,i)
    if not near:
        return 12*(1-graph.tags[i])
    assert len(near)<=4 and 12%len(near)==0
    return 12*sum(1-graph.tags[j] for j in near)//len(near)

def neighbor_sum(graph):
    return sum(contribution(graph,i) for i in range(len(graph.edges)))

def balanced_sum(graph):
    # Independent exact check: off-diagonal probability is 1/max(k_i,k_j).
    # In units 1/12 these are all integers.
    total=0
    for i,tag in enumerate(graph.tags):
        near=neighbors(graph,i)
        weight=12
        val=0
        for j in near:
            w=12//max(len(near),len(neighbors(graph,j)))
            weight-=w
            val+=w*(1-graph.tags[j])
        assert weight>=0
        total+=val+weight*(1-tag)
    return total

def birth_rule(graph,kernel,d,a):
    e=len(graph.births)
    i=int(d.slots[e])
    old=graph.tags[i]
    if d.inherit[e]<.5:
        return old
    if d.innovate[e]<.25:
        return 1-old
    near=sorted(neighbors(graph,i),key=graph.edges.__getitem__)
    if not near or kernel=='identity':
        return old
    j=near[int(d.neighbor[e]*len(near))]
    if kernel=='balanced' and a[e]>=min(1.,len(near)/len(neighbors(graph,j))):
        return old
    return graph.tags[j]

class Tracker:
    def __init__(self,graph):
        self.graph=copy.deepcopy(graph)
        self.count=len(graph.tags)-sum(graph.tags)
        self.neighbor=neighbor_sum(graph)

    def advance(self,kernel,d,a):
        g=self.graph
        e=len(g.births)
        i=int(d.slots[e])
        u,v=g.edges[i]
        affected=g.incident[u]|g.incident[v]
        self.neighbor-=sum(contribution(g,j) for j in affected)
        birth=birth_rule(g,kernel,d,a)
        self.count+=6*(1-birth)-(1-g.tags[i])
        g.step(d,{e:birth})
        after=(g.incident[u]|g.incident[v])|set(range(len(g.edges)-6,len(g.edges)))
        self.neighbor+=sum(contribution(g,j) for j in after)
        return 1-birth

    def verify(self,balanced=False):
        g=self.graph
        assert self.count==len(g.tags)-sum(g.tags)
        assert self.neighbor==neighbor_sum(g)
        if balanced:
            assert balanced_sum(g)==12*self.count

    def metric(self):
        g=self.graph
        m=len(g.edges)
        b,s=solve(g.edges,len(g.incident))
        return np.array([b,s+(2*m+1)*b],dtype=np.int64)

def probability(row,m,kernel):
    dc=int(row[1,0])-int(row[0,0])
    dn=int(row[1,1])-int(row[0,1])
    numerator=12*dc+dn if kernel=='candidate' else 24*dc
    return numerator/(32*m)

def normalize(bz,m):
    b,z=np.asarray(bz)
    return np.array([b/m,(z-(2*m+1)*b)/(2*m*m)])

def forecast(initial,telemetry,kernel):
    passive=initial.astype(float)
    source=np.zeros(2)
    result=[]
    f=[]
    for j,row in enumerate(telemetry):
        m=M0+5*j
        p=probability(row,m,kernel)
        f.append(p)
        mult=np.array([1+1/m,1+11/m])
        passive*=mult
        source=source*mult+p*np.array([1,16*m+32])
        if m+5 in (1296,7776):
            w=np.ones(2)
            direct=np.zeros(2)
            for k,forcing in reversed(list(enumerate(f))):
                size=M0+5*k
                direct+=w*forcing*np.array([1,16*size+32])
                w*=np.array([1+1/size,1+11/size])
            np.testing.assert_allclose(passive,initial*w,rtol=2e-13,atol=1e-10)
            np.testing.assert_allclose(source,direct,rtol=2e-13,atol=1e-7)
            result.append((passive.copy(),source.copy()))
    return result

def pair(graphs,kernel,d,a,audit=False):
    tracks=[Tracker(graphs[k]) for k in ('local','far')]
    telemetry=np.empty((STEPS,2,3),dtype=np.int32)
    endpoints=[]
    incremental=np.zeros(2)
    independent=None
    if audit and kernel=='candidate':
        independent=[copy.deepcopy(graphs[k]) for k in ('local','far')]
    for tr in tracks:
        tr.verify(True)
    initial=tracks[1].metric()-tracks[0].metric()
    endpoints.append([t.metric().tolist() for t in tracks])
    for j in range(STEPS):
        m=M0+5*j
        audit_step=audit and m<1296
        if audit_step:
            for tr in tracks:
                tr.verify(True)
            old=tracks[1].metric()-tracks[0].metric()
        for arm,tr in enumerate(tracks):
            telemetry[j,arm,:2]=tr.count,tr.neighbor
            telemetry[j,arm,2]=tr.advance(kernel,d,a)
            if audit_step and independent is not None:
                g=independent[arm]
                g.step(d)
                assert g.edges==tr.graph.edges and g.tags==tr.graph.tags
        if kernel=='identity':
            assert telemetry[j,0,0]==telemetry[j,1,0]
            assert telemetry[j,0,2]==telemetry[j,1,2]
        if audit_step:
            actual=tracks[1].metric()-tracks[0].metric()
            mult=np.array([1+1/m,1+11/m])
            expected=old*mult+probability(telemetry[j],m,kernel)*np.array([1,16*m+32])
            incremental=mult*incremental+(actual-expected)
        if m+5 in (1296,7776):
            for tr in tracks:
                tr.verify(audit)
            endpoints.append([t.metric().tolist() for t in tracks])
    forecasts=forecast(initial,telemetry,kernel)
    metrics=[]
    for i,(p,s) in enumerate(forecasts,1):
        m=6**LEVELS[i]
        observed=np.array(endpoints[i][1])-np.array(endpoints[i][0])
        if audit and m==1296:
            np.testing.assert_allclose(observed-p-s,incremental,rtol=2e-12,atol=1e-6)
        values=dict(passive=normalize(p,m),source=normalize(s,m),
                    forced=normalize(p+s,m),observed=normalize(observed,m))
        values={k:v.tolist() for k,v in values.items()}
        metrics.append(values)
    return telemetry,dict(endpoints=endpoints,metrics=metrics,audit=audit)

def generate():
    data={}
    rows=[]
    for h in range(1,N+1):
        for r in (0,1):
            try:
                graphs,info=start(h,r)
            except RuntimeError as err:
                rows.append(dict(history=h,root=r,stage='selection',error=str(err)))
                continue
            except Exception:
                rows.append(dict(history=h,root=r,stage='selection',error=traceback.format_exc()))
                continue
            row=dict(history=h,root=r,starts={k:dict(edges=graphs[k].edges,tags=graphs[k].tags) for k in ('local','far')},switches=info,kernels={})
            d,a=draws(h)
            for kernel in KERNELS:
                try:
                    record,result=pair(graphs,kernel,d,a,audit=(h==1))
                    data[f'h{h}_r{r}_{kernel}']=record
                    row['kernels'][kernel]=result
                except Exception:
                    row.setdefault('errors',{})[kernel]=traceback.format_exc()
            rows.append(row)
        print('Completed history',h,flush=True)
    return rows,data

def analyze(rows):
    complete=[h for h in range(1,N+1) if all(len(row.get('kernels',{}))==3 for row in rows if row['history']==h)]
    n=len(complete)
    nfeasible=sum(all('starts' in row for row in rows if row['history']==h) for h in range(1,N+1))
    feasibility=[float(beta.ppf(.025,nfeasible,N-nfeasible+1)) if nfeasible else 0,
                 float(beta.ppf(.975,nfeasible+1,N-nfeasible)) if nfeasible<N else 1]
    result=dict(attempted=N,selection_feasible=nfeasible,feasibility_interval95=feasibility,complete=n,rows=[])
    if n<2:
        return result
    idx=np.random.default_rng([ANALYSIS,0]).integers(n,size=(20000,n))
    lookup={(row['history'],row['root']):row for row in rows if row['history'] in complete}
    for kernel in KERNELS:
        for i,g in enumerate((4,5)):
            for j,name in enumerate(('B_over_M','U')):
                vals=np.array([[[lookup[h,r]['kernels'][kernel]['metrics'][i][k][j] for k in ('passive','source','forced','observed')] for r in (0,1)] for h in complete])
                block=vals.mean(axis=1)
                p,s,f,o=block.T
                width=t.isf(.025/36,n-1)
                record=dict(kernel=kernel,g=g,statistic=name,means=dict(zip(('passive','source','forced','observed'),block.mean(axis=0).tolist())),n=n)
                margin=.05*abs(p.mean())
                for k,v in [('source',s),('passive_residual',o-p),('forced_residual',o-f)]:
                    mu=float(v.mean())
                    half=float(width*v.std(ddof=1)/np.sqrt(n))
                    if margin==0:
                        decision='zero_target'
                    elif abs(mu)+half<=margin:
                        decision='inside'
                    elif abs(mu)-half>margin:
                        decision='outside'
                    else:
                        decision='unresolved'
                    record[k]=dict(mean=mu,ci=[mu-half,mu+half],
                                  bootstrap_pointwise=np.quantile(v[idx].mean(axis=1),[.025,.975]).tolist(),margin=margin,decision=decision)
                record['mse_delta']=float(((o-f)**2-(o-p)**2).mean())
                record['root_means']={str(r):dict(zip(('passive','source','forced','observed'),vals[:,r].mean(axis=0).tolist())) for r in (0,1)}
                result['rows'].append(record)
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--output',type=Path,default=HERE)
    args=parser.parse_args()
    args.output.mkdir(parents=True,exist_ok=True)
    rows,data=generate()
    summary=analyze(rows)
    for filename,obj in [('histories.json',rows),('summary.json',summary)]:
        path=args.output/filename
        tmp=path.with_suffix('.tmp')
        tmp.write_text(json.dumps(obj,indent=2,allow_nan=False)+'\n')
        tmp.replace(path)
    path=args.output/'telemetry.npz'
    tmp=path.with_suffix('.tmp.npz')
    np.savez_compressed(tmp,**data)
    tmp.replace(path)
    print(summary['complete'], 'complete histories')

if __name__=='__main__':
    main()

"""Fresh coupled candidate vs identity at equal effective flip rate."""
import ctypes
import hashlib
import importlib.util
import json
from pathlib import Path
import sys
import tempfile
import numpy as np
from scipy.stats import t,binomtest

HERE=Path(__file__).resolve().parent
LAB=HERE.parents[1]
spec=importlib.util.spec_from_file_location('sign_support',HERE.parent/'next-decision-E4-sign-transfer'/'experiment.py')
support=importlib.util.module_from_spec(spec)
spec.loader.exec_module(support)
NS=0x51344652
support.NS=NS
PAIRS=(((10,10),(70,30)),((20,20),(80,80)))
G=6

def hash_array(x):
    return hashlib.sha256(np.ascontiguousarray(x).tobytes()).hexdigest()

def draw(h,g):
    count=(6**g-1)//5
    parent=np.random.default_rng([NS,h,0])
    slots=np.array([parent.integers(1+5*i) for i in range(count)])
    u=np.random.default_rng([NS,h,1]).random(count)
    neighbor=np.random.default_rng([NS,h,2]).random(count)
    ages=np.empty(count,dtype=int);birth=[0]
    for i,slot in enumerate(slots,1):
        ages[i-1]=i-birth[slot]
        birth[slot]=birth[-1];birth.pop();birth.extend([i]*6)
    return support.Draws(slots,u,u,neighbor),ages

def grow(root,stream,q,e,identity=False):
    f=(100-q)*e
    r=(100-q)*(100-e)
    graph=support.Growth(root)
    births=[]
    for i,slot in enumerate(stream.slots):
        tag=graph.tags[slot]
        if stream.inherit[i]<f/10000:
            tag=1-tag
        elif not identity and stream.inherit[i]<(f+r)/10000:
            a,b=graph.edges[slot]
            near=sorted((graph.incident[a]|graph.incident[b])-{slot},key=graph.edges.__getitem__)
            if near:
                tag=graph.tags[near[int(stream.neighbor[i]*len(near))]]
        births.append(tag)
        graph.step(stream,births)
    return graph,np.array(births,dtype=np.uint8)

def shuffle(h,seq,ages,kind,g):
    rng=np.random.default_rng([NS,h,4 if kind=='exact' else 5])
    result=seq.copy();start=0; strata=[]
    for gen in range(3,g+1):
        stop=(6**gen-1)//5
        group=np.floor(np.log2(ages[start:stop])).astype(int) if kind=='age' else np.zeros(stop-start,dtype=int)
        for k in np.unique(group):
            ids=np.flatnonzero(group==k)+start
            result[ids]=rng.permutation(seq[ids])
            assert int(result[ids].sum())==int(seq[ids].sum())
            strata.append([gen,int(k),len(ids),int(seq[ids].sum())])
        start=stop
    assert start==len(seq)
    return result,strata

def diagnostics(graph,h,root,f,g,mask,check):
    # Same perturbation stream by f, history and root, regardless of q/e or arm.
    return support.perturb(graph,h,root,f,0,g,mask,check)

def controls(mask):
    stream,_=draw(100001,3)
    for pair in PAIRS:
        for q,e in pair:
            f=(100-q)*e;r=(100-q)*(100-e)
            for root in (0,1):
                graph,seq=grow(root,stream,q,e)
                native=support.native.TrackedGraph(root)
                for i,slot in enumerate(stream.slots):
                    edge=native.edges[int(slot)]
                    bit=native.tags[edge]
                    if stream.inherit[i]<f/10000:bit=1-bit
                    elif stream.inherit[i]<(f+r)/10000:
                        adjacent=sorted(native.neighbors(edge))
                        if adjacent:bit=native.tags[adjacent[int(stream.neighbor[i]*len(adjacent))]]
                    assert bit==seq[i]
                    native.replace(int(slot),bit)
                assert native.edges==graph.edges
                assert [native.tags[a] for a in native.edges]==graph.tags
    for n,edges,val in ((10,[(i,(i+1)%10) for i in range(10)],0.),(200,[(i,i+1) for i in range(199)],128/200)):
        assert abs(mask.run(edges,n,True)['F64']-val)<1e-14

def history(h,mask):
    stream,ages=draw(h,G)
    rows=[]
    for pair in PAIRS:
        f=(100-pair[0][0])*pair[0][1]
        assert all((100-q)*e==f for q,e in pair)
        for root in (0,1):
            identity_reference=None
            for q,e in pair:
                for kernel in ('candidate','identity'):
                    graph,seq=grow(root,stream,q,e,kernel=='identity')
                    row=dict(q=q,epsilon=e,f=f,root=root,kernel=kernel,sequence=support.sequence_receipt(seq),
                             source=diagnostics(graph,h,root,f,G,mask,h in (1,32)),shuffles={})
                    del graph
                    for kind in ('exact','age'):
                        perm,strata=shuffle(h,seq,ages,kind,G)
                        graph=support.Growth(root);graph.grow(stream,G,perm)
                        row['shuffles'][kind]=dict(sequence=support.sequence_receipt(perm),strata=strata,
                           diagnostics=diagnostics(graph,h,root,f,G,mask,h in (1,32)))
                        del graph
                    if kernel=='identity':
                        # Full data objects except parameter keys must be identical.
                        payload={k:v for k,v in row.items() if k not in ('q','epsilon')}
                        if identity_reference is None:identity_reference=payload
                        else:assert identity_reference==payload
                    rows.append(row)
    return dict(history=h,rows=rows,status='COMPUTED')

def summarize(files):
    records=[json.loads(p.read_text()) for p in files]
    good=[r for r in records if r['status']=='COMPUTED']
    rows=[]
    for rec in good:
        index={(r['q'],r['epsilon'],r['root'],r['kernel']):r for r in rec['rows']}
        block={}
        for pair in PAIRS:
            f=(100-pair[0][0])*pair[0][1]
            for kind in ('exact','age'):
                cx=[]
                for root in (0,1):
                    a,b=[index[q,e,root,'candidate'] for q,e in pair]
                    benefit=lambda r:r['shuffles'][kind]['diagnostics']['disturbed']['F64']-r['source']['disturbed']['F64']
                    v=benefit(a)-benefit(b)
                    block[f'{f}/{kind}/r{root}']=v;cx.append(v)
                block[f'{f}/{kind}/pooled']=float(np.mean(cx))
        rows.append(block)
    names=list(rows[0]); x=np.array([[r[k] for k in names] for r in rows])
    assert x.shape==(len(good),12)
    ci=t.ppf(1-.05/(2*len(names)),len(good)-1)*x.std(axis=0,ddof=1)/np.sqrt(len(good))
    result=dict(attempts=len(records),complete=len(good),columns=names,
      contrasts={k:dict(mean=float(a),lower=float(a-d),upper=float(a+d),
       equivalent=bool(a-d>-.02 and a+d<.02 and len(good)==32),
       positive=int((x[:,i]>0).sum()),sign_p=float(binomtest(int((x[:,i]>0).sum()),int((x[:,i]!=0).sum())).pvalue) if np.any(x[:,i]!=0) else 1.)
       for i,(k,a,d) in enumerate(zip(names,x.mean(axis=0),ci))},paired_rows=rows)
    support.atomic(HERE/'summary.json',result)
    print(json.dumps({k:v for k,v in result.items() if k!='paired_rows'},indent=2))

if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        mask=support.Mask(tmp);controls(mask)
        for h in range(1,33):
            path=HERE/'records'/f'h{h:02d}.json'
            if not path.exists():
                try:record=history(h,mask)
                except Exception as exc:record=dict(history=h,status='TECHNICAL',error=repr(exc))
                support.atomic(path,record)
            print(h,json.loads(path.read_text())['status'],flush=True)
    summarize(sorted((HERE/'records').glob('h*.json')))

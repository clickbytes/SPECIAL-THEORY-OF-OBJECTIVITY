"""Exploratory new-start transfer and fixed archive terminal checks."""
import csv
import json
import sys
from pathlib import Path
from unittest.mock import patch
import numpy as np
from scipy.stats import t, beta
import mpmath as mp

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[1]
B = LAB / 'runs/NEXT-96/hour1/B'
sys.path[:0] = [str(B/'complexity'), str(B/'canonical'), str(LAB/'recovery05')]
import genealogy as ge
from project import product
import matched
from B1.check import deletion

START = 0x4d323041
NEW = 0x4d323042
ARCHIVE = 0x4d323043
K = 32
N = 32

def new_starts():
    rows, states = [], {}
    for h in range(1, N+1):
        for r in (0,1):
            with patch.object(matched, 'NS', START), patch.object(matched.parent.rec,'NS',START):
                base = matched.parent.rec.Growth(r)
                base.grow(matched.parent.rec.Draws.make(h),3)
                try:
                    graphs, info = matched.shock(base,h)
                except RuntimeError as err:
                    rows.append(dict(history=h,root=r,error=str(err)))
                    continue
            local, far = (graphs[arm].edges for arm in ('local','far'))
            states[h,r] = ge.prepare(local,far)
            rows.append(dict(history=h,root=r,local=local,far=far,info=info))
    return rows, states

def forecast(state, m):
    b = sum(state[2])
    z = sum(sign*(u+1)*(433-u) for sign,i,u,inside in state[0])
    with mp.workdps(60):
        eb = product(1,m)*b
        return float(eb/m), float((product(11,m)*z-(2*m+1)*eb)/(2*m*m))

def explicit(state, ns, h, k, r, m):
    rng = np.random.default_rng([ns,h,k,r])
    counts = rng.multinomial((m-216)//5,rng.dirichlet([.2]*216)).tolist()
    table = {}
    for i in state[1]:
        offsets, stack = [], [(counts[i],0)]
        while stack:
            n,base = stack.pop()
            if n==0:
                offsets.append(base)
            elif n==1:
                offsets.extend((base,base+10))
            else:
                x,y,z = rng.multinomial(n-1,rng.dirichlet([.2,.2,.8])).tolist()
                stack.extend([(y,base+10*(x+z+1)),(x,base)])
        assert offsets==sorted(offsets) and offsets[0]==0 and offsets[-1]==10*counts[i]
        table[i]=offsets
    b=s=0
    for sign,i,u,inside in state[0]:
        base=u+10*sum(counts[j] for j in inside)
        for offset in table[i]:
            left=base+offset
            assert 0<left<2*m
            b+=sign
            s+=sign*left*(2*m-left)
    return b,s

def cell_rows(states, g, namespace, writer, conditional):
    histories = [h for h in range(1,N+1) if all((h,r) in states for r in (0,1))]
    m=6**g
    preds=np.array([[forecast(states[h,r],m) for r in (0,1)] for h in histories])
    draws=np.empty((K,len(histories),2,2))
    checks=0
    for k in range(K):
        for i,h in enumerate(histories):
            for r in (0,1):
                state=states[h,r]
                ns=namespace+256*g
                b,s=ge.sample(state,ns,h,k,r,m=m)
                if i==0 and k in (0,K-1):
                    assert (b,s)==explicit(state,ns,h,k,r,m)
                    checks+=1
                writer.writerow([g,h,r,k,b,s])
                draws[k,i,r]=b/m,s/(2*m*m)
    def pool(x):
        return np.concatenate([x,x.mean(axis=-2,keepdims=True)],axis=-2).reshape(*x.shape[:-2],6)
    p=pool(preds)
    target=p.mean(axis=0)
    x=pool(draws)
    obs=x.mean(axis=(0,1))
    blocks=(x-p).mean(axis=1 if conditional else 0)
    n=len(blocks)
    rng=np.random.default_rng([namespace,g,999])
    bs=np.concatenate([blocks[rng.integers(n,size=(1000,n))].mean(axis=1) for i in range(20)])
    widths=t.isf(.025/24,n-1)*blocks.std(axis=0,ddof=1)/np.sqrt(n)
    out={}
    for i,name in enumerate(('T_B','T_U','D_B','D_U','pooled_B','pooled_U')):
        err=obs[i]-target[i]
        margin=.05*abs(target[i])
        ci=[err-widths[i],err+widths[i]]
        decision='unclassified' if margin==0 else 'inside' if abs(err)+widths[i]<margin else 'outside' if abs(err)-widths[i]>margin else 'unresolved'
        out[name]=dict(expected=target[i],observed=obs[i],margin=margin,error=err,ci=ci,
            bootstrap_ci=np.quantile(bs[:,i],[.025/24,1-.025/24]).tolist(),predicted_history_sd=p[:,i].std(ddof=1),decision=decision)
    return dict(pairs=len(histories),independent_blocks=n,explicit_checks=checks,cells=out)

def main():
    rows,states=new_starts()
    (HERE/'starts.json').write_text(json.dumps(rows,indent=2)+'\n')
    n=sum(all((h,r) in states for r in (0,1)) for h in range(1,N+1))
    assert n>=2
    for row in rows:
        if 'error' not in row:
            state=states[row['history'],row['root']]
            assert sum(state[2])==deletion(row['far'])[0]['B']-deletion(row['local'])[0]['B']
            zero=ge.prepare(row['local'],row['local'])
            assert ge.sample(zero,NEW,0,0,0,m=6**5)==(0,0)
    results=dict(new_start_feasibility=dict(n=n,total=N,exact95=[float(beta.ppf(.025,n,N-n+1)),float(beta.ppf(.975,n+1,N-n)) if n<N else 1]))
    archived=ge.inputs()
    with (HERE/'raw.csv').open('w',newline='') as stream:
        writer=csv.writer(stream,lineterminator='\n')
        writer.writerow(['g','history','root','repeat','delta_B','delta_S'])
        results['g9_new']=cell_rows(states,9,NEW,writer,False)
        for g in (10,11,12):
            results[f'g{g}_archive']=cell_rows(archived,g,ARCHIVE,writer,True)
            print('Completed level',g,flush=True)
    (HERE/'moments.json').write_text(json.dumps(results,indent=2,allow_nan=False)+'\n')

if __name__=='__main__':
    main()

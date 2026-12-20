"""Audit telemetry without importing the experiment's source integrator."""
import argparse
import json
from pathlib import Path
import tempfile
import subprocess
import sys
import numpy as np
from scipy.stats import t

HERE=Path(__file__).resolve().parent
KERNELS=('candidate','balanced','identity')

def audit():
    rows=json.loads((HERE/'histories.json').read_text())
    summary=json.loads((HERE/'summary.json').read_text())
    assert len(rows)==64 and {(r['history'],r['root']) for r in rows}=={(h,r) for h in range(1,33) for r in (0,1)}
    comparisons=[]
    checked=0
    with np.load(HERE/'telemetry.npz',allow_pickle=False) as archive:
        expected={f"h{r['history']}_r{r['root']}_{kernel}" for r in rows for kernel in r.get('kernels',{})}
        assert set(archive.files)==expected
        for row in rows:
            h,r=row['history'],row['root']
            for kernel,case in row.get('kernels',{}).items():
                a=archive[f'h{h}_r{r}_{kernel}']
                assert a.shape==(1512,2,3) and np.issubdtype(a.dtype,np.integer)
                sizes=np.arange(216,7776,5,dtype=np.int64)
                assert np.all((0<=a[:,:,0])&(a[:,:,0]<=sizes[:,None]))
                assert np.all((0<=a[:,:,1])&(a[:,:,1]<=12*sizes[:,None]))
                assert np.all((a[:,:,2]==0)|(a[:,:,2]==1))
                # C_next = C + 6Y − A with parent A∈{0,1}.
                parent=a[:-1,:,0]+6*a[:-1,:,2]-a[1:,:,0]
                assert np.all((parent==0)|(parent==1))
                assert np.array_equal(a[0,:,0], [sum(1-x for x in row['starts'][k]['tags']) for k in ('local','far')])
                delta=a[:,1,:2]-a[:,0,:2]
                f=(12*delta[:,0]+delta[:,1]) if kernel=='candidate' else 24*delta[:,0]
                if kernel=='identity':
                    assert not np.any(f)
                initial=np.diff(np.asarray(case['endpoints'][0],dtype=np.longdouble),axis=0)[0]
                for i,M in enumerate((1296,7776)):
                    count=(M-216)//5
                    sizes0=sizes[:count].astype(np.longdouble)
                    steps=np.column_stack([1+1/sizes0,1+11/sizes0])
                    tails=np.ones_like(steps)
                    tails[:-1]=np.cumprod(steps[:0:-1],axis=0)[::-1]
                    source=np.sum(tails*np.column_stack([np.ones(count),16*sizes0+32])*(f[:count]/(32*sizes0))[:,None],axis=0)
                    passive=np.prod(steps,axis=0)*initial
                    actual=np.diff(np.asarray(case['endpoints'][i+1],dtype=np.longdouble),axis=0)[0]
                    matrix=np.asarray([[1/np.longdouble(M),0],[-np.longdouble(2*M+1)/(2*M*M),1/np.longdouble(2*M*M)]])
                    for k,v in [('source',source),('passive',passive),('forced',source+passive),('observed',actual)]:
                        np.testing.assert_allclose(case['metrics'][i][k],matrix@v,rtol=3e-12,atol=2e-12)
                    checked+=1
                comparisons.append((h,r,kernel,int(np.sum(a[:,0,2]!=a[:,1,2]))))
    print('Independent long-double source and endpoint audit:',checked,'endpoint rows')
    print('Mismatched births by kernel:',{k:sum(v[3] for v in comparisons if v[2]==k) for k in KERNELS})
    complete=[h for h in range(1,33) if all(len(row.get('kernels',{}))==3 for row in rows if row['history']==h)]
    assert len(complete)==summary['complete']
    for cell in summary['rows']:
        key=cell['kernel']
        i=(4,5).index(cell['g'])
        j=('B_over_M','U').index(cell['statistic'])
        vals=[]
        for h in complete:
            v=[row['kernels'][key]['metrics'][i] for row in rows if row['history']==h]
            vals.append([sum(x[k][j] for x in v)/2 for k in ('passive','source','forced','observed')])
        p,s,f,o=np.array(vals).T
        for name,v in [('source',s),('passive_residual',o-p),('forced_residual',o-f)]:
            mu=float(np.mean(v))
            half=float(t.ppf(1-.025/36,len(v)-1)*np.std(v,ddof=1)/np.sqrt(len(v)))
            np.testing.assert_allclose(cell[name]['ci'],[mu-half,mu+half],rtol=3e-12,atol=2e-12)
    print('Independent simultaneous interval audit:',len(summary['rows'])*3,'intervals')

def replay():
    with tempfile.TemporaryDirectory() as output:
        subprocess.run([sys.executable,str(HERE/'experiment.py'),'--output',output],check=True)
        for fname in ('histories.json','summary.json','telemetry.npz'):
            assert (HERE/fname).read_bytes()==(Path(output)/fname).read_bytes(),fname
    print('Three artifacts reproduced byte-for-byte')

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--replay',action='store_true')
    args=parser.parse_args()
    audit()
    if args.replay:
        replay()

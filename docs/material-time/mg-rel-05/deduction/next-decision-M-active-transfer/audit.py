"""Independent integer telemetry and long-double weighting audit."""
import argparse
import hashlib
import json
from pathlib import Path
import tempfile
import subprocess
import sys
import numpy as np
from scipy.stats import t
HERE=Path(__file__).resolve().parent

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def inspect(folder,attempts,end_for,stem):
    pairs=[]
    endpoints=0
    events=0
    for h in range(1,attempts+1):
        path=folder/'history'/f'h{h:03d}.json'
        row=json.loads(path.read_text())
        datafile=path.with_suffix('.npz')
        assert row['history']==h and row['freeze']==digest(folder/'FREEZE.sha256')
        assert row['data_sha256']==digest(datafile)
        with np.load(datafile,allow_pickle=False) as data:
            assert set(data.files)=={f"r{x['root']}_{kernel}" for x in row['rows'] for kernel in x.get('kernels',{})}
            for r in row['rows']:
                for kernel,result in r.get('kernels',{}).items():
                    raw=data[f"r{r['root']}_{kernel}"]
                    end=end_for(h)
                    m=np.arange(216,end,5,dtype=np.int64)
                    assert raw.shape==(len(m),2,3) and np.issubdtype(raw.dtype,np.integer)
                    assert np.all((raw[:,:,0]>=0)&(raw[:,:,0]<=m[:,None]))
                    assert np.all((raw[:,:,1]>=0)&(raw[:,:,1]<=12*m[:,None]))
                    assert np.all((raw[:,:,2]==0)|(raw[:,:,2]==1))
                    parent=raw[:-1,:,0]+6*raw[:-1,:,2]-raw[1:,:,0]
                    assert np.all((parent==0)|(parent==1))
                    assert np.array_equal(raw[0,:,0], [sum(1-t for t in r['starts'][k]['tags']) for k in ('local','far')])
                    delta=raw[:,1,:2]-raw[:,0,:2]
                    init=np.diff(np.asarray(result['initial'],dtype=np.longdouble),axis=0)[0]
                    for M,values in result['results'].items():
                        M=int(M)
                        n=(M-216)//5
                        sizes=m[:n].astype(np.longdouble)
                        a=np.column_stack([1+1/sizes,1+11/sizes])
                        w=np.ones_like(a)
                        w[:-1]=np.cumprod(a[:0:-1],axis=0)[::-1]
                        f1=24*delta[:n,0]/(32*sizes)
                        f2=(delta[:n,1]-12*delta[:n,0])/(32*sizes) if kernel=='candidate' else np.zeros(n)
                        weights=w*np.column_stack([np.ones(n),16*sizes+32])
                        comp=np.sum(weights*f1[:,None],axis=0)
                        direct=np.sum(weights*f2[:,None],axis=0)
                        passive=init*np.prod(a,axis=0)
                        observed=np.diff(np.asarray(values['endpoints'],dtype=np.longdouble),axis=0)[0]
                        mat=np.array([[1/np.longdouble(M),0],[-np.longdouble(2*M+1)/(2*M*M),1/np.longdouble(2*M*M)]])
                        for name,x in [('passive',passive),('composition',comp),('direct',direct),('source',comp+direct),('forced',passive+comp+direct),('observed',observed)]:
                            np.testing.assert_allclose(values[name],mat@x,rtol=3e-12,atol=2e-12)
                        endpoints+=1
                    events+=len(m)
        if all(len(x.get('kernels',{}))==2 for x in row['rows']) and len(row['rows'])==2:
            pairs.append(row)
    print(stem, 'audited',endpoints,'endpoints and',events,'paired kernel events',flush=True)
    return pairs

def primary(rows,summary):
    vals=np.array([np.mean([np.array(x['kernels']['candidate']['results']['7776']['source'])-np.array(x['kernels']['balanced']['results']['7776']['source']) for x in r['rows']],axis=0) for r in rows])
    assert len(rows)==summary['complete']
    for j,key in enumerate(('B_over_M','U')):
        mu=vals[:,j].mean()
        width=t.ppf(1-.025/2,len(rows)-1)*vals[:,j].std(ddof=1)/np.sqrt(len(rows))
        cell=summary['cells'][key]
        np.testing.assert_allclose([mu-width,mu+width],cell['ci'],rtol=3e-12,atol=2e-12)
        assert cell['decision']==('inside' if abs(mu)+width<=cell['margin'] else 'outside' if abs(mu)-width>cell['margin'] else 'unresolved')
    print('Independent two-cell equivalence audit passed',flush=True)

def replay(folder,script):
    with tempfile.TemporaryDirectory() as output:
        subprocess.run([sys.executable,str(folder/script),'--output',output],check=True)
        other=Path(output)
        files=[*sorted((folder/'history').glob('*')),folder/'summary.json']
        for original in files:
            assert original.read_bytes()==(other/original.relative_to(folder)).read_bytes(),original
    print('Full off-ledger replay reproduced',len(files),'artifacts byte-for-byte',flush=True)

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--replay',action='store_true')
    args=parser.parse_args()
    pairs=inspect(HERE,96,lambda h:46656 if h<=16 else 7776,'Transfer')
    primary(pairs,json.loads((HERE/'summary.json').read_text()))
    if args.replay:
        replay(HERE,'transfer.py')

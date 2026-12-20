"""Independent packed sequence, slot genealogy, exact/age-strata and active count audit."""
import hashlib
import json
from pathlib import Path
import numpy as np

HERE=Path(__file__).resolve().parent
NS=0x51344652
COUNT=(6**6-1)//5

def unpack(record):
    a=np.unpackbits(np.frombuffer(bytes.fromhex(record['packed_hex']),dtype=np.uint8),bitorder='little')[:record['length']]
    assert len(a)==COUNT and hashlib.sha256(a.tobytes()).hexdigest()==record['sha256']
    return a

def lineage(history):
    rng=np.random.default_rng([NS,history,0]);slots=[0];parents=[]
    for i in range(1,COUNT+1):
        index=int(rng.integers(len(slots)));parents.append(slots[index])
        slots[index]=slots[-1];slots.pop();slots.extend([i]*6)
    return np.array(parents)

def active_count(seq,parents,root):
    bits=np.r_[np.uint8(root),seq].astype(np.int64)
    return int(root+6*seq.sum()-bits[parents].sum())

def check():
    counts=dict(histories=0,source_sequences=0,shuffle_sequences=0,matched_strata=0,
                active_endpoints=0,identity_pathwise_equal=0,native_masks_verified=0)
    for path in sorted((HERE/'records').glob('h*.json')):
        record=json.loads(path.read_text());h=record['history']
        assert record['status']=='COMPUTED'
        parents=lineage(h);ages=np.arange(1,COUNT+1)-parents
        u=np.random.default_rng([NS,h,1]).random(COUNT)
        identity={}
        for row in record['rows']:
            source=unpack(row['sequence']);counts['source_sequences']+=1
            r=row['root']; f=row['f']
            if row['kernel']=='identity':
                bits=np.empty(COUNT+1,dtype=np.uint8);bits[0]=r
                for i,p in enumerate(parents,1):bits[i]=bits[p]^int(u[i-1]<f/10000)
                assert np.array_equal(bits[1:],source)
                key=(f,r)
                if key in identity:
                    assert np.array_equal(identity[key],source);counts['identity_pathwise_equal']+=1
                else:identity[key]=source
            assert active_count(source,parents,r)==row['source']['active_D_count']
            counts['active_endpoints']+=1
            for kind,control in row['shuffles'].items():
                shuffled=unpack(control['sequence']);counts['shuffle_sequences']+=1
                assert active_count(shuffled,parents,r)==control['diagnostics']['active_D_count']
                counts['active_endpoints']+=1
                rng=np.random.default_rng([NS,h,4 if kind=='exact' else 5])
                previous=0; strata=[]
                for g in range(3,7):
                    stop=(6**g-1)//5
                    age_bins=np.array([int(a).bit_length()-1 for a in ages[previous:stop]]) if kind=='age' else np.zeros(stop-previous,dtype=int)
                    for k in sorted(set(age_bins)):
                        idx=np.flatnonzero(age_bins==k)+previous
                        assert np.array_equal(shuffled[idx],rng.permutation(source[idx]))
                        assert shuffled[idx].sum()==source[idx].sum()
                        strata.append([g,int(k),len(idx),int(source[idx].sum())])
                    previous=stop
                assert strata==control['strata'];counts['matched_strata']+=len(strata)
            for record2 in [row['source'],*[v['diagnostics'] for v in row['shuffles'].values()]]:
                assert record2['disturbed']['perturbation']['reached']
                for tag in ('base','disturbed'):
                    assert len(record2[tag]['mask_sha256'])==64
                    assert record2[tag]['independent_mask_check']==(h in (1,32))
                    counts['native_masks_verified']+=record2[tag]['independent_mask_check']
        counts['histories']+=1
    assert counts['histories']==32
    print(json.dumps(counts,indent=2))

if __name__=='__main__':check()

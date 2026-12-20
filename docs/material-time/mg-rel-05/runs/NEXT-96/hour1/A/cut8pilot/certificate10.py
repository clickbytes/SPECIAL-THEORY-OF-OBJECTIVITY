"""Exact post hoc g3/g5 separation and complete graph digests for the archival h10 D check."""
from validate_cross import HERE,Draws,Growth,json,np,digest
from deduction.transport.certificate import inertia


def main():
    record=json.loads((HERE/'h10.json').read_text())
    witness=record['selections'][1]['witness']
    rows={(x['g'],x['arm']):x for x in record['rows'] if x['root']==1}
    streams=[np.random.Generator(np.random.PCG64([0x4e394138,10,s])) for s in range(4)]
    draws=Draws(np.array([streams[0].integers(1+5*i) for i in range(9331)]),*(s.random(9331) for s in streams[1:]))
    base=Growth(1)
    base.grow(draws,6)
    out={}
    for arm in ('low','high'):
        net=Growth(1)
        net.grow(draws,3)
        for i,j in witness[arm]['switches']:
            (a,b),(c,d)=net.edges[i],net.edges[j]
            net.edges[i],net.edges[j]=(a,d),(c,b)
        net.reindex(174)
        for g,threshold in ((3,(42,10000)),(5,(41,1000000)),(6,None)):
            net.grow(draws,g,base.births)
            edges=np.asarray(net.edges,dtype='<i4')
            row=rows[g,arm]
            assert digest(edges.tobytes())==row['edges_sha256']
            proof=None
            if threshold:
                proof=inertia(edges,*threshold)
                assert proof['below']==(1 if arm=='low' else 2)
            out[f'g{g}_{arm}']=dict(geometry=row['edges_sha256'],profile=row['profile'],
                  cut=row['cut'],nominal_gap=row['gap'],threshold=threshold,rational_inertia=proof)
    path=HERE/'certificate10.json'
    text=json.dumps(out,indent=2,sort_keys=True)+'\n'
    if path.exists():
        assert path.read_text()==text
    else:
        tmp=path.with_suffix('.tmp')
        tmp.write_text(text)
        tmp.replace(path)


if __name__=='__main__':
    main()

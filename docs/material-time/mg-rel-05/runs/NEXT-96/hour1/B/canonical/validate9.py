"""Independent explicit offset traversal on the same recorded seeds."""
import numpy as np
from genealogy import M,INFERENCE


def explicit(state,h,k,r):
    gen=np.random.default_rng([INFERENCE,h,k,r])
    n=(M-216)//5
    totals=gen.multinomial(n,gen.dirichlet([.2]*216)).tolist()
    assert sum(totals)==n
    table={}
    for i in sorted({i for _,i,_,_ in state[0]}):
        offsets=[]
        stack=[(totals[i],0)]
        while stack:
            size,base=stack.pop()
            if size==0:
                offsets.append(base)
            elif size==1:
                offsets.extend((base,base+10))
            else:
                x,y,z=gen.multinomial(size-1,gen.dirichlet([.2,.2,.8])).tolist()
                assert x+y+z+1==size
                stack.extend([(y,base+10*(x+z+1)),(x,base)])
        assert offsets==sorted(offsets) and offsets[0]==0 and offsets[-1]==totals[i]*10
        table[i]=offsets
    b=s=0
    for sign,slot,u,inside in state[0]:
        base=u+sum(10*totals[j] for j in inside)
        for offset in table[slot]:
            left=base+offset
            assert 0<left<2*M
            b+=sign
            s+=sign*left*(2*M-left)
    return b,s

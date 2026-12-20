"""Exploratory thresholds near full and interior spectral poles after v2 selection."""
import itertools
from collections import Counter
import json
from pathlib import Path
import tempfile
import numpy as np
from small import Q,Reducer,exact,matrices,expand
from guard import GuardedReducer


def main(extra=None):
    report = {}
    with tempfile.TemporaryDirectory() as old,tempfile.TemporaryDirectory() as new:
        solvers = {'v1':Reducer(Q/'elimination.cpp',old),'v2':GuardedReducer(Q/'elimination.cpp',new)}
        if extra:
            solvers.update(extra)
        for label in solvers:
            report[label] = dict(counts=Counter(),first_errors=[])
        # Fresh four-event templates with a mix of first, middle and last selections.
        for bits in itertools.product((0,1),repeat=4):
            for slots in ((0,0,6,12),(0,5,10,15)):
                graphs = expand(slots,bits)
                a,d,ev = matrices(graphs[-1])
                inner = np.linalg.eigvalsh(np.eye(len(d)-2)-a[2:,2:]/np.sqrt(d[2:,None]*d[None,2:]))
                s,b = np.array(slots,np.int32),np.array(bits,np.uint8)
                for pole in np.r_[ev[1],ev[3],inner[0],inner[2],inner[-1]]:
                    for shift in (-1e-8,-1e-10,-1e-12,-1e-14,0,1e-14,1e-12,1e-10,1e-8):
                        t = float(pole+shift)
                        if not 0<t<2:
                            continue
                        value,zero = exact(a,d,t)
                        for label,solver in solvers.items():
                            c,p = solver.count(s,b,0,graphs[0],t)
                            state = 'held' if c is None else 'correct' if c==value else 'wrong'
                            report[label]['counts'][state] += 1
                            if state=='wrong' and len(report[label]['first_errors'])<5:
                                report[label]['first_errors'].append(dict(bits=bits,slots=slots,threshold=t,
                                    expected=value,observed=c,pivot=p,nullity=zero))
    print(json.dumps(report,indent=2))


if __name__=='__main__':
    main()

"""Equivalent nested SLQ with reusable FP64 C recurrence (optional numerical continuation)."""
from bench import Probe,gs,run
import numpy as np
from pathlib import Path
import hashlib
import inspect

def spectrum(L,degree,model,rep,generation,probe_class=Probe):
    n=len(degree)
    if n<=1038:
        return dict(method='exact',**gs.exact_reference(L,n))
    zero=np.sqrt(degree/degree.sum())
    zgen=run.core.rng(model,rep,200+generation)
    probes=[probe_class(L,zero,2*zgen.integers(0,2,size=n,dtype=np.int8).astype(float)-1) for _ in range(32)]
    stages=[]
    for orders in [(256,512),(512,1024)]:
        array=[]
        for probe in probes:
            # Early recurrence breakdown is preserved; no extension is possible.
            if not probe.done or not np.any(np.asarray(probe.beta[:probe.done])<1e-14):
                probe.advance(orders[-1])
            array.append([probe.extract(o) for o in orders])
        array=np.asarray(array)
        low=gs.estimate(array[:,0,0],array[:,0,1])
        high=gs.estimate(array[:,1,0],array[:,1,1])
        first=gs.estimate(array[:16,1,0],array[:16,1,1])
        second=gs.estimate(array[16:,1,0],array[16:,1,1])
        nominal,robust,nested,split=gs.masks(high,n,low,first,second)
        stages.append(dict(orders=orders,lower=low,higher=high,first=first,second=second,
                           nominal=nominal,robust=robust,nested=nested,split=split,
                           plateau=gs.plateau(robust&nested&split,high['ds'])))
        if not np.any(robust & split & ~nested):break
    return dict(method='SLQ',stages=stages,plateau=stages[-1]['plateau'],
                numeric_continuation={"method":probe_class.__module__+" FP64 recurrence, nested prefix reuse",
                    "source_sha256":hashlib.sha256(Path(inspect.getsourcefile(probe_class)).read_bytes()).hexdigest(),
                    "driver_sha256":hashlib.sha256(Path(__file__).read_bytes()).hexdigest()})

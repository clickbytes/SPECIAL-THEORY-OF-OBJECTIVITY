"""Generate observations from exactly shared probability arrays under two libraries."""
from pathlib import Path
import json
import numpy as np

HERE=Path(__file__).resolve().parent
p=json.loads((HERE/'shared-probabilities.json').read_text())
rest=np.asarray(p['rest'])
tail=np.asarray(p['tail'])
rng=np.random.default_rng(30)
raw=rng.bit_generator.random_raw(20).tolist()
rng=np.random.default_rng(30)
counts=rng.binomial(15000,np.clip(rest,0,1))
bins=rng.multinomial(300000,-np.diff(np.r_[1.,tail,0.]))
out={'numpy':np.__version__,'raw':raw,'counts':counts.tolist(),'bins':bins.tolist()}
(HERE/f'rng-{np.__version__}.json').write_text(json.dumps(out,indent=2)+'\n')

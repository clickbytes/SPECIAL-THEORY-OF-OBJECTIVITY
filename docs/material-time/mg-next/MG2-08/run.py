"""Audit the calibration-transfer record without modifying archived data."""
from pathlib import Path
import hashlib
import json
import runpy
import subprocess
import sys
import time

import numpy as np
import scipy

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[4]
TIME = LAB / 'time-matters'
STUDY = TIME / 'directions/d1-duration/calibration-transfer'
sys.path.insert(0, str(TIME / 'src'))


def digest(array):
    return hashlib.sha256(np.asarray(array).tobytes()).hexdigest()


def git(*args):
    return subprocess.check_output(['git', '-C', str(TIME), *args], text=True)


def audit():
    study = runpy.run_path(str(STUDY / 'reproduce.py'))
    prior = study['prior']
    spectrum = prior['star_spectrum'](1024, .12, .014)
    grid = study['InferenceGrid'](spectrum)
    observations = prior['observations'](spectrum, 30)
    fixed, caps, frequencies, tails, er, es = observations
    rest_errors = np.max(abs(grid.rest-frequencies[:, None]), axis=0)
    radial_errors = np.max(abs(grid.radial-tails[:, None]), axis=0)
    candidates = []
    for index, (warp, tilt) in enumerate(grid.params):
        trial = prior['deform'](spectrum, warp, tilt)
        direct_rest = max(abs(trial.rest(prior['times'])-frequencies))
        direct_radial = max(abs(prior['prior']['tails'](trial)-tails))
        row = dict(index=index, warp=float(warp), tilt=float(tilt),
                   rest_error=float(rest_errors[index]), radial_error=float(radial_errors[index]),
                   rest_margin=float(er-rest_errors[index]), radial_margin=float(es-radial_errors[index]),
                   direct_rest_error=float(direct_rest), direct_radial_error=float(direct_radial),
                   included=bool(rest_errors[index]<=er and radial_errors[index]<=es),
                   direct_included=bool(direct_rest<=er and direct_radial<=es))
        candidates.append(row)
    archive = json.loads((STUDY/'results.json').read_text())
    old = {'__file__': str(STUDY/'reproduce.py'), '__name__': 'archive'}
    source = git('show', '4c6e1ff:directions/d1-duration/calibration-transfer/reproduce.py')
    exec(compile(source, old['__file__'], 'exec'), old)
    rows = study['experiment']([20261201, *range(1,101)])
    comparisons = [{'seed': current['seed'], 'archive': saved, 'current': current}
                   for current, saved in zip(rows[1:], archive)
                   if any(abs(float(current[field])-float(saved[field]))>1e-8 for field in saved)]
    return dict(model_id='D1-031 calibration-transfer audit', seeds=[20261201,*range(1,101)],
                environment=dict(python=sys.version,numpy=np.__version__,scipy=scipy.__version__),
                archive_revision='4c6e1ff', current_revision=git('rev-parse','HEAD').strip(),
                protocol_sha256=hashlib.sha256((HERE/'PROTOCOL.md').read_bytes()).hexdigest(),
                code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
                input_samples={name:dict(values=np.asarray(a).tolist(),sha256=digest(a))
                               for name,a in zip(['fixed','caps','frequencies','tails'],observations[:4])},
                er=float(er), es=float(es), candidates=candidates,
                archived_source_current_environment=old['experiment']([30])[0],
                archive_seed30=archive[29], current_seed30=rows[30],
                all_rows=rows, differences=comparisons, summary=study['summary'](rows[1:]),
                archival_input_availability='Only aggregate records archived; original samples and candidate identities unavailable in tracked results.',
                commands=['OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=src python -m pytest -q tests/test_calibration_transfer.py',
                          'OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 python run.py'])


if __name__ == '__main__':
    start = time.monotonic()
    result = audit()
    result['runtime_seconds'] = time.monotonic()-start
    (HERE/'results.json').write_text(json.dumps(result, indent=2)+'\n')

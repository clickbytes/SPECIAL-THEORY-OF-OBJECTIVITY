"""Versioned R4 fast-first numerical full-probe executor using frozen R3 logic."""
from contextlib import contextmanager
from copy import deepcopy
import json
import math
from pathlib import Path
import time
from unittest.mock import patch

import executor as engine
from gap_bench import fast_candidate
from gap_index import ORDERINGS,WIDTHS
from native import canonical,digest,sha

SCHEMA='mgrel05.full-probe.R4-fast-first-v1'
PREFIX='MG5-PROBE-R4-'
IDENTITY_SCHEMA='MG5-D01-R4-FULL-PROBE-V1'
ROUTE='UNOPENED_FULL_FAST_FIRST'
R3_SCHEMA=engine.SCHEMA
R3_PREFIX=engine.PREFIX
SMALL_DENSE_LIMIT=256
ORIGINAL_MANIFEST=engine.code_manifest
ORIGINAL_IDENTITY=engine.final_identity
ORIGINAL_VALIDATE=engine.validate_result
N02=engine.verified_gap
HERE=Path(__file__).resolve().parent


def finite_number(value):
    return isinstance(value,(int,float)) and not isinstance(value,bool) and math.isfinite(value)


def clean(value):
    if isinstance(value,float) and not math.isfinite(value):
        return {'nonfinite':repr(value)}
    if isinstance(value,dict):return {key:clean(item) for key,item in value.items()}
    if isinstance(value,(list,tuple)):return [clean(item) for item in value]
    return value


def bracket_gate(result):
    try:
        gap=result['gap']; b=result['brackets'][-1]; width=b['relative_halfwidth']
        if (result['status']!='NUMERIC_INDEX_BRACKET' or not finite_number(gap) or gap<=1e-12
                or width not in WIDTHS or b['success'] is not True
                or b['lower']!=gap*(1-width) or b['upper']!=gap*(1+width)
                or not 0<b['lower']<gap<b['upper']):return False
        for key in ('lower_counts','upper_counts'):
            counts=b[key]
            if [x['ordering'] for x in counts]!=list(ORDERINGS):return False
            for row in counts:
                if (row['status']!='RESOLVED' or row['congruent'] is not True
                        or not all(finite_number(row[k]) for k in ('min_scaled_pivot','max_scaled_pivot','relative_symmetry_error','max_relative_action_error'))
                        or not 1e-10<=row['min_scaled_pivot']<=row['max_scaled_pivot']<=1e8
                        or not 0<=row['relative_symmetry_error']<=1e-10 or not 0<=row['max_relative_action_error']<=1e-10
                        or not isinstance(row['count'],int) or isinstance(row['count'],bool)):return False
        left=[r['count'] for r in b['lower_counts']];right=[r['count'] for r in b['upper_counts']]
        return left==[1,1] and right[0]==right[1] and right[0]>=2
    except (KeyError,TypeError,IndexError,ValueError,ArithmeticError):return False


def fast_gate(candidate):
    if not bracket_gate(candidate):return False
    try:
        runs=candidate['runs'];gap=candidate['gap']
        if [(r['shift'],r['seed']) for r in runs]!=[(-1e-9,0x4e3301),(-1e-7,0x4e3302)]:return False
        for row in runs:
            a,b=row['values'];r0,r1=row['residuals']
            numbers=(a,b,r0,r1,row['null_alignment_error'],row['positive_null_overlap'])
            if (not all(finite_number(x) for x in numbers) or row['valid'] is not True or b<=1e-12
                    or abs(a)>=min(1e-12,1e-4*b) or min(r0,r1)<0 or max(r0,r1)>=min(1e-10,1e-4*b)
                    or r0>min(1e-12,1e-4*b)
                    or not 0<=row['null_alignment_error']<=1e-10 or not 0<=row['positive_null_overlap']<=1e-10):return False
        agreement=abs(runs[1]['values'][1]/gap-1)
        reported=candidate['relative_agreement']
        return (gap==runs[0]['values'][1] and finite_number(reported) and reported==agreement and agreement<=1e-7)
    except (KeyError,TypeError,IndexError,ValueError,ArithmeticError):return False


def n02_gate(result):
    if not bracket_gate(result):return False
    try:
        e=result['estimate'];g=result['gap']
        keys=('max_gap_rel_error','max_residual','null_value_error','null_residual','null_overlap_error','positive_null_overlap')
        return (e['status']=='NUMERICALLY_RESOLVED' and e['gap']==g and all(finite_number(e[k]) and e[k]>=0 for k in keys)
                and e['max_gap_rel_error']<=1e-7 and e['max_residual']<=min(1e-10,1e-4*g)
                and max(e['null_value_error'],e['null_residual'])<=min(1e-12,1e-4*g)
                and max(e['null_overlap_error'],e['positive_null_overlap'])<=1e-10
                and (e['projector_min_singular'] is None or finite_number(e['projector_min_singular']) and e['projector_min_singular']>=1-1e-7))
    except (KeyError,TypeError,ValueError,ArithmeticError):return False


def call_candidate(function,n,edges):
    try:return function(n,edges)
    except Exception as error:return dict(status='FAILED',reason=repr(error))


def fast_result(candidate):
    runs=candidate['runs'];gap=candidate['gap']
    estimate=dict(status='NUMERICALLY_RESOLVED',gap=gap,max_gap_rel_error=candidate['relative_agreement'],
        max_residual=max(max(r['residuals']) for r in runs),null_value_error=max(abs(r['values'][0]) for r in runs),
        null_residual=max(r['residuals'][0] for r in runs),null_overlap_error=max(r['null_alignment_error'] for r in runs),
        positive_null_overlap=max(r['positive_null_overlap'] for r in runs),dense_gap=None,gap_multiplicity=None,
        projector_min_singular=None,projector_status='NOT_DENSE_CHECKED_FAST',exact_lower=None,exact_upper=None)
    return dict(status='NUMERIC_INDEX_BRACKET',gap=gap,relaxation_time=1/gap,estimate=estimate,brackets=candidate['brackets'])


def fast_first(n,edges,*,candidate_solver=fast_candidate,fallback_solver=N02,force_candidate=False):
    start=time.perf_counter()
    small=n<=SMALL_DENSE_LIMIT and not force_candidate
    candidate=dict(status='NOT_RUN_DENSE_CONTROL') if small else call_candidate(candidate_solver,n,edges)
    if not small and fast_gate(candidate):
        result=fast_result(candidate)
        policy=dict(selected='fast',candidate=clean(candidate),fallback=None)
    else:
        fallback=call_candidate(fallback_solver,n,edges)
        policy=dict(selected='N02_small' if small else 'N02_fallback',candidate=clean(candidate),fallback=clean(fallback))
        if n02_gate(fallback):result=clean(fallback)
        else:
            result=dict(status='WITHHELD_INDEX',gap=None,reason='independent numerical gate unresolved')
            policy['selected']='held_small' if small else 'held_fallback'
    result=dict(result,fast_first=policy,seconds=time.perf_counter()-start)
    return result


def selected_gate(result,n):
    try:
        policy=result['fast_first'];selected=policy['selected'];candidate=policy['candidate'];fallback=policy['fallback']
        small=n<=SMALL_DENSE_LIMIT
        if selected=='fast':
            return not small and fallback is None and fast_gate(candidate) and all(result[k]==v for k,v in fast_result(candidate).items())
        if selected in ('N02_small','N02_fallback'):
            return ((small and selected=='N02_small' and candidate['status']=='NOT_RUN_DENSE_CONTROL') or
                    (not small and selected=='N02_fallback' and not fast_gate(candidate))) and n02_gate(fallback) and all(result.get(k)==v for k,v in fallback.items() if k!='seconds')
        if selected in ('held_small','held_fallback'):
            return ((small and selected=='held_small' and candidate['status']=='NOT_RUN_DENSE_CONTROL') or
                    (not small and selected=='held_fallback' and not fast_gate(candidate))) and not n02_gate(fallback) and result['status']=='WITHHELD_INDEX' and result['gap'] is None
    except (KeyError,TypeError,ValueError,ArithmeticError):pass
    return False


def code_manifest():
    result=ORIGINAL_MANIFEST();result['schema']=SCHEMA
    paths=(Path(__file__).resolve(),HERE/'FAST-EXECUTOR-PROTOCOL.md',HERE/'FAST-EXECUTOR-GATE-REVISION.md',HERE/'gap_bench.py',
           HERE.parent/'next-decision-N-supplement/bigbench.py',HERE.parent/'next-decision-N-supplement/certificate.py',
           HERE.parent/'next-decision-N-supplement/certificate_extension.py')
    result['files'].update({str(path.relative_to(engine.LAB)):sha(path) for path in paths})
    result['config']['gap']='R4 fast numerical two negative shifts, independent numeric inertia; full N02 fallback/small dense controls'
    result['config']['small_dense_limit']=SMALL_DENSE_LIMIT
    return result


def final_identity(proposal,refs,policy,revision):
    task=ORIGINAL_IDENTITY(proposal,refs,policy,revision)
    identity=dict(task['identity'],schema=IDENTITY_SCHEMA,route=ROUTE,gap_policy='R4-fast-first-small-N02')
    return dict(id=PREFIX+digest(identity),identity=identity)


def prior_ids(paths):
    result=set()
    for value in paths:
        root=Path(value).resolve();header=json.loads((root/'manifest.json').read_bytes())
        prefix={R3_SCHEMA:R3_PREFIX,SCHEMA:PREFIX}.get(header.get('schema'))
        if (prefix is None or (root/'manifest.sha256').read_text().strip()!=sha(root/'manifest.json')
                or header['tasks_sha256']!=sha(root/'tasks.jsonl') or header['coverage_sha256']!=sha(root/'coverage.jsonl')
                or header['code_sha256']!=digest(header['code'])):raise ValueError('prior R3/R4 manifest integrity mismatch')
        tasks=[json.loads(line) for line in (root/'tasks.jsonl').read_text().splitlines()]
        if len(tasks)!=header['ready']:raise ValueError('prior manifest denominator mismatch')
        for task in tasks:
            identity=task['identity'];probe=identity['native_probe_id']
            if (task['id']!=prefix+digest(identity) or identity['release_code_sha256']!=header['code_sha256'] or probe in result):
                raise ValueError('prior route identity/collision mismatch')
            result.add(probe)
    return result


def validate_result(root,task,manifest_sha):
    value=ORIGINAL_VALIDATE(root,task,manifest_sha)
    if value is not None:
        record=value['native_compatibility_view'];gap=record['E6']['relaxation']
        if not selected_gate(gap,record['n']):raise ValueError('invalid R4 solver-policy result')
    return value


@contextmanager
def configured():
    # Only the independent R4 entrypoint process uses these bindings. Frozen R3
    # source files and its normal entrypoint never change.
    with patch.multiple(engine,SCHEMA=SCHEMA,PREFIX=PREFIX,__file__=str(Path(__file__).resolve()),
        code_manifest=code_manifest,final_identity=final_identity,prior_ids=prior_ids,
        verified_gap=fast_first,validate_result=validate_result):
        yield


if __name__=='__main__':
    with configured():engine.main()

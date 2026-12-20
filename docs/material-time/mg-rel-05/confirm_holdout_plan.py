"""Result-blind proposal generator for future independent MG5 families.

This module accepts a frozen sample-size decision and frozen E4 densification
points. It only returns in-memory proposal objects. It never writes ledgers,
release manifests, task outputs, or scheduler state. A later sealed release
implementation must validate and materialize an approved proposal separately.
"""
from __future__ import annotations

from pathlib import Path
import hashlib
import json
import re

import mechanisms as m


HERE=Path(__file__).resolve().parent
PROTOCOL_SHA256=hashlib.sha256((HERE/'PROTOCOL.md').read_bytes()).hexdigest()
E4_FIXED_POINTS_BP=((2000,2000),(5000,5000),(8000,8000),
                   (0,5000),(10000,5000),(5000,0),(5000,10000))
MAX_RESERVED_FAMILY_N=99
CONFIRM_SCOPES=(
    'E1: TD candidate/balanced/identity/matched shuffle in both roots, pure T/D references, fixed g6/g7 depth cells',
    'E2: every fixed asymmetric gate pair in both roots, all fixed controls and matched shuffle',
    'E3: plus/minus/zero and chronological/age-stratified matched controls in both roots',
    'E4: frozen densified points and fixed controls in both roots, all four fixed branches',
    'E5: training grammars A/B across all fixed schedules, initial graphs, roots and branches; E5/E6/E7 probes',
)
HOLDOUT_SCOPES=(
    'U1/E1 holdout: independent TD candidate/balanced/identity/matched shuffle in both roots, pure T/D references, g6/g7 depth cells',
    'E2 holdout: every fixed asymmetric gate pair in both roots, all fixed controls and matched shuffle',
    'E3 holdout: plus/minus/zero and chronological/age-stratified matched controls in both roots',
    'E4 holdout: frozen densified points and fixed controls in both roots, g6/g7 plus explicit growth-only g8/g9',
    'E5 blind transfer: grammar C only across all fixed schedules, initial graphs, roots and branches; E5/E6/E7 probes',
    'E1-E5 size extensions: g8/g9 growth-only rows; no cheap-field, depth or probe-field dependency is assumed',
)


class FamilyRangeBlocked(ValueError):
    """The approved n does not fit the currently reserved family history IDs."""


def _sha(value,name):
    if not isinstance(value,str) or re.fullmatch(r'[0-9a-f]{64}',value) is None:
        raise ValueError(f'{name} must be a lowercase SHA-256 hex string')
    return value


def _e4_points(points):
    result=[]
    for pair in points:
        if (not isinstance(pair,(tuple,list)) or len(pair)!=2
                or any(isinstance(x,bool) or not isinstance(x,int) for x in pair)):
            raise ValueError('E4 points must be integer basis-point pairs (q_bp, epsilon_bp)')
        q,e=pair
        if not (0<=q<=10000 and 0<=e<=10000):raise ValueError('E4 basis points must lie in [0,10000]')
        result.append((q,e))
    if len(result)!=len(set(result)):raise ValueError('duplicate densified E4 point')
    return tuple(sorted(set(result)|set(E4_FIXED_POINTS_BP)))


def _namespace_addendum(inputs,confirm_n,blind_n):
    exceeds=confirm_n>MAX_RESERVED_FAMILY_N or blind_n>MAX_RESERVED_FAMILY_N
    if not exceeds:return None
    addon=inputs.get('namespace_addendum')
    if not isinstance(addon,dict) or addon.get('status')!='APPROVED':
        raise FamilyRangeBlocked('n>99 requires an explicit approved new namespace addendum')
    digest=_sha(addon.get('sha256'),'namespace_addendum.sha256')
    counts=(max(0,confirm_n-MAX_RESERVED_FAMILY_N),max(0,blind_n-MAX_RESERVED_FAMILY_N))
    if any(count>MAX_RESERVED_FAMILY_N for count in counts):
        raise FamilyRangeBlocked('one namespace addendum family cannot hold more than 99 extension histories')
    families=[];firsts=[]
    for role,count in zip(('confirm','blind'),counts):
        family=addon.get(f'{role}_family') if count else None
        first=addon.get(f'{role}_first_history') if count else None
        if count and (isinstance(family,bool) or not isinstance(family,int) or family in (50,51,52)):
            raise FamilyRangeBlocked(f'namespace addendum must allocate a new {role} family ID')
        if count and (isinstance(first,bool) or not isinstance(first,int) or first<500):
            raise FamilyRangeBlocked('new namespace history ranges must start at 500 or later')
        families.append(family);firsts.append(first)
    allocated=[family for family in families if family is not None]
    if len(allocated)!=len(set(allocated)):
        raise FamilyRangeBlocked('namespace addendum must allocate distinct new family IDs')
    if any(count and first+count-1>first+MAX_RESERVED_FAMILY_N-1 for first,count in zip(firsts,counts)):
        raise FamilyRangeBlocked('namespace extension range exceeds its 99-history allocation')
    if addon.get('entropy')!=20261222:
        raise FamilyRangeBlocked('namespace addendum must pin the current fresh-family entropy or provide a separately versioned seed implementation')
    return dict(status='APPROVED_BUT_SCHEMA_BLOCKED',sha256=digest,entropy=addon['entropy'],
        confirm_extension=dict(family=families[0],first_history=firsts[0],count=counts[0]),
        blind_extension=dict(family=families[1],first_history=firsts[1],count=counts[1]),
        reason='current frozen Task schema admits only families 50/51/52; a separate versioned schema/release implementation is required before task IDs can be emitted')


def _validate_frozen_inputs(inputs):
    if not isinstance(inputs,dict):raise ValueError('frozen planning inputs must be an object')
    confirm_n=inputs.get('confirm_n');blind_n=inputs.get('blind_n')
    for name,value in (('confirm_n',confirm_n),('blind_n',blind_n)):
        if isinstance(value,bool) or not isinstance(value,int) or value<32:
            raise ValueError(f'{name} must be a frozen integer n >= 32')
    namespace=_namespace_addendum(inputs,confirm_n,blind_n)
    if inputs.get('power_status')!='FROZEN' or inputs.get('densification_status')!='FROZEN':
        raise ValueError('power and E4 densification decisions must be frozen before proposal generation')
    if inputs.get('protocol_sha256')!=PROTOCOL_SHA256:
        raise ValueError('protocol SHA-256 mismatch; prepare a new versioned planner for an amended protocol')
    power_sha=_sha(inputs.get('power_plan_sha256'),'power_plan_sha256')
    dense_sha=_sha(inputs.get('e4_densification_sha256'),'e4_densification_sha256')
    points=_e4_points(inputs.get('e4_densified_points_bp',()))
    test_only=inputs.get('synthetic_test_only',False)
    if not isinstance(test_only,bool):raise ValueError('synthetic_test_only must be boolean')
    return dict(confirm_n=confirm_n,blind_n=blind_n,power_plan_sha256=power_sha,
                e4_densification_sha256=dense_sha,e4_points_bp=points,
                protocol_sha256=PROTOCOL_SHA256,synthetic_test_only=test_only,
                namespace_extension=namespace)


class _Builder:
    def __init__(self,family,history):self.family=family;self.history=history;self.rows={}

    def growth(self,experiment,task,gmax):
        if task.family!=self.family or task.history!=self.history:
            raise ValueError('task family/history escaped its independent block')
        ident='grow:'+task.key
        deps=['grow:'+task.source.key] if task.kernel in m.MATCHES else []
        if ident in self.rows:
            row=self.rows[ident]
            if row['task']!=task.as_dict():raise ValueError(f'canonical task ID collision: {ident}')
            row['gmax']=max(row['gmax'],gmax)
            if experiment not in row['experiments']:row['experiments'].append(experiment)
        else:
            self.rows[ident]=dict(id=ident,kind='growth',experiments=[experiment],task=task.as_dict(),
                gmax=gmax,metrics='cheap',dependencies=deps)

    def depth(self,experiment,task,generation,tag,diagnostic,growth_id):
        ident=f'depth:{task.key}:g{generation}:{tag}:{diagnostic}'
        self.rows[ident]=dict(id=ident,kind='depth',experiments=[experiment],task=task.as_dict(),
            generation=generation,tag=tag,diagnostic=diagnostic,dependencies=[growth_id])

    def probe(self,experiment,task,generation,tag,growth_id):
        ident=f'probe:{task.key}:g{generation}:{tag}'
        experiments=['E5','E6','E7'] if experiment=='E5' else [experiment]
        self.rows[ident]=dict(id=ident,kind='probe',experiments=experiments,task=task.as_dict(),
            generation=generation,tag=tag,dependencies=[growth_id])

    def growth_extension(self,experiment,task,growth_id):
        ident=f'grow-ext:{task.key}:g8-g9'
        self.rows[ident]=dict(id=ident,kind='growth_extension',experiments=[experiment],task=task.as_dict(),
            start_generation=8,end_generation=9,metrics='growth',include_cheap=False,
            dependencies=[growth_id],execution_schema='sealed-growth-extension-v1')

    def e1_growth(self,task,*,include_extension=False):
        growth_id='grow:'+task.key
        self.growth('E1',task,7)
        for generation in (6,7):
            tags=('base',) if task.kernel=='pure_t' else ('base','10','random')
            for tag in tags:self.depth('E1',task,generation,tag,'spectrum',growth_id)
            mode_tags=('base',) if task.kernel=='pure_t' else ('base','10')
            for tag in mode_tags:self.depth('E1',task,generation,tag,'modes',growth_id)
        if include_extension:self.growth_extension('E1',task,growth_id)

    def e5_growth(self,task,*,include_extension=False):
        growth_id='grow:'+task.key
        self.growth('E5',task,7)
        for generation in range(3,8):
            for tag in ('base','10'):self.probe('E5',task,generation,tag,growth_id)
        if include_extension:self.growth_extension('E5',task,growth_id)

    def finish(self):return [self.rows[key] for key in sorted(self.rows)]


def _task(family,history,root,*,q=50,a=25,b=25,kernel='candidate',match=None,
          grammar='TD',schedule='uniform_edge',initial='single_edge'):
    return m.Task(family=family,history=history,root=root,q=q,a=a,b=b,kernel=kernel,
                  match_kernel=match,grammar=grammar,schedule=schedule,initial_graph=initial)


def _add_e1(b,family,history,*,include_extension=False):
    for root,kernel,match in ((0,'pure_t',None),(1,'pure_d',None)):
        b.e1_growth(_task(family,history,root,kernel=kernel),include_extension=include_extension)
    for root in (0,1):
        for kernel,match in (('candidate',None),('balanced',None),('identity',None),('shuffle','candidate')):
            b.e1_growth(_task(family,history,root,kernel=kernel,match=match),include_extension=include_extension)


def _add_e2(b,family,history,*,include_extension=False):
    e2=((5,45),(12.5,37.5),(25,25),(37.5,12.5),(45,5),(0,0),(0,50),(50,0))
    for root in (0,1):
        for a,beta in e2:
            for kernel,match in (('candidate',None),('balanced',None),('identity',None),('shuffle','candidate')):
                task=_task(family,history,root,a=a,b=beta,kernel=kernel,match=match)
                growth_id='grow:'+task.key;b.growth('E2',task,6)
                if include_extension:b.growth_extension('E2',task,growth_id)


def _add_e3(b,family,history,*,include_extension=False):
    for root in (0,1):
        for source in ('plus','minus','zero'):
            task=_task(family,history,root,kernel=source)
            growth_id='grow:'+task.key;b.growth('E3',task,7)
            if include_extension:b.growth_extension('E3',task,growth_id)
            for control in ('shuffle','age_shuffle'):
                task=_task(family,history,root,kernel=control,match=source)
                growth_id='grow:'+task.key;b.growth('E3',task,7)
                if include_extension:b.growth_extension('E3',task,growth_id)


def _add_e4(b,family,history,e4_points,*,gmax,include_extension=False):
    for q_bp,e_bp in e4_points:
        q,e=q_bp/100,e_bp/100
        for root in (0,1):
            for kernel,match in (('candidate',None),('balanced',None),('identity',None),('shuffle','candidate')):
                task=_task(family,history,root,q=q,a=e,b=e,kernel=kernel,match=match)
                growth_id='grow:'+task.key
                b.growth('E4',task,gmax)
                if include_extension:b.growth_extension('E4',task,growth_id)


def _confirm_rows(family,history,e4_points):
    b=_Builder(family,history)
    # E1 H1/H2 and full G1 contrasts, including pure references.
    _add_e1(b,family,history)
    # The complete fixed E2/E3 families and selected E4 point contrasts.
    _add_e2(b,family,history);_add_e3(b,family,history)
    _add_e4(b,family,history,e4_points,gmax=6)

    # E5 training transfer: A/B only, all stated schedules, initial graphs and branches.
    for grammar in ('A','B'):
        for schedule in ('uniform_edge','synchronous_generation'):
            for initial in ('single_edge','path_2','triangle'):
                for root in (0,1):
                    for kernel,match in (('candidate',None),('balanced',None),('identity',None),('shuffle','candidate')):
                        b.e5_growth(_task(family,history,root,kernel=kernel,match=match,
                        grammar=grammar,schedule=schedule,initial=initial),include_extension=True)
    return b.finish()


def _holdout_rows(family,history,e4_points):
    b=_Builder(family,history)
    # Fresh independent TD baselines replicate E1-E3 in family 52.
    _add_e1(b,family,history,include_extension=True)
    _add_e2(b,family,history,include_extension=True);_add_e3(b,family,history,include_extension=True)
    # Held-out E4 points include g6/g7 checked growth and explicit g8/g9
    # growth-only extensions, with no cheap-field promise for g8/g9.
    _add_e4(b,family,history,e4_points,gmax=7,include_extension=True)
    # Grammar C is only the E5 blind transfer arm, plus E6/E7 probe labels.
    for schedule in ('uniform_edge','synchronous_generation'):
        for initial in ('single_edge','path_2','triangle'):
            for root in (0,1):
                for kernel,match in (('candidate',None),('balanced',None),('identity',None),('shuffle','candidate')):
                    b.e5_growth(_task(family,history,root,kernel=kernel,match=match,
                        grammar='C',schedule=schedule,initial=initial),include_extension=True)
    return b.finish()


def _family_proposal(family,first,n,generated_n,rows,*,role,grammar_rule,scopes):
    expected=range(first,first+generated_n)
    histories={r['task']['history'] for r in rows}
    if histories!=set(expected):raise AssertionError('history allocation does not match frozen n')
    ids=[r['id'] for r in rows]
    if len(ids)!=len(set(ids)):raise AssertionError('duplicate canonical task IDs')
    for row in rows:
        task=m.Task(**row['task'])
        if task.family!=family or task.history not in expected:raise AssertionError('family/history leak')
        if family==52 and task.grammar in ('A','B'):
            raise AssertionError('family 52 may use TD baseline or grammar C, never training grammars A/B')
        if family==52 and task.grammar=='C' and 'E5' not in row['experiments']:
            raise AssertionError('family 52 grammar C is reserved for E5 blind transfer')
        if family==51 and task.grammar=='C':raise AssertionError('confirm family may not contain blind grammar C')
        if row['kind']=='growth':canonical='grow:'+task.key
        elif row['kind']=='depth':canonical=f'depth:{task.key}:g{row["generation"]}:{row["tag"]}:{row["diagnostic"]}'
        elif row['kind']=='probe':canonical=f'probe:{task.key}:g{row["generation"]}:{row["tag"]}'
        elif row['kind']=='growth_extension':
            canonical=f'grow-ext:{task.key}:g8-g9'
            if (row.get('metrics')!='growth' or row.get('include_cheap') is not False
                    or (row.get('start_generation'),row.get('end_generation'))!=(8,9)):
                raise AssertionError('g8/g9 extensions must be explicitly growth-only')
        else:raise AssertionError('unknown proposal task kind')
        if row['id']!=canonical:raise AssertionError('noncanonical task ID')
        if not set(row['dependencies'])<=set(ids):
            # Dependencies may be satisfied by an earlier-stage source task;
            # require a source row in this same family proposal.
            raise AssertionError(f'proposal dependency absent: {row["id"]}')
    canonical=json.dumps(rows,sort_keys=True,separators=(',',':'),allow_nan=False).encode()
    content_sha=hashlib.sha256(canonical).hexdigest()
    return dict(schema='mgrel05.future-family-proposal',schema_version=1,
        role=role,family=family,n=n,generated_history_count=generated_n,grammar_rule=grammar_rule,
        scopes=list(scopes),materialized=False,
        release_status='NOT_CREATED',task_count=len(rows),task_ids=ids,tasks=rows,
        manifest_proposal=dict(schema='mgrel05.future-family-manifest-proposal',version=1,
            family=family,role=role,history_first=first,history_last=first+generated_n-1,
            planned_n=n,generated_history_count=generated_n,
            task_count=len(rows),task_rows_sha256=content_sha,ledger_path=None,
            release_manifest_path=None,status='NOT_MATERIALIZED'))


def build_proposal(frozen_inputs):
    """Build non-materialized family 51/52 task proposals from frozen inputs.

    `frozen_inputs` requires confirm_n, blind_n, precomputed E4 densification
    points in integer basis points, protocol/power/densification hashes, and
    both decision statuses equal to FROZEN. The function has no file-writing
    path and does not read pilot outcomes or the existing task ledgers.
    """
    cfg=_validate_frozen_inputs(frozen_inputs)
    if cfg['namespace_extension'] is not None:
        return dict(schema='mgrel05.confirm-holdout-proposal',schema_version=1,
            status='BLOCKED_NAMESPACE_SCHEMA_EXTENSION',materialized=False,release_status='NOT_CREATED',
            power_target=dict(target_familywise_power=.90,alpha_family=.05,n_min=32,
                confirm_n=cfg['confirm_n'],blind_n=cfg['blind_n']),
            input_hashes={k:cfg[k] for k in ('protocol_sha256','power_plan_sha256','e4_densification_sha256')},
            namespace_addendum=cfg['namespace_extension'],confirm=None,holdout=None,
            execution_notice='The explicit addendum is recorded, but no family 53+ task IDs are emitted until a separately versioned Task schema and sealed release implementation exists.')
    confirm=[];holdout=[]
    generated_confirm_n=1 if cfg['synthetic_test_only'] else cfg['confirm_n']
    generated_blind_n=1 if cfg['synthetic_test_only'] else cfg['blind_n']
    for offset in range(generated_confirm_n):
        confirm.extend(_confirm_rows(51,301+offset,cfg['e4_points_bp']))
    for offset in range(generated_blind_n):
        holdout.extend(_holdout_rows(52,401+offset,cfg['e4_points_bp']))
    confirm_plan=_family_proposal(51,301,cfg['confirm_n'],generated_confirm_n,confirm,role='confirmatory',
                                  grammar_rule='TD for E1-E4; A/B only for E5',scopes=CONFIRM_SCOPES)
    holdout_plan=_family_proposal(52,401,cfg['blind_n'],generated_blind_n,holdout,role='blind-holdout',
                                  grammar_rule='TD for independent E1-E4; C only for E5 blind transfer',scopes=HOLDOUT_SCOPES)
    return dict(schema='mgrel05.confirm-holdout-proposal',schema_version=1,
        status='SYNTHETIC_TEST_ONLY' if cfg['synthetic_test_only'] else 'PROPOSAL_ONLY',
        synthetic_test_only=cfg['synthetic_test_only'],materialized=False,release_status='NOT_CREATED',
        power_target=dict(target_familywise_power=.90,alpha_family=.05,n_min=32,
                          confirm_n=cfg['confirm_n'],blind_n=cfg['blind_n']),
        e4=dict(points_bp=[list(p) for p in cfg['e4_points_bp']],fixed_controls_bp=[list(p) for p in E4_FIXED_POINTS_BP]),
        input_hashes={k:cfg[k] for k in ('protocol_sha256','power_plan_sha256','e4_densification_sha256')},
        confirm=confirm_plan,holdout=holdout_plan,
        execution_notice='A separate sealed release implementation and independent review are required before any ledger, manifest, task output, or run is created.')


def synthetic_inputs(*,confirm_n=32,blind_n=32,e4_points_bp=((2500,7500),(7500,2500))):
    """Deterministic toy inputs for tests; never write a production plan."""
    return dict(confirm_n=confirm_n,blind_n=blind_n,power_status='FROZEN',
        densification_status='FROZEN',protocol_sha256=PROTOCOL_SHA256,
        power_plan_sha256='1'*64,e4_densification_sha256='2'*64,
        e4_densified_points_bp=list(e4_points_bp),synthetic_test_only=True)

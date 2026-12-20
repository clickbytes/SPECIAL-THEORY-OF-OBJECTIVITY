"""Render agent handoffs and check dispatch readiness. Never executes research jobs."""
from graphlib import TopologicalSorter
from pathlib import Path
import argparse
import json
import re

HERE = Path(__file__).resolve().parent
HEADINGS = {
    'A': ('Why does a long link sometimes slow relaxation?',
          'Start with the [exact reversals](../deduction/transport/RESULTS.md), [slot design](../recovery05/PROTOCOL.md) and [raw paired rows](../deduction/transport/rec05-contrasts.csv). Preserve the distinction between root 0 (T) and root 1 (D).'),
    'B': ('How long does a change to the original graph matter?',
          'Start with the [proofs](../deduction/transport/PROOFS.md), [forecast table](../deduction/transport/laws.json) and [composition bounds](../deduction/composition/README.md). Check the long-minus-short sign convention.'),
    'C': ('Can one time factor predict more than one process?',
          'Start with [E7 controls](../E7-SYNTHETIC-PROPAGATION-INDEPENDENT-REVIEW.md), [the isolated runner](../engine09/README.md) and [the resource envelope](../E4-E7-RESOURCE-ENVELOPE.md). Reuse frozen production workers only through the coordinator.'),
    'Q': ('What is ready to run and what must wait?',
          'Read [the operating rules](README.md), [registry](../../../../FINDINGS.md), [release](../PILOT-RELEASE.json) and [supervisor instructions](../WINDOWS-839.md). Q alone owns releases, common files and integration.'),
}
def read():
    return json.loads((HERE/'plan.json').read_text())


def validate(plan):
    tasks = {r['id']:r for r in plan['nodes']}
    expected = {o+str(n) for o in 'QABC' for n in range(0 if o=='Q' else 1,9)}
    assert len(tasks)==len(plan['nodes']) and set(tasks)==expected
    assert len({n['artifact'] for n in tasks.values()})==len(tasks)
    for k,node in tasks.items():
        assert k[0]==node['owner'] and node['artifact'].startswith(k[0]+'/'+k+'/')
        assert re.fullmatch(r'[A-CQ]/[A-CQ][0-8]/[a-z0-9.-]+',node['artifact'])
        assert all(node[f] for f in ('action','title','if_blocked'))
        parents=node['requires']
        assert len(set(parents))==len(parents) and set(parents)<=tasks.keys()
    order=list(TopologicalSorter({k:n['requires'] for k,n in tasks.items()}).static_order())
    ancestors={}
    for k in order:
        ancestors[k]=set(tasks[k]['requires'])
        for p in tasks[k]['requires']:
            ancestors[k].update(ancestors[p])
    required={'Q1':{'A3','B2','C2'},'Q2':{'B2','C2'},'Q3':{'C3'},'Q4':{'A4','B4'},
              'Q5':{'B3','B5'},'Q6':{'B6'},'Q7':{'B7'},'Q8':{'B8'}}
    assert all(set(tasks[k]['requires'])==v for k,v in required.items())
    assert order[0]=='Q0' and set(ancestors['Q8'])==expected-{'Q8'}
    assert ready(tasks,{'Q0':'ACCEPTED'})==['A1','B1','C1']
    for gate,after in {'Q1':['A4'],'Q2':['B3'],'Q3':['C4'],'Q4':['A5','C5'],
                       'Q5':['A6','B6','C6'],'Q6':['A7','B7','C7'],'Q7':['A8','B8','C8']}.items():
        assert all(gate in ancestors[k] for k in after)
    assert 'Q1' not in ancestors['B3']|ancestors['C4']
    assert 'Q2' not in ancestors['A4']|ancestors['C4']
    assert 'Q3' not in ancestors['B3']|ancestors['A5']
    return tasks


def ready(tasks,state):
    if not isinstance(state,dict) or not set(state)<=tasks.keys():
        raise ValueError('Unknown task or invalid status map')
    for k,v in state.items():
        if v not in ('ACCEPTED','RUNNING','BLOCKED','HELD','REJECTED'):
            raise ValueError('Unknown task status')
        if v in ('ACCEPTED','RUNNING') and not all(state.get(p)=='ACCEPTED' for p in tasks[k]['requires']):
            raise ValueError('Unmet dependency at '+k)
    return sorted(k for k,node in tasks.items() if k not in state and
                  all(state.get(p)=='ACCEPTED' for p in node['requires']))


def consumers(tasks,k):
    return sorted(s for s,n in tasks.items() if k in n['requires'])


def snapshot(plan):
    def load(key):
        return json.loads((HERE.parent/'window-evidence'/plan[key]).read_text())
    h,p=load('history'),load('pilot')
    audit=p['summaries']['campaign-audit.json']
    status=p['summaries']['campaign-status.json']
    assert not audit['errors'] and audit['checked']==6138
    assert status['blind']==status['confirm']=='NOT_RELEASED'
    assert h['pending']==453 and p['pending']==11542
    assert status['by_experiment']['E1']['PENDING']==201
    assert status['by_experiment']['E4']['PENDING']==2957
    assert p['counts']==dict(growth=704,mixed=3158,probe=7680)
    assert p['pending']==sum(p['counts'].values())
    return dict(mg4_pending=h['pending'],mg5_pending=p['pending'])


def brief(plan,tasks,owner):
    selected=[k for k in sorted(tasks) if k[0]==owner]
    title,sources=HEADINGS[owner]
    lines=[f"# NEXT-96 · {owner} · "+plan['owners'][owner], '',title,'',sources,'',
           '[Coordinator rules and handoff format](README.md) · [Atlas](output/pdf/atlas.pdf) · [Task definitions](plan.json)','',
           '## Start instruction','',
           f'You own only {owner} tasks under NEXT-96. Read the common rules and the assigned row below. Verify every required receipt before work. Return one manifest and the artifact for that ID. Do not start a successor on your own.',
           '', '## Dependencies','',
           'Solid arrows are required inputs. Dashed arrows show a handoff to another owner. A blocked input holds its descendants. Always send the blocker to Q.','', '~~~mermaid','flowchart TD']
    others=set()
    for k in selected:
        lines.append('    '+k+'["'+k+' · '+tasks[k]['title']+'"]')
    for k in selected:
        for p in tasks[k]['requires']:
            lines.append(f'    {p} --> {k}')
            if p[0]!=owner:
                others.add(p)
        for c in consumers(tasks,k):
            if c[0]!=owner:
                others.add(c)
                lines.append(f'    {k} -.-> {c}')
    for k in sorted(others):
        lines.append(f'    {k}["{k}"]:::handoff')
    lines+=['    classDef handoff fill:#eff4fa,stroke:#7796ae,color:#173653','~~~','',
            '## Task cards','']
    def links(keys):
        return ', '.join(f'[{k}]({k[0]}.md#{k.lower()})' for k in keys)
    for k in selected:
        n=tasks[k]
        lines += ['### '+k,'','**'+n['title']+'**','',
                  'Requires '+(links(n['requires']) or 'the pinned intake snapshot')+'.','',
                  n['action'],'','Write `'+n['artifact']+'`. Hand off to '+(links(consumers(tasks,k)) or 'the project register')+'.','',
                  '**If blocked**  '+n['if_blocked'],'']
    return '\n'.join(lines)


def joint(tasks):
    lines=['# NEXT-96 · All handoffs', '', '[Guide](README.md) · [Q](Q.md) · [A](A.md) · [B](B.md) · [C](C.md)', '',
           'Every arrow is a required receipt. Cross-check IDs against the individual cards. Negative results may close a task after review. Missing evidence cannot.', '',
           '~~~mermaid','flowchart TD']
    for k,node in tasks.items():
        lines.append('    '+k+'["'+k+' · '+node['title']+'"]:::'+k[0])
    for k,node in tasks.items():
        for p in node['requires']:
            lines.append(f'    {p} --> {k}')
    for owner,color in zip('QABC',('#dbe8f0','#d8eaff','#dbf4eb','#eee5fa')):
        lines.append(f'    classDef {owner} fill:{color},stroke:#557087,color:#102b43')
    return '\n'.join(lines+['~~~',''])


def main():
    if not __debug__:
        raise RuntimeError('Run validation with Python assertions enabled')
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='regenerate agent cards')
    parser.add_argument('--state',type=Path,help='coordinator status map for advisory readiness')
    args=parser.parse_args()
    plan=read()
    tasks=validate(plan)
    for owner in (*plan['owners'],'all'):
        target=HERE/(owner+'.md')
        content=joint(tasks) if owner=='all' else brief(plan,tasks,owner)
        if args.write:
            target.write_text(content)
        if target.read_text()!=content:
            raise ValueError('Stale task card '+owner)
    state={} if not args.state else json.loads(args.state.read_text())
    print(json.dumps(dict(plan='NEXT-96',tasks=len(tasks),dependencies=sum(len(n['requires']) for n in tasks.values()),
                          snapshot=snapshot(plan),eligible_for_review=ready(tasks,state),execution=False),indent=2))


if __name__=='__main__':
    main()

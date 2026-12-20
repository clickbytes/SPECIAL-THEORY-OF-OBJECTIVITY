"""Build and validate the three-lane dispatch graph from the immutable five-role plan."""
from collections import Counter
from graphlib import TopologicalSorter
from pathlib import Path
import json

HERE = Path(__file__).resolve().parent
OLD = HERE / 'AGENT-FLOW.json'
ROLES = {
    'A': ('Growth and historical evidence', ['L1', 'L2']),
    'B': ('Geometry and propagation', ['L3', 'L4']),
    'D': ('Integrity, statistics and independent review', ['L5']),
}


def main():
    old = json.loads(OLD.read_text())
    nodes = {n['id']: dict(n) for n in old['nodes']}
    for node in nodes.values():
        for role, (_, previous) in ROLES.items():
            if node['owner'] in previous:
                node['owner'] = role
                break
    # The independent reviewer, rather than the historical producer, audits MG4.
    nodes['L1-02']['owner'] = 'D'
    def add(key, owner, dependencies, title, criteria, experiments=(), hypotheses=()):
        nodes[key] = dict(id=key, owner=owner, depends_on=list(dependencies), title=title,
                          exit_criteria=criteria, status='PENDING', resource='light',
                          experiments=list(experiments), hypotheses=list(hypotheses))
    add('A-01', 'A', ['R0'], 'Snapshot and generator contract', 'Version tags, ancestry, actual graph size, event schedule, alternate schedules and initial graphs; retain TD=A alias, original IDs and graph hash; deterministic small controls', ['E1','E3','E5','E7'])
    add('A-02', 'A', ['R0'], 'Archive mechanism readout', 'Analyze all 204 already replayed histories for interface scarcity, cancellation, age and drift; no rerun of verified tasks', ['E3'], ['H3'])
    add('B-01', 'B', ['A-01'], 'Sparse probe integration and calibration', 'Read actual base/10 snapshot; integer seed words; sampled localized sources, no dense N×N; endpoint MSD, exact heat/wave, energy, arrival and ancestry controls; benchmark RSS', ['E5','E6','E7'], ['H4','H6','H7'])
    add('B-02', 'B', ['A-01'], 'Phase and held-out analysis repair', 'Active edge share, actual sizes, condition grouping, normalized holdout index, fixed windows, competing models and curve equivalence', ['E4','E5'], ['H4','H5'])
    add('D-01', 'D', ['R0'], 'Scheduler release and recovery safeguards', 'Bind code/task/data hashes, exclusive writer, real process interruption in temporary synthetic queue; validate corruption recovery and explicit blocked children')
    add('D-02', 'D', ['R0'], 'Statistical calibration and power', 'Rename statistics module; equivalence and exact binomial power; complete families, history blocks, missing outcomes and coverage controls', ['E1','E4','E5'], ['H1','H2','H4','H5'])
    add('D-03', 'D', ['A-01','B-01','B-02','D-01','D-02'], 'Independent end-to-end readiness audit', 'Synthetic growth→cheap→depth/probe→audit, schema and task coverage, release integrity, TD alias, separate family 52 blind minimum and versioned addendum')
    nodes['L2-01']['depends_on'] += ['A-01','A-02']
    nodes['L3-01']['depends_on'] += ['B-01','B-02']
    nodes['L4-01']['depends_on'] += ['B-01']
    nodes['L5-01']['depends_on'] += ['D-03']
    nodes['L2-04']['exit_criteria'] = 'Use completed 204/204 archive replay and A-02 readout; finish frozen interventions and audit; no duplicate archive calculations'
    nodes['L5-04']['exit_criteria'] = 'Independent family 52 with >=32 blocks, sealed predictions, grammar C and withheld size/parameters; A/B execute assigned tasks through coordinator queue, D controls access and review'
    # Retain original scientific nodes and dependencies verbatim as a subset.
    for orig in old['nodes']:
        assert set(orig['depends_on']) <= set(nodes[orig['id']]['depends_on'])
    order = list(TopologicalSorter({k:n['depends_on'] for k,n in nodes.items()}).static_order())
    assert len(order) == len(nodes)
    def ancestors(k):
        result = set()
        for dep in nodes[k]['depends_on']:
            result.add(dep)
            result.update(ancestors(dep))
        return result
    for k in ('L2-02','L2-03','L2-05','L3-02','L3-03','L3-04','L4-02','L4-03'):
        assert 'C-02' in ancestors(k)
    for k in ('L2-06','L3-05','L4-04','L5-03'):
        assert 'C-03' in ancestors(k)
    assert 'C-04' in ancestors('L5-04')
    assert {'L1-02','L5-05'} <= ancestors('C-05')
    assert {'A-01','A-02','B-01','B-02','D-01','D-02','D-03'} <= ancestors('C-02')
    hist = Counter(t['status'] for t in json.loads((HERE.parent/'mg-rel-04'/'depth-results.json').read_text())['tasks'])
    tasks = [json.loads(line) for line in (HERE/'tasks.jsonl').read_text().splitlines()]
    assert len({t['id'] for t in tasks}) == len(tasks) == 10640
    assert hist == Counter(COMPUTED=562, PENDING=1422)
    graph = dict(campaign='MG-REL-05', revision='three-agent-v1', parent_plan='AGENT-FLOW.json',
                 baseline_commit='7bf3af69e26c2c23098e43eab4f5fa71879f7724',
                 agents=[dict(id=k, title=v[0], model='gpt-6-luna', reasoning_effort='high', fork_turns='none') for k,v in ROLES.items()],
                 coordinator=old['coordinator'], resources=old['resources'] | {'research_agent_roles':3},
                 coverage=dict(historical=dict(hist), archive_replay_completed=204, pilot_unique=len(tasks), pilot_computed=0,
                               confirm_min_blocks=32, blind_min_blocks=32), nodes=list(nodes.values()))
    (HERE/'THREE-AGENT-FLOW.json').write_text(json.dumps(graph,indent=2)+'\n')
    for role, (title, _) in ROLES.items():
        owned={k for k,n in nodes.items() if n['owner']==role}
        external={d for k in owned for d in nodes[k]['depends_on'] if d not in owned}
        outgoing={k for k,n in nodes.items() if n['owner']!=role and set(n['depends_on']) & owned}
        visible=owned|external|outgoing
        lines=[f'# Agent {role} — {title}', '', 'See [shared coordination contract](THREE-AGENT-COORDINATION.md). External nodes are shaded; their owners retain execution and release authority.', '', '```mermaid','flowchart TD']
        for k in order:
            if k in visible:
                label=nodes[k]['title'].replace('"',"'")
                lines.append(f'  {k.replace("-","_")}["{k}: {label}"]')
        for k in order:
            if k in visible:
                for d in nodes[k]['depends_on']:
                    if d in visible and (k in owned or d in owned):
                        lines.append(f'  {d.replace("-","_")} --> {k.replace("-","_")}')
        lines.append('  classDef external fill:#dddddd,color:#222,stroke:#777')
        for k in sorted(visible-owned):lines.append(f'  class {k.replace("-","_")} external')
        lines += ['```','','## Owned deliverables','','| Node | Completion criterion |','|---|---|']
        for k in order:
            if k in owned:lines.append(f'| {k} | {nodes[k]["exit_criteria"]} |')
        (HERE/f'FLOW-AGENT-{role}.md').write_text('\n'.join(lines)+'\n')
    validation=dict(status='PASS', agents=3, nodes=len(nodes), edges=sum(len(n['depends_on']) for n in nodes.values()), historical=dict(hist), pilot=len(tasks), topological_order=order, roles={k:sum(n['owner']==k for n in nodes.values()) for k in ROLES})
    (HERE/'three-agent-flow-validation.json').write_text(json.dumps(validation,indent=2)+'\n')
    print(json.dumps(validation,indent=2))

if __name__=='__main__':main()

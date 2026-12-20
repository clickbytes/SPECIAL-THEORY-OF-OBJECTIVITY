"""Validate the five-agent research DAG and its dispatch baseline."""
from collections import Counter
from graphlib import TopologicalSorter
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent


def main():
    graph=json.loads((HERE/'AGENT-FLOW.json').read_text())
    agents=graph['agents'];ids={a['id'] for a in agents}
    assert ids=={'L1','L2','L3','L4','L5'} and len(agents)==5
    assert all(a['model']=='gpt-6-luna' and a['reasoning_effort']=='high' and a['fork_turns']=='none' for a in agents)
    nodes={n['id']:n for n in graph['nodes']}
    assert len(nodes)==len(graph['nodes'])
    assert all(n['owner'] in ids|{'C'} for n in nodes.values())
    assert all(set(n['depends_on'])<=nodes.keys() for n in nodes.values())
    order=list(TopologicalSorter({k:n['depends_on'] for k,n in nodes.items()}).static_order())
    assert len(order)==len(nodes)
    def ancestors(key):
        found=set();pending=list(nodes[key]['depends_on'])
        while pending:
            parent=pending.pop()
            if parent not in found:
                found.add(parent);pending.extend(nodes[parent]['depends_on'])
        return found
    for key in ('L2-02','L2-03','L2-04','L2-05','L3-02','L3-03','L3-04','L4-02','L4-03'):
        assert 'C-02' in ancestors(key)
    for key in ('L2-06','L3-05','L4-04','L5-03'):
        assert 'C-03' in ancestors(key)
    assert 'C-04' in ancestors('L5-04')
    assert {'L1-02','L5-05'}<=ancestors('C-05')
    assert set().union(*(set(n['experiments']) for n in nodes.values()))=={f'E{i}' for i in range(1,8)}
    assert set().union(*(set(n['hypotheses']) for n in nodes.values()))=={f'H{i}' for i in range(1,8)}
    counts=graph['coverage_at_freeze'];historical=json.loads((HERE.parent/'mg-rel-04'/'depth-results.json').read_text())
    hs=Counter(row['status'] for row in historical['tasks'])
    assert len(historical['tasks'])==counts['historical_total'] and hs['COMPUTED']==counts['historical_completed'] and hs['PENDING']==counts['historical_pending']
    tasks=[json.loads(line) for line in (HERE/'tasks.jsonl').read_text().splitlines()]
    pc=Counter(row['kind'] for row in tasks)
    assert len(tasks)==counts['pilot_total_unique'] and pc==Counter(growth=counts['pilot_growth'],depth=counts['pilot_depth'],probe=counts['pilot_probes'])
    assert counts['confirm_min_blocks']>=32 and counts['blind_min_blocks']>=32
    r=graph['resources'];assert r['maximum_active_agent_roles_in_session']<r['actual_session_slots_including_coordinator']<=5 and r['historical_worker_max']==3 and r['one_mg5_scheduler']
    print(json.dumps(dict(status='PASS',agents=len(agents),nodes=len(nodes),edges=sum(len(n['depends_on']) for n in nodes.values()),historical_counts=dict(hs),pilot_counts=dict(pc),topological_order=order),indent=2))

if __name__=='__main__':main()

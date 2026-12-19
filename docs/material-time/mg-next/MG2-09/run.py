"""Record the Lorentz gate without launching unqualified experiments."""
from pathlib import Path
import hashlib
import json

HERE = Path(__file__).resolve().parent
LAB = HERE.parents[4]


if __name__ == '__main__':
    graph = json.loads((LAB/'clickbytes/physics/MIDDLEGROUND_GRAPH.json').read_text())
    nodes = {node['id']: node for node in graph['nodes']}
    gates = {key: nodes[key]['stage'] for key in ('MG2-G1', 'MG2-G2', 'MG2-G3', 'MG2-08')}
    result = {
        'campaign': 'MG-REL-02',
        'model_id': 'MG2-09 candidate effective Lorentz screen',
        'status': 'BLOCKED',
        'evidence_status': 'OPEN',
        'gate_stages': gates,
        'reason': 'MG2-08 has no independently calibrated common trajectory, spatial standard or two-process clock data.',
        'cells': {stage: 'NOT_RUN' for stage in (
            'A_effective_spatial_geometry', 'B_dispersion', 'C_stability', 'D_full_criterion')},
        'parameters': {'as_frozen': 'PROTOCOL.md'},
        'seeds': [],
        'sizes': [],
        'controls': [],
        'uncertainty': 'Not estimable without admissible input.',
        'command': 'python run.py',
        'protocol_sha256': hashlib.sha256((HERE/'PROTOCOL.md').read_bytes()).hexdigest(),
        'code_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
    }
    (HERE/'results.json').write_text(json.dumps(result, indent=2)+'\n')

"""Campaign structural audit and immutable evidence inventory."""
from pathlib import Path
import hashlib
import json
import subprocess
import time

HERE = Path(__file__).resolve().parent
CAMP = HERE.parent
ROOT = HERE.parents[4]
STO = ROOT/'SPECIAL-THEORY-OF-OBJECTIVITY'


def sha(path):
    digest=hashlib.sha256()
    with path.open('rb') as stream:
        for chunk in iter(lambda: stream.read(1024*1024),b''):
            digest.update(chunk)
    return digest.hexdigest()


def verify_graph():
    graph=json.loads((ROOT/'clickbytes/physics/MIDDLEGROUND_GRAPH.json').read_text())
    nodes={n['id']:n for n in graph['nodes']}
    assert len(nodes)==len(graph['nodes'])==53
    visiting=set()
    completed=set()

    def visit(identifier):
        if identifier in completed:
            return
        assert identifier not in visiting, f'cycle: {identifier}'
        visiting.add(identifier)
        for dependency in nodes[identifier]['dependencies']:
            visit(dependency['id'])
        visiting.remove(identifier)
        completed.add(identifier)

    for identifier in nodes:
        visit(identifier)
    return {i:n['stage'] for i,n in nodes.items() if i.startswith('MG2-')}


def validate_models():
    models=json.loads((CAMP/'MG2-00/model-genealogy.json').read_text())['models']
    documented={}
    for model in models:
        depth=1+max(documented[p] for p in model['parents']) if model['parents'] else 0
        assert model['depth']==depth<=6
        documented[model['id']]=depth
    return documented


def main():
    start=time.monotonic()
    baseline=json.loads((CAMP/'MG2-00/results.json').read_text())
    source_verification=[]
    for source in baseline['sources']:
        digest=sha(ROOT/source['path'])
        assert digest==source['expected'], source['path']
        source_verification.append(source['path'])
    protocols={}
    packets={}
    files={}
    historical_checksums=[]
    for packet in sorted(CAMP.glob('MG2-*')):
        protocol=packet/'PROTOCOL.md'
        recorded=(packet/'protocol.sha256').read_text().split()[0]
        committed=subprocess.check_output(['git','-C',str(STO),'show',
                     '65e45aa:'+str(protocol.relative_to(STO))])
        assert sha(protocol)==recorded==hashlib.sha256(committed).hexdigest()
        protocols[packet.name]=recorded
        required=['PROTOCOL.md','protocol.sha256','run.py','results.json','READOUT.md','REVIEW.md']
        packets[packet.name]={'missing':[name for name in required if not (packet/name).exists()]}
        for checksum in packet.glob('*.sha256'):
            for line in checksum.read_text().splitlines():
                if not line.strip():
                    continue
                digest,name=line.split(maxsplit=1)
                path=packet/name.strip()
                if path.exists():
                    actual=sha(path)
                    if actual!=digest:
                        # Numerical continuations preserve the earlier runner bytes.
                        historical=[candidate for candidate in path.parent.glob('*-run.py')
                                    if sha(candidate)==digest]
                        assert historical, f'Checksum mismatch {path}: {actual} != {digest}'
                        historical_checksums.append({'check':str(checksum.relative_to(CAMP)),
                            'original':str(path.relative_to(CAMP)),
                            'preserved':str(historical[0].relative_to(CAMP)),'sha256':digest})
                else:
                    # Some packets describe model dependencies outside their directory.
                    raise FileNotFoundError(path)
        for path in sorted(packet.rglob('*')):
            if not path.is_file() or '__pycache__' in path.parts or path.suffix=='.tmp':
                continue
            if path in (HERE/'results.json', HERE/'evidence-manifest.json'):
                continue
            files[str(path.relative_to(CAMP))]=sha(path)
    native_log=(HERE/'pytest.log').read_text()
    result={
        'campaign':'MG-REL-02',
        'model_id':'coordination structural audit',
        'source_artifacts_verified':len(source_verification),
        'protocol_checkpoints':protocols,
        'graph_stages':verify_graph(),
        'mutation_depths':validate_models(),
        'packet_deliverables':packets,
        'historical_checksum_resolutions':historical_checksums,
        'sto_native_test_log':native_log,
        'evidence_files':len(files),
        'command':'python run.py',
        'code_sha256':sha(HERE/'run.py'),
        'runtime_seconds':time.monotonic()-start,
        'status':'STRUCTURAL_CHECK_ONLY',
    }
    manifest=HERE/'evidence-manifest.json'
    manifest.write_text(json.dumps(files,indent=2)+'\n')
    result['evidence_manifest_sha256']=sha(manifest)
    (HERE/'results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(f"Verified {len(source_verification)} sources, {len(protocols)} protocols, {len(files)} artifacts, DAG and D6.")


if __name__=='__main__':
    main()

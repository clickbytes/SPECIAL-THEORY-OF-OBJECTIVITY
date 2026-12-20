"""Inject real interruption, corruption and missing output in a temporary namespace."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import time

CLI = [sys.executable, str(Path(__file__).with_name('isolated.py'))]


def simulate():
    with tempfile.TemporaryDirectory(prefix='mg5scratch09-', dir='/tmp') as scratch:
        root = Path(scratch)
        token = root.name
        events = []

        def run(stage, expected):
            t0 = time.monotonic()
            result = subprocess.run([*CLI,stage,token], capture_output=True,text=True,check=True)
            data = [json.loads(line) for line in result.stdout.splitlines()]
            assert [r['status'] for r in data] == expected
            events.append(dict(action=stage, elapsed=time.monotonic()-t0,rows=data))
            return data

        def reject():
            result = subprocess.run([*CLI,'audit',token],capture_output=True,text=True)
            assert result.returncode and 'absent or invalid' in result.stderr
            events.append(dict(action='audit', status='REJECTED'))

        with subprocess.Popen([*CLI,'run',token], stdout=subprocess.PIPE,text=True) as proc:
            first = [json.loads(proc.stdout.readline()) for _ in range(3)]
            assert [r['status'] for r in first]==['STARTED','COMPUTED','STARTED']
            proc.kill()
            assert proc.wait()==-9
            assert len(list(root.glob('*.json')))==1
            events.append(dict(action='kill_after_second_start', rows=first))
        reject()
        first_path = root/(first[0]['id']+'.json')
        pristine = first_path.read_bytes()
        run('run',['VERIFIED','STARTED','COMPUTED'])
        assert first_path.read_bytes()==pristine
        before = {p:p.stat().st_mtime_ns for p in root.glob('*.json')}
        run('run',['VERIFIED','VERIFIED'])
        assert before == {p:p.stat().st_mtime_ns for p in root.glob('*.json')}
        first_path.write_bytes(b'{')
        reject()
        run('run',['QUARANTINED','VERIFIED','STARTED','COMPUTED'])
        bad, = root.glob('quarantine-*')
        assert bad.read_bytes()==b'{'
        run('audit',['VERIFIED','VERIFIED'])
        results = []
        for path in sorted(root.glob('*.json')):
            payload = json.loads(path.read_bytes())['payload']
            record = payload['record']
            results.append(dict(id=payload['id'], descriptor=payload['descriptor'],
                                metadata=record['metadata_status'],gap=record['E6']['relaxation'],
                                seconds=record['elapsed_seconds']))
        return dict(events=events,results=results)


if __name__ == '__main__':
    print(json.dumps(simulate(),indent=2,allow_nan=False))

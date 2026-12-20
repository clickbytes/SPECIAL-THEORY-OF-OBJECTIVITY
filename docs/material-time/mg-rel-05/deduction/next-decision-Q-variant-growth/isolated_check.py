"""Read-only copy test for actual failed variant growth outputs."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import sys
import tempfile
from variant_trap import augment

def sha(path):
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    parser.add_argument('--replay',action='store_true')
    a=parser.parse_args()
    site=a.repo.resolve()/'docs/material-time/mg-rel-05'
    sys.path.insert(0,str(site))
    import campaign,runner
    cases=[]
    for variant in ('path_2','triangle'):
        task=runner.m.Task(family=50,history=201,root=0,q=50,a=25,b=25,kernel='candidate',initial_graph=variant)
        ident='grow:'+task.key
        state=site/'state'/(hashlib.sha256(ident.encode()).hexdigest()+'.json')
        source=json.loads(state.read_text())
        assert source['status']=='FAILED' and source['error']=='AssertionError()'
        native_folder=site/'data'/task.key
        log=site/source['log']
        assert 'assert check_output(row)' in log.read_text()
        with tempfile.TemporaryDirectory() as tmp:
            work=Path(tmp);target=work/'data'/task.key
            target.parent.mkdir()
            shutil.copytree(native_folder,target)
            before={p.name:sha(p) for p in target.iterdir() if p.is_file()}
            runner.HERE=work;runner.DATA=work/'data';campaign.HERE=work;campaign.STATE=work/'state'
            assert not runner.complete(task,7,'cheap')
            added=augment(task,7,'cheap',runner)
            assert len(added)==4 and runner.complete(task,7,'cheap')
            assert campaign.check_output(source['task'])
            manifest=campaign.artifact_manifest(source['task'])
            assert all(isinstance(r['sha256'],str) for r in manifest)
            after={p.name:sha(p) for p in target.iterdir() if p.is_file()}
            assert all(after[k]==v for k,v in before.items())
            assert set(after)-set(before)=={p.name for p in added}
            if a.replay:
                original=runner.run_task
                def wrapped(task,gmax,metrics,grammar):
                    result=original(task,gmax,metrics,grammar)
                    result['variant_trap_augmentation']=[str(p.relative_to(runner.HERE)) for p in augment(task,gmax,metrics,runner)]
                    return result
                runner.run_task=wrapped
                try:replayed=campaign.run_one(source['task'],source['code_sha256'])
                finally:runner.run_task=original
                assert replayed['status']=='COMPUTED',replayed
                assert replayed['output_manifest']==manifest
                assert all(sha(target/k)==v for k,v in after.items())
            else:replayed=None
            # Verify corrupt snapshot bytes fail closed while leaving original source untouched.
            p=runner.cheap_path(task,6,'base')
            raw=p.with_suffix('.npz')
            with raw.open('ab') as stream:stream.write(b'bad')
            from variant_trap import audit_row
            try:audit_row(p,task,runner)
            except ValueError as exc:assert 'checksum' in str(exc)
            else:raise AssertionError('mutated snapshot admitted')
            cases.append(dict(task=task.as_dict(),failed_state_sha256=sha(state),failed_log_sha256=sha(log),
               original_artifacts=before,added={p.name:after[p.name] for p in added},
               audits={p.name:json.loads(p.read_bytes()) for p in added},native_manifest=manifest,
               corrupt_rejected=True,legacy_fields_preserved=True,replayed_state=replayed))
        assert all(sha(native_folder/k)==v for k,v in before.items())
    a.output.write_text(json.dumps(dict(cases=cases),indent=2,allow_nan=False)+'\n')
    print(f'{len(cases)} actual failed variants recovered in isolation.')

if __name__=='__main__':main()

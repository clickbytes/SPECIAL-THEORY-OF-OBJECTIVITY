"""Preserve original terminal failure/block states and partial artifact digests after drain."""
import argparse
import fcntl
import hashlib
import json
from pathlib import Path
import shutil
import subprocess


def sha(path):
    with path.open('rb') as stream:return hashlib.file_digest(stream,'sha256').hexdigest()


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--repo',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    repo=args.repo.resolve();site=repo/'docs/material-time/mg-rel-05'
    gitdir=Path(subprocess.check_output(['git','-C',str(repo),'rev-parse','--absolute-git-dir'],text=True).strip())
    out=args.output.resolve()
    if out.exists():raise ValueError('failure receipt directory must be new')
    out.mkdir(parents=True)
    with (gitdir/'mg-rel-windows/pilot.lock').open('a') as supervisor, (site/'campaign.scheduler.lock').open('a') as scheduler:
        fcntl.flock(supervisor,fcntl.LOCK_EX|fcntl.LOCK_NB)
        fcntl.flock(scheduler,fcntl.LOCK_EX|fcntl.LOCK_NB)
        states={}
        for p in (site/'state').glob('*.json'):
            if len(p.stem)!=64:continue  # prior recovery artifacts are separate
            v=json.loads(p.read_bytes())
            assert p.stem==hashlib.sha256(v['id'].encode()).hexdigest()
            states[v['id']]=(p,v)
        failures={k:(p,v) for k,(p,v) in states.items() if v['status']=='FAILED'}
        if not failures:raise ValueError('no failed native states')
        included=set(failures)
        while True:
            descendants={ident for ident,(_,value) in states.items()
                         if value['status']=='BLOCKED' and any(d.get('id') in included for d in value.get('dependencies',[]))}
            if descendants <= included:break
            included.update(descendants)
        records=[]
        for ident,(path,value) in states.items():
            if ident not in included:continue
            copy=out/path.name
            shutil.copyfile(path,copy)
            record=dict(id=ident,status=value['status'],state_sha256=sha(copy),file=copy.name)
            if ident in failures:
                log=site/value['log']
                logcopy=out/(path.stem+'.log')
                shutil.copyfile(log,logcopy)
                row=value['task'];variant=row['task'].get('initial_graph','single_edge')
                log_text=log.read_text()
                known_scope=row['kind']=='growth' and variant in ('path_2','triangle') and value.get('error')=='AssertionError()'
                if known_scope and 'assert check_output(row)' in log_text:
                    diagnosis='VARIANT_LEGACY_TRAP_ARTIFACT_MISSING'
                elif known_scope and 'assert self.vertex_tags[shared]' in log_text and 'in verify' in log_text:
                    diagnosis='VARIANT_INITIAL_VERTEX_GUARD'
                else:
                    diagnosis='UNRESOLVED'
                known=diagnosis!='UNRESOLVED'
                folder=site/'data'/ident.removeprefix('grow:')
                artifacts=[]
                for p in sorted(folder.glob('*')):
                    if p.is_file():artifacts.append(dict(path=str(p.relative_to(site)),size=p.stat().st_size,sha256=sha(p)))
                record.update(known_variant_failure=known,diagnosis=diagnosis,log=logcopy.name,log_sha256=sha(logcopy),
                              partial_artifacts=artifacts)
            records.append(record)
        output=dict(native_release_sha256=sha(site/'PILOT-RELEASE.json'),failures=len(failures),
                    blocked_dependents=sum(x['status']=='BLOCKED' for x in records),
                    all_failures_known=all(x.get('known_variant_failure') for x in records if x['status']=='FAILED'),
                    records=records)
        (out/'receipt.json').write_text(json.dumps(output,indent=2,allow_nan=False)+'\n')
        print(json.dumps({k:v for k,v in output.items() if k!='records'},indent=2))
        if not output['all_failures_known']:raise RuntimeError('unresolved native failure; preserve receipt and investigate')

if __name__=='__main__':main()

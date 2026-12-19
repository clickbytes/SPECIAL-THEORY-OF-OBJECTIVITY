"""Verify historical manifests and capture detached-worktree status differences."""
from pathlib import Path
import hashlib, json, subprocess, sys
root=Path('/home/ppotepa/git/labs/physics/STO-MGREL05-history')
source=root/'docs/material-time/mg-rel-04'
out=Path(__file__).resolve().parent

def digest(path):
    with path.open('rb') as stream:
        return hashlib.file_digest(stream,'sha256').hexdigest()

phase=sys.argv[1]
records={}
for name in ('artifact-manifest.json','depth-manifest.json'):
    path=source/name
    manifest=json.loads(path.read_text())
    differences=[]
    for key,expected in manifest.items():
        file=source/key
        actual=digest(file) if file.is_file() else None
        if actual!=expected:
            differences.append(dict(path=key,expected_sha256=expected,actual_sha256=actual))
    records[name]=dict(manifest_sha256=digest(path),entries=len(manifest),matched=len(manifest)-len(differences),differences=differences)
tracked=subprocess.check_output(['git','-C',str(root),'status','--porcelain','--untracked-files=no'],text=True)
records['tracked_git_status']=tracked.splitlines()
records['commit']=subprocess.check_output(['git','-C',str(root),'rev-parse','HEAD'],text=True).strip()
(out/f'manifests-{phase}.json').write_text(json.dumps(records,indent=2)+'\n')
print({k:v if not isinstance(v,dict) else (v['entries'],v['matched'],v['differences']) for k,v in records.items()},flush=True)

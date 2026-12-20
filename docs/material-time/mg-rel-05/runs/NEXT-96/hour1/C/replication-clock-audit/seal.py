"""Git-tree and file checks for the h1–32 training seal. No scoring NPZ access."""
import hashlib
import json
from pathlib import Path
import subprocess
from stats import Q,HERE,sha

COMMIT = '4310396b46e0a7f7bf88c285d9fd3500d5489dc3'


def main():
    def git(*args):
        return subprocess.check_output(['git',*args],cwd=Q)
    names = git('ls-tree','-r','--name-only',COMMIT,'--','.').decode().splitlines()
    included = {name for name in names if name.startswith('records/')}
    assert included=={f'records/h{h:03d}.npz' for h in range(1,33)}
    assert not {'scores.json','residuals.csv'}.intersection(names)
    train = json.loads((Q/'training.json').read_bytes())
    for name in sorted(included|{'clock.py','training.json','PROTOCOL.md'}):
        sealed = git('show',COMMIT+':./'+name)
        assert hashlib.sha256(sealed).hexdigest()==sha(Q/name)
        if name.startswith('records/'):
            assert sha(Q/name)==train['record_sha256'][Path(name).name]
    assert train['histories']==list(range(1,33))
    print(json.dumps(dict(commit=COMMIT,train_records=len(included),scoring_records=0,
                         training_sha256=sha(Q/'training.json'),protocol_sha256=sha(Q/'PROTOCOL.md'),
                         evaluator_sha256=sha(Q/'clock.py')),indent=2))


if __name__=='__main__':
    main()

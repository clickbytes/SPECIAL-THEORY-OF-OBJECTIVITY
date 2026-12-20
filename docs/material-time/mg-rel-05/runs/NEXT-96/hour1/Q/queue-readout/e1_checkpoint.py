"""Read E1 using a committed state snapshot while the separate queues run."""
import hashlib
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile

ROOT=Path(__file__).resolve().parents[5]
sys.path.insert(0,str(ROOT))
import campaign

def main(revision,output):
    prefix=subprocess.check_output(['git','rev-parse','--show-prefix'],cwd=ROOT,text=True).strip()
    rows,_=campaign.validate_release(ROOT/'PILOT-RELEASE.json',campaign.load_plan())
    known=set(subprocess.check_output(['git','ls-tree','-r','--name-only',revision,'--',prefix+'state/'],cwd=ROOT.parents[2],text=True).splitlines())
    with tempfile.TemporaryDirectory() as tmp:
        campaign.STATE=Path(tmp)
        for row in rows:
            if 'E1' not in row.get('experiments',[]):continue
            name=hashlib.sha256(row['id'].encode()).hexdigest()+'.json'
            rel=prefix+'state/'+name
            if rel in known:
                (campaign.STATE/name).write_bytes(subprocess.check_output(['git','show',revision+':'+rel],cwd=ROOT))
        sys.argv=['pilot_review.py','--data-root',str(ROOT/'data'),'--release-manifest',str(ROOT/'PILOT-RELEASE.json'),'--output',output]
        runpy.run_path(str(ROOT/'pilot_review.py'),run_name='__main__')

if __name__=='__main__':
    main(*sys.argv[1:])

"""Bounded sequential triangle guarded recovery with retained attempt receipts."""
import argparse
import json
from pathlib import Path
import shutil
import time

from matrix import execute,write_json,HERE,safe_root,enforce_resources
from compare import compare_pair


def run(root,output,minutes):
    enforce_resources()
    root=safe_root(root);output=Path(output).absolute()
    output.mkdir(parents=True,exist_ok=True)
    logs=output/'logs';logs.mkdir(exist_ok=True)
    deadline=time.monotonic()+minutes*60
    report=[]
    for case in (4,5):
        data=dict(case=case,tag='base',attempts=[],original_reference_gap='HELD_RESOURCE_SCOPE')
        report.append(data)
        folder=root/f'case{case}'
        base=folder/'base-manifest.json'
        if not base.exists():
            if folder.exists():
                data['status']='HELD_PARTIAL_FIXTURE'
                write_json(output/'status.json',report)
                continue
            attempt=execute([str(HERE/'fixture.py'),'generate','--root',str(root),'--case',str(case)],
                            f'fixture-case{case}',logs,root,deadline,300)
            data['fixture_attempt']=attempt
            if attempt['status']!='EXITED' or not base.exists():
                data['status']='HELD_FIXTURE'
                write_json(output/'status.json',report)
                continue
        shutil.copyfile(base,output/f'fixture-case{case}-base-manifest.json')
        for mode in ('cached','gap_only'):
            label=f'case{case}-base-{mode}'
            receipt=output/(label+'.receipt.json')
            if not receipt.exists():
                attempt=execute([str(HERE/'triangle_guarded.py'),'--root',str(root),'--case',str(case),
                                 '--mode',mode,'--output',str(output)],label,logs,root,deadline,600)
                if not receipt.exists():
                    write_json(receipt,dict(case=case,tag='base',mode=mode,**attempt))
            else:
                attempt=dict(status='RETAINED')
            row=json.loads(receipt.read_bytes())
            data['attempts'].append(dict(mode=mode,status=row['status'],attempt=attempt))
            print(case,mode,row['status'],row.get('overall_seconds'),flush=True)
            write_json(output/'status.json',report)
        comparison=compare_pair(output,case,'base',reference_mode='gap_only',candidate_mode='cached')
        comparison['independent_parity']=bool(comparison.get('core_exact') and not comparison.get('legacy_propagation',{}).get('mismatches'))
        write_json(output/f'case{case}-comparison.json',comparison)
        data['status']=comparison['status'];data['independent_parity']=comparison['independent_parity']
        print(case,data['status'],data['independent_parity'],flush=True)
        write_json(output/'status.json',report)
    return report


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root',required=True)
    p.add_argument('--output',required=True)
    p.add_argument('--minutes',type=float,required=True)
    a=p.parse_args()
    run(a.root,a.output,a.minutes)

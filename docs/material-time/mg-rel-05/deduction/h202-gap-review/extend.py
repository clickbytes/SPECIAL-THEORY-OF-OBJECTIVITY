"""Additional archived pilot cells with deterministic per-graph streams."""
import argparse
import csv
from pathlib import Path
import json
import subprocess
import sys
import tempfile
import time

from review import CASES, HERE, check
from sensitivity import SIZES, DRAWS

HISTORIES = (204,201,205,206,207,208)
COLUMNS = ["id","status","graph","snapshot","sizes_sha256","S8","S16","S32","S64",
           "native_S64","errors32","errors128","errors512"]


def record(key, result):
    row = result["row"]
    return [key,"COMPLETE",row["graph"],row["snapshot"],result["sizes_sha256"],
            *row["sums"],row["sample_sums"][3],*[result["rates"][str(s)]["errors"] for s in SIZES]]


def run(workers=1, deadline=None):
    from concurrent.futures import ThreadPoolExecutor
    output = csv.writer(sys.stdout,lineterminator="\n")
    output.writerow(COLUMNS)
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp)/"bitballs.so"
        subprocess.run(["cc","-O3","-std=c11","-Wall","-Wextra","-Werror",
                        "-fPIC","-shared",HERE/"bitballs.c","-o",binary],check=True)
        def execute(*args,timeout=180):
            return json.loads(subprocess.check_output(
                [sys.executable,"-B",HERE/"sensitivity.py",binary,*args],text=True,timeout=timeout))
        check(execute("controls")=={"controls":7,"status":"PASS"},"bitset controls")
        def compute(job):
            h,g,case = job
            key = f"h{h}-g{g}-{case}"
            left = 180 if deadline is None else min(180,deadline-time.time())
            if left<=0:
                return [key,"NOT_RUN_BUDGET"]
            try:
                result = execute(str(h),str(g),case,timeout=left)
                return record(key,result)
            except (subprocess.SubprocessError,ValueError) as err:
                return [key,"HOLD_"+type(err).__name__]
        jobs = [(h,g,c) for h in HISTORIES for g in (6,7) for c in CASES]
        with ThreadPoolExecutor(max_workers=workers) as pool:
            for row in pool.map(compute,jobs):
                output.writerow(row)
                sys.stdout.flush()
                print(row[0],row[1],file=sys.stderr,flush=True)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--workers",type=int,choices=(1,2),default=1)
    parser.add_argument("--deadline",type=float,help="optional UTC Unix cutoff")
    args = parser.parse_args()
    run(args.workers,args.deadline)

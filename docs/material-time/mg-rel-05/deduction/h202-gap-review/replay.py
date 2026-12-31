"""Recompute the finite pilot diagnostic in a fresh temporary directory."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

from review import CASES, HERE, check


def ask(*args, deadline=180):
    line = subprocess.check_output([sys.executable,"-B",*args], cwd=HERE,
                                   text=True, timeout=deadline)
    return json.loads(line)


def collect(inputs, results):
    check(set(inputs["inputs"])==set(results)==set(CASES), "missing case")
    for group in ("B0", "B1", "TD0", "TD1"):
        base, edit = [results[group+"-"+tag] for tag in ("base","10")]
        pair = [r.get("conservation",{}).get("sources") for r in (base,edit)]
        if all(pair):
            check(pair[0]==pair[1],"unpaired sources")
    return dict(inventory=inputs, results=results)


def replay():
    inputs = ask("review.py","inventory")
    results = {}
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp)/"balls.so"
        subprocess.run(["cc","-O3","-std=c11","-Wall","-Wextra","-Werror",
                        "-fPIC","-shared",HERE/"balls.c","-o",binary],check=True)
        check(ask("volume.py",binary,"controls")=={"controls":7,"status":"PASS"},
              "BFS controls failed")
        for key in CASES:
            print(key,file=sys.stderr,flush=True)
            data = {}
            for args in (("volume.py",binary,key),("review.py","solve",key)):
                try:
                    record = ask(*args)
                except (subprocess.SubprocessError, ValueError) as err:
                    record = dict(status="HOLD",reason=type(err).__name__)
                if args[0]=="volume.py":
                    data["volume"] = record
                elif "gap" in record:
                    data.update(record)
                else:
                    data["conservation"] = data["gap"] = record
            results[key] = data
    print(json.dumps(collect(inputs, results),indent=2,sort_keys=True,allow_nan=False))


if __name__=="__main__":
    replay()

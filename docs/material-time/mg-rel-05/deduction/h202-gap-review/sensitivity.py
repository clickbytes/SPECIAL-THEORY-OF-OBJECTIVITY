"""Second history and conditional sampling diagnostics. See PLAN-03.md."""
import hashlib
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

from paired import attach, controls, measure
from review import CASES, HERE, census, check, emit, np

DRAWS = 10000
SIZES = (32,128,512)


def choose_history():
    status = {r["native_probe_id"]:(r["status"],r["growth_status"])
              for r in census()["rows"]}
    for h in range(203,209):
        keys = [f"probe:f50-h{h}-r{r}-q05000-a02500-b02500-{g}-candidate:g7:{t}"
                for g,r,t in CASES.values()]
        if all(status[k]==("DEFERRED_G7_REVIEW","COMPUTED") for k in keys):
            return h
    raise ValueError("no second complete pilot history")


def wilson(errors):
    z = 1.959963984540054
    p = errors/DRAWS
    m = p + z*z/(2*DRAWS)
    r = z*math.sqrt((p*(1-p)+z*z/(4*DRAWS))/DRAWS)
    scale = 1+z*z/DRAWS
    return [max(0,(m-r)/scale),min(1,(m+r)/scale)]


def assess(func, h, g, case):
    n = 223950 if g==7 else 37326
    counts = np.zeros(n,dtype=np.int32)
    row = measure(func,case,g,h,counts)
    if h==202:
        previous = json.loads((HERE/"paired.json").read_bytes())[f"g{g}-{case}"]
        check(previous==row, "first history replay")
    grammar,root,tag = CASES[case]
    rates = {}
    for size in SIZES:
        seed = [20261231,603,h,g,int(grammar=="TD"),root,int(tag=="10"),size]
        rng = np.random.default_rng(seed)
        errors = 0
        for _ in range(DRAWS):
            origins = rng.choice(n,size,replace=False)
            eligible = 10*int(counts[origins].sum())<=size*n
            errors += int(eligible != row["pass_exact"])
        rates[str(size)] = dict(errors=errors, interval=wilson(errors))
    return dict(row=row, sizes_sha256=hashlib.sha256(counts.astype("<i4").tobytes()).hexdigest(),
                draws=DRAWS, rates=rates)


def run():
    second = choose_history()
    check(second==203,"history determination")
    with tempfile.TemporaryDirectory() as tmp:
        binary = Path(tmp)/"bitballs.so"
        subprocess.run(["cc","-O3","-std=c11","-Wall","-Wextra","-Werror",
                        "-fPIC","-shared",HERE/"bitballs.c","-o",binary],check=True)
        def execute(*args):
            return json.loads(subprocess.check_output(
                [sys.executable,"-B",__file__,binary,*args],text=True,timeout=180))
        check(execute("controls")=={"controls":7,"status":"PASS"},"bitset controls")
        for h in (second,202):
            for g in (6,7):
                for case in CASES:
                    name = f"h{h}-g{g}-{case}"
                    print(name,file=sys.stderr,flush=True)
                    try:
                        result = execute(str(h),str(g),case)
                    except (subprocess.SubprocessError,ValueError) as err:
                        result = dict(status="HOLD",reason=type(err).__name__)
                    print(json.dumps(dict(id=name,**result),sort_keys=True,allow_nan=False),flush=True)


if __name__=="__main__":
    if len(sys.argv)==1:
        run()
    else:
        func = attach(sys.argv[1])
        if sys.argv[2]=="controls":
            controls(func)
        else:
            emit(assess(func,int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]))

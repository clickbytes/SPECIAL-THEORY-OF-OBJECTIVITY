"""Independent N02 numerical index reference in distinct full probe."""
from pathlib import Path
import sys
import time

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/"next-decision-N-supplement"))
from gap_index import gap_check,incidence,sparse_count,ORDERINGS,WIDTHS


def verified_gap(n,edges):
    start=time.perf_counter()
    estimate=gap_check(n,edges)
    brackets=[]
    if estimate["status"]=="NUMERICALLY_RESOLVED":
        gap=estimate["gap"]
        lap,degree,_,_=incidence(n,edges)
        for width in WIDTHS:
            lower=gap*(1-width);upper=gap*(1+width)
            left=[sparse_count(lap,degree,lower,ordering) for ordering in ORDERINGS]
            right=[sparse_count(lap,degree,upper,ordering) for ordering in ORDERINGS]
            ok=(all(row["status"]=="RESOLVED" and row["count"]==1 for row in left)
                and all(row["status"]=="RESOLVED" and row["count"]>=2 for row in right)
                and len({row["count"] for row in right})==1)
            brackets.append(dict(relative_halfwidth=width,lower=lower,upper=upper,
                                 lower_counts=left,upper_counts=right,success=ok))
            if ok:
                return dict(status="NUMERIC_INDEX_BRACKET",gap=gap,relaxation_time=1/gap,
                            estimate=estimate,brackets=brackets,seconds=time.perf_counter()-start)
    return dict(status="WITHHELD_INDEX",gap=None,estimate=estimate,brackets=brackets,
                seconds=time.perf_counter()-start)

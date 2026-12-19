"""Exact rational conditional drift check by enumeration of A/B."""
from fractions import Fraction
from pathlib import Path
import json

count=0
for M in (1,6,11,101):
    for X in range(M+1):
        x=Fraction(X,M)
        for p in (Fraction(0),Fraction(1,4),Fraction(3,4),Fraction(1)):
            for q in (Fraction(0),Fraction(1,4),Fraction(1,2),Fraction(3,4),Fraction(9,10),Fraction(1)):
                direct=Fraction(0)
                for a in (0,1):
                    pa=x if a else 1-x
                    pb=q*a+(1-q)*p
                    for b in (0,1):
                        direct+=pa*(pb if b else 1-pb)*(Fraction(X-a+6*b,M+5)-x)
                assert direct==6*(1-q)*(p-x)/(M+5)
                count+=1
out=dict(status="PASS",exact_fraction_cases=count,
         method="enumerate all four A/B outcomes for each M,X,p,q and compare conditional expected fraction change exactly")
(Path(__file__).resolve().parent/"derivation-control.json").write_text(json.dumps(out,indent=2)+"\n")
print(count,"exact conditional-drift cases")

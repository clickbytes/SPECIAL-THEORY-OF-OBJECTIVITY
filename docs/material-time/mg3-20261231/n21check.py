"""Cross-check n=21 denominators and classify the observed exceptional orbit."""
from rare import read,coeffs,a,b,c,s
from itertools import permutations
import math

n=21
record=read("n21.txt")[n]
assert record['total']==sum(v for k,v in record.items() if isinstance(k,int))
assert record['words']==math.factorial(n)//math.factorial(7)**3
assert record['total']==record['words']*sum(math.comb(7,k)**3 for k in range(8))
entry=[x.split() for x in open("n21.txt") if x.startswith("orbit")]
assert len(entry)==1
w=entry[0][-3:]
assert all(sorted(x)==list("012") for x in zip(*w))
assert all(sorted(x)==list("0"*7+"1"*7+"2"*7) for x in w)
images=set()
for k in range(n):
    rows=[x[k:]+x[:k] for x in w]
    for order in permutations(rows):
        images.add(order)
        images.add(tuple(x[::-1] for x in order))
assert len(images)==int(entry[0][2])==record[4]
print('orbit size',len(images),'labelled total',record['total'])
for j in range(1,5):
    q=[coeffs(x,j) for x in w]
    dif=[s.factor(t-q[0]) for t in q[1:]]
    print(j,dif)
    print('fixed', [t.subs({a:100,b:25,c:4}) for t in dif])
    assert (len({x.subs({a:100,b:25,c:4}) for x in q})>1)==(j==4)

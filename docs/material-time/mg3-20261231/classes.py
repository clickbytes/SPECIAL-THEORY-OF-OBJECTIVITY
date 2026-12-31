"""Post hoc scope check of all five length-18 late classes, not all cells."""
from rare import a,b,c,z,expand,s
from itertools import permutations
from pathlib import Path
witnesses=[x.split()[-3:] for x in Path("collision.txt").read_text().splitlines() if x.startswith('orbit 4 ')]
assert len(witnesses)==5
for i,w in enumerate(witnesses,1):
    p,q,r=[expand(x) for x in w]
    if i==1:
        reference=s.expand(q-p)
    if i<=3:
        assert p==r
        match=[v for v in permutations([a,b,c]) if not s.expand(q-p-reference.xreplace(dict(zip((a,b,c),v))))]
        print(i,match)
        assert match
    else:
        f,g=[(t.coeff(z,4)-p.coeff(z,4)).subs(c,1) for t in (q,r)]
        for u,w in [(a,b),(b,a)]:
            resultant=s.factor(s.resultant(f,g,w))
            print(i,u,resultant)
            assert s.solve(resultant,u) and [x for x in s.solve(resultant,u) if x>0]==[1]

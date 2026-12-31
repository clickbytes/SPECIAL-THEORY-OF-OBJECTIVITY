"""MG III R03H. Exact rational classification and high-precision wave tests."""
import itertools as it
import json
from collections import Counter
import sympy as s
import mpmath as mp
mp.mp.dps = 60
N=6
I=s.eye(3)
v=s.Matrix([1,2,3])
O=I-2*v*v.T/v.dot(v)
assert O.T*O==I


def triads(eig):
    t=[s.diag(*(eig[i:]+eig[:i])) for i in range(3)]
    return t+[O*r*O.T for r in t]


R=triads([1,s.Rational(1,4),s.Rational(1,25)])
rho=s.Rational(43,100)
L=s.zeros(N)
for i in range(N):
    L[i,i]=2
    L[i,(i+1)%N]=L[i,(i-1)%N]=-1
J=s.ones(N)/N
G=(L+J).inv()-J
assert L*G==s.eye(N)-J
assert sum(R,s.zeros(3))/N==rho*I
assert R[0]*R[3]!=R[3]*R[0]
assert triads([1,2,6])[0]!=R[0]
assert sum(triads([1,2,6]),s.zeros(3))/N==3*I
var=s.symbols('x:9')
x=s.Matrix(3,3,var)
comm=s.linear_eq_to_matrix([val for m in R for val in (m*x-x*m)],var)[0]
assert 9-comm.rank()==1


def mat(r):
    return mp.matrix([[mp.mpf(int(y.p))/int(y.q) for y in row] for row in r.tolist()])


def block(ms):
    out=mp.zeros(3*N)
    for i,r in enumerate(ms):
        out[3*i:3*i+3,3*i:3*i+3]=r
    return out


def waves(rs,theta):
    # Displacements: twist on a single boundary edge.
    D=mp.zeros(3*N)
    for j in range(3*N):
        D[j,j]=-1
        D[j,(j+3)%(3*N)]=1 if j<3*(N-1) else mp.exp(mp.j*theta)
    A=D.H*block([mat(t.inv()) for t in rs])*D
    vals=list(mp.eighe(A,eigvals_only=True))
    assert 0<vals[0] and vals[3]>vals[2]
    # Flux: distribute the twist uniformly, then remove the mass matrix.
    B=mp.zeros(3*N)
    for j in range(3*N):
        B[j,j]=2
        B[j,(j+3)%(3*N)]=-mp.exp(mp.j*theta/N)
        B[j,(j-3)%(3*N)]=-mp.exp(-mp.j*theta/N)
    F=mp.cholesky(block([mat(t) for t in rs]))**-1
    dual=list(mp.eighe(F*B*F.H,eigvals_only=True))
    err=max(abs(y-z) for y,z in zip(vals,dual))
    assert err<mp.mpf('1e-49')
    return [mp.sqrt(y)*N/theta for y in vals[:3]],vals[3]-vals[2],err


def H(rs):
    r=s.Matrix.vstack(*rs)
    return r.T*s.kronecker_product(G,I)*r/N


def trial(order):
    rs=[R[j] for j in order]
    h=H(rs)
    p=h.charpoly()
    status='simple' if s.discriminant(p.as_expr(),p.gen)!=0 else (
            'triple' if h==s.trace(h)*I/3 else 'double')
    vals=list(mp.eigsy(mat(h),eigvals_only=True))[::-1]
    r=mp.mpf(43)/100
    slopes=[-mp.mpf(1)/24-x/(2*r*r) for x in vals]
    tests=[]
    for t in [10,100]:
        theta=mp.mpf(1)/t
        obs,gap,err=waves(rs,theta)
        normalized=[(mp.sqrt(r)*x-1)/(theta/N)**2 for x in obs]
        error=max(abs(x-y) for x,y in zip(normalized,slopes))
        tests.append(dict(t=t,observed=list(map(float,obs)),
                          normalized_error=float(error),gap=float(gap),dual_error=float(err)))
    return dict(order=''.join(map(str,order)),multiplicity=status,
                H=[str(x) for x in h],coefficients=list(map(float,slopes)),tests=tests)


def run():
    # With all six labels distinct, rotate 0 first then retain one orientation.
    words=[(0,*w) for w in it.permutations(range(1,6)) if w[0]<w[-1]]
    assert len(words)==60
    uniform=waves([I]*N,mp.mpf('0.1'))[0]
    assert max(abs(u-120*mp.sin(mp.mpf(1)/120)) for u in uniform)<mp.mpf('1e-49')
    changed=[R[0]+s.diag(s.Rational(1,100),0,0),*R[1:]]
    target=sum(changed,s.zeros(3))/N
    assert target==rho*I+s.diag(s.Rational(1,600),0,0)
    obs,_,_=waves(changed,mp.mpf('0.001'))
    assert max(abs(x-1/mp.sqrt(y)) for x,y in zip(obs,mp.eigsy(mat(target),eigvals_only=True)[::-1]))<1e-6
    items=[trial(w) for w in words]
    summary=dict(commutant=9-comm.rank(),classes=len(items),
                 pattern=Counter(t['multiplicity'] for t in items),
                 matched=sum(t['tests'][1]['normalized_error']<t['tests'][0]['normalized_error'] for t in items),
                 perturbation=list(map(float,obs)),
                 max_error=[max(t['tests'][j]['normalized_error'] for t in items) for j in (0,1)],
                 min_gap=min(d['gap'] for t in items for d in t['tests']),
                 max_dual_error=max(d['dual_error'] for t in items for d in t['tests']))
    print(json.dumps(dict(summary=summary,items=items),separators=(',',':')))


if __name__=="__main__":
    run()

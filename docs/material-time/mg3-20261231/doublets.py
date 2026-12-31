"""MG III R03I. Resolve the residual doublets without assigning handedness."""
from mixed import G, I, N, R, H, s, mp, rho, waves
import json

# L'(0) = i A.
A=s.zeros(N)
for i in range(N):
    A[i,(i+1)%N]=-1
    A[i,(i-1)%N]=1


def derivative(rs):
    x=s.Matrix.vstack(*rs)
    return -x.T*s.kronecker_product(G*A*G,I)*x/N


def decimal(x):
    return mp.mpf(int(x.p))/int(x.q)


def trial(rs,order):
    h=H(rs)
    b=derivative(rs)
    assert b.T==-b and H(rs[::-1])==h and derivative(rs[::-1])==-b
    # For any simple branch choose a real eigenvector, giving x^T B x=0.
    p=h.charpoly()
    f=s.Poly(p.as_expr(),p.gen)
    g=s.gcd(f,f.diff())
    if g.degree()==0:
        return None
    assert g.degree()==1
    double=-g.nth(0)/g.nth(1)
    single=s.trace(h)-2*double
    proj=(h-single*I)/(double-single)
    assert proj**2==proj and proj.T==proj and s.trace(proj)==2
    assert h*proj==double*proj
    kappa2=-s.trace((proj*b*proj)**2)/2
    assert kappa2>=0
    reference=mp.sqrt(decimal(kappa2))/decimal(rho)**2
    start=0 if double>single else 1
    values=[]
    for denominator in (10,100,1000):
        theta=mp.mpf(1)/denominator
        speed,_,_=waves(rs,theta)
        gap=speed[start+1]-speed[start]
        other=speed[2]-speed[1] if start==0 else speed[1]-speed[0]
        v=gap*mp.sqrt(decimal(rho))/(theta/N)**3
        values.append(dict(denominator=denominator,scaled=float(v),error=float(abs(v-reference)),
                           pair_gap=float(gap),other_gap=float(other)))
    return dict(order=order,first=start,kappa2=str(kappa2),reference=float(reference),values=values)


def run():
    data=json.load(open('mixed.json'))['items']
    tested=[]
    for row in data:
        order=row['order']
        item=trial([R[int(i)] for i in order],order)
        assert bool(item)==(row['multiplicity']=='double')
        if item:
            tested.append(item)
    print(json.dumps(dict(positive=sum(i['reference']>0 for i in tested),
             passed=sum(i['values'][-1]['error']<1e-5 for i in tested),
             max_error=[max(i['values'][j]['error'] for i in tested) for j in range(3)],
             records=tested),separators=(',',':')))


if __name__=='__main__':
    run()

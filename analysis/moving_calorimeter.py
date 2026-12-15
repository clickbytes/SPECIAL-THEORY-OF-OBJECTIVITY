"""OBJECTIVITY | Flying cup, finite-time trace and exchange tests.

Python 3.10+ standard library. Run python moving_calorimeter.py
The kinematic calculations use energy units for momentum (p*c).
All checks are consistency tests of specified mathematical models.
No experimental data are fit and no biological process is simulated.
"""
from decimal import Decimal as D, getcontext
from fractions import Fraction as F
import unittest

getcontext().prec = 80
C = D(299792458)
M = D('0.250')    # initial rest mass of the ideal receiver, kg
R = M*C*C
Q = D(83680)      # net increase of rest energy, J
BETA = D('0.999999')
SPEEDS = [D(x) for x in ('0','0.001','0.5','0.8','0.99','0.999999','0.999999999999')]


def gamma(b):
    return 1 / ((1-b)*(1+b)).sqrt()


def transfers(b, r=R, q=Q):
    """Return pairs of (delta E, c delta p) in the chosen laboratory frame."""
    g = gamma(b)
    e = g*r
    d = q*(2*r+q)
    fixed_p = d / ((e*e+d).sqrt()+e)
    # A photon traveling against the receiver decreases its momentum.
    incoming = (q + q*q/(2*r)) / (g*(1+b))
    following = (q + q*q/(2*r)) * (g*(1+b))
    return dict(fixed_v=(g*q, g*b*q), fixed_p=(fixed_p,D(0)),
                incoming=(incoming,-incoming), following=(following,following))


class Checks(unittest.TestCase):
    def close(self,x,y,rtol='1e-49'):
        self.assertLessEqual(abs(x-y),D(rtol)*max(D(1),abs(x),abs(y)))

    def test_mass_shell_and_heat(self):
        for b in SPEEDS:
            g = gamma(b)
            for name,(de,dp_c) in transfers(b).items():
                with self.subTest(b=b,protocol=name):
                    e = g*R+de
                    pc = b*g*R+dp_c
                    self.close(((e-pc)*(e+pc)).sqrt()-R,Q)
                    self.assertLess(abs(pc),e)
                    if name=='fixed_v':
                        self.close(pc/e,b)
                    if name=='fixed_p' and b:
                        self.assertLess(pc/e,b)
                        self.assertLess(de,Q)

    def test_onboard_exchange(self):
        for b in SPEEDS:
            g=gamma(b)
            donor=R*2
            de,dpc=transfers(b)['fixed_v']
            self.close(g*(donor-Q)+g*R+de,g*(donor+R))
            self.close(b*g*(donor-Q)+b*g*R+dpc,b*g*(donor+R))
            self.close(de-b*dpc,Q/g)   # moving along v: energy minus v delta p
            self.close(g*(de-b*dpc),Q)

    def test_simultaneous_opposite_photons(self):
        # Pulses meet at one event. Equal in the receiver frame: no recoil.
        for b in SPEEDS:
            g=gamma(b)
            plus=g*(1+b)*Q/2
            minus=g*(1-b)*Q/2
            self.close(plus+minus,g*Q)
            self.close(plus-minus,g*b*Q)
            # Equal in the lab: same total momentum of receiver before and after.
            de,_=transfers(b)['fixed_p']
            self.close((g*R+de)**2-(b*g*R)**2,(R+Q)**2)

    def test_rate_derivative(self):
        for b in SPEEDS:
            g=gamma(b)
            pc=b*g*R
            step=R*D('1e-18')
            def energy(r):
                return (pc*pc+r*r).sqrt()
            rate=(energy(R+step)-energy(R-step))/(2*step)
            self.close(rate,1/g,'1e-34')
            self.close(b*b+1/g**2,D(1))

    def test_exchange_network(self):
        # Edges (0,1),(1,2). Reservoir 3 is isolated and unconstrained.
        for b in SPEEDS[1:]:
            g=gamma(b)
            for shares in [(0,0,0,1),(0,1,1,0),(1,1,1,0),(0,0,1,1)]:
                rates=[s+(1-s)/g for s in shares]
                residuals=[Q*(rates[i]-rates[j]) for i,j in [(0,1),(1,2)]]
                self.assertEqual(all(d==0 for d in residuals),len(set(shares[:3]))==1)
                # If the amount exchanged can vary, unequal rates are consistent.
                self.close(rates[0]*Q,rates[1]*(Q*rates[0]/rates[1]))

    def test_two_free_packets_trace_in_boosted_frame(self):
        # Two opposite freely moving equal-energy massive packets (or two photons
        # at u=1). Units c=1. Each has energy 1 in the original frame.
        for b in SPEEDS:
            for u in map(D,('0','0.1','0.6','0.99','1')):
                g=gamma(b)
                es=[g*(1+b*v) for v in (u,-u)]
                ps=[g*(v+b) for v in (u,-u)]
                vs=[p/e for p,e in zip(ps,es)]
                # Stress integral of each free packet is p*v.
                minus_trace=sum(e-p*v for e,p,v in zip(es,ps,vs))
                dG=sum((v-b)*p for p,v in zip(ps,vs))
                self.close(minus_trace+dG,D(2)/g)
                if u==1:
                    self.close(minus_trace,D(0))

    def test_compact_nonstationary_tensor(self):
        # Exact polynomial check in 1+1 dimensions, c=1, |x|<=1.
        # T00=1+a*f'' cos(t), T01=a*f' sin(t), T11=-a*f cos(t)
        # f=(1-x^2)^3; exterior zero. Conservation follows by differentiation.
        f=[F(x) for x in [1,0,-3,0,3,0,-1]]
        a=F(1,100)
        def diff(p):
            return [i*y for i,y in enumerate(p)][1:]
        def integrate(p):
            return sum(2*y/(i+1) for i,y in enumerate(p) if i%2==0)
        fp=diff(f)
        self.assertEqual(sum(f),0)
        self.assertEqual(sum(fp),0)
        self.assertEqual(integrate(diff(fp)),0)
        self.assertEqual(integrate(f),F(32,35))
        # Compare amplitudes of dG/dt and integrated stress.
        self.assertEqual(a*integrate([F(0)]+fp),-a*integrate(f))
        self.assertEqual(a*integrate(f)/2,F(4,875))
        # Simpler analytic bounds: |f''|<=6, |f'|<=6, |f|<=1
        self.assertGreater(1-6*a,2*6*a+a)

    def test_virial_endpoint_bound(self):
        self.close(2*D('0.1')/C/D(100),D('6.67128190396304099e-12'),'1e-28')


    def test_negative_integrated_trace_in_3d(self):
        # C^1 compact stress tensor, a kinematic model without material law.
        # Radial polynomials represented by dicts {degree: coefficient}.
        from math import comb
        def g(n):
            return {2*k:F((-1)**k*comb(n,k)) for k in range(n+1)}
        def mean(poly):
            return sum(3*a/(k+3) for k,a in poly.items())
        f=g(4)
        lap={k-2:k*(k+1)*a for k,a in f.items() if k>=2}
        self.assertEqual(lap,{0:-24,2:120,4:-168,6:72})
        self.assertEqual(mean(lap),0)
        self.assertEqual(mean(f),F(128,1155))
        self.assertEqual(mean(g(2)),F(8,35))
        w=1000
        self.assertGreater(F(1,50)-F(16,w)-F(48,w*w),0)
        rho=F(3,2)*mean(f)+F(1,50)*mean(g(2))
        self.assertLess(rho-3*mean(f),0)
        self.assertGreater(rho+3*mean(f),0)
        # Exact identity for G'(t), ignoring a common cosine factor.
        self.assertEqual(sum(3*k*a/(k+3) for k,a in f.items()),-3*mean(f))

    def test_exact_finite_network(self):
        # Labels have energies calibrated at rest. No unobserved channels.
        for beta in SPEEDS:
            pc=R*beta*gamma(beta)
            def h(u):
                return (u*u+pc*pc).sqrt()
            for b in [(D(0),D(0),D(0)),(D('.5'),D(0),D(1)),(D(1),D(1),D(0))]:
                for s in [(-1,1,0),(0,-1,1),(-2,1,1)]:
                    delta=Q*sum(a*y for a,y in zip(s,b))
                    residue=h(R-delta)+delta-h(R)
                    self.close(residue,delta*(1-(2*R-delta)/(h(R-delta)+h(R))))
                    self.assertEqual(abs(residue)<D('1e-30'),not beta or not delta)
            # If resting-energy labels may trade at a non-1:1 ratio
            # then b_donor=0,b_receiver=1 can conserve H exactly.
            gain=h(R)-h(R-Q)
            self.close(h(R-Q)+gain,h(R))
            if beta:
                self.assertLess(gain,Q)

    def test_photons_saturate_bound(self):
        # Natural units. Two null packets emerge from the same origin at t=0.
        for beta in SPEEDS:
            g=gamma(beta)
            for t in (D(1),D(5)):
                e1,e2=g*(1+beta),g*(1-beta)
                x1,x2=t,-t
                x=(e1*x1+e2*x2)/(e1+e2)
                radius=((e1*(x1-x)**2+e2*(x2-x)**2)/(e1+e2)).sqrt()
                virial=(x1-x)*e1-(x2-x)*e2
                self.close(radius,t/g)
                self.close(virial,2*radius)

    def test_rates_vs_heat(self):
        # Equal heat per event and population ratio. Different relaxation.
        for k in (F(1,2),F(2),F(707)):
            forward,reverse=k*2,k*3
            self.assertEqual(forward/reverse,F(2,3))
            self.assertEqual(1/(forward+reverse),F(1,5)/k)
        shares=(D('0.5'),D('0.5'))
        ratios=[(s+(1-s)/gamma(BETA)) for s in shares]
        self.assertEqual(ratios[0]/ratios[1],1)
        self.assertNotEqual(ratios[0],1/gamma(BETA))

    def test_annual_amplitude(self):
        lon,lat,amp=annual()
        self.assertTrue(171<lon<172 and -12<lat<-10)
        self.assertTrue(1.19e-7<amp<1.22e-7)
        self.assertTrue(3.38e6<amp*NU<3.47e6)


NU=28412764347320.26
def annual():
    """Assume CMB rest frame, circular orbit. No fit to raw data."""
    from math import radians,degrees,cos,sin,atan2,asin
    l,b,eps=map(radians,(264.021,48.253,23.4392911))
    v=(cos(l)*cos(b),sin(l)*cos(b),sin(b))
    # Galactic to ICRS, then mean ecliptic J2000 to the quoted precision.
    rotation=((-0.0548755604,0.4941094279,-0.8676661490),
              (-0.8734370902,-0.4448296300,-0.1980763734),
              (-0.4838350155,0.7469822445,0.4559837762))
    x,y,z=[sum(i*j for i,j in zip(row,v)) for row in rotation]
    lat=asin(z*cos(eps)-y*sin(eps))
    lon=atan2(y*cos(eps)+z*sin(eps),x)
    amp=369.82*29.78*cos(lat)/299792.458**2
    return degrees(lon),degrees(lat),amp


if __name__=='__main__':
    print("beta =",BETA," gamma =",gamma(BETA).quantize(D('1e-10')))
    print("rest increment [ng] =",format(Q/C**2*D('1e12'),'.12f'))
    for mode,(dE,cdp) in transfers(BETA).items():
        print(f'{mode:11} dE={dE:20.9f} J   dp={cdp/C:20.12g} kg m/s   dK={dE-Q:20.9f} J')
    lon,lat,amp=annual()
    print(f'Ecliptic (deg) = {lon:.4f}, {lat:.4f}, annual amplitude = {amp:.6g}, SF6 = {amp*NU:.2f} Hz')
    print("Run status follows",flush=True)
    unittest.main(verbosity=2)

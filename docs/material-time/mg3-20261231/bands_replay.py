"""MG III R03C follow-up. Independent checks on every band of three cells.

Requires Python 3 and mpmath. Stiffness is 1,4,25, inertia is 1.
The determinant identity uses the untwisted cycle. The eigenvalues come
from the twisted Hermitian matrix, constructed by direct bond assembly.
"""
from math import prod

from mpmath import mp

WORDS = (("001122", "122001", "210210"),
         ("001120212", "220012101", "112201020"),
         ("001120210212001122", "212001122001120210", "120212001120212001"))
PHASES = ("0.1", "1")


def twisted(stiffness, phase):
    n = len(stiffness)
    a = mp.matrix(n)
    for i, g in enumerate(stiffness):
        j = (i + 1) % n
        link = mp.exp(mp.j*phase) if j == 0 else mp.mpf(1)
        a[i,i] += g
        a[j,j] += g
        a[i,j] -= g*link
        a[j,i] -= g*link.conjugate()
    return a


def determinant_trace(ring, stiffness, lam):
    n = len(stiffness)
    return 2 + mp.det(ring - mp.eye(n)*lam)/prod(stiffness)


def direct_trace(stiffness, lam):
    # Unscaled physical stiffness and squared frequency.
    period = mp.eye(2)
    for g in stiffness:
        period = mp.matrix([[1-lam/g, mp.mpf(1)/g], [-lam, 1]]) * period
    return period[0,0] + period[1,1]


def verify():
    mp.dps = 110
    tol = mp.mpf("1e-65")
    count = 0
    for words in WORDS:
        for phase in map(mp.mpf, PHASES):
            maxima = [mp.mpf(0)]*3
            spectra = []
            for word in words:
                g = [(1,4,25)[int(x)] for x in word]
                ring = twisted(g, mp.mpf(0))
                h = twisted(g, phase)
                eigenvalues, vecs = mp.eighe(h)
                if min(eigenvalues) <= 0:
                    raise ArithmeticError("lost positivity")
                spectra.append(eigenvalues)
                for i, lam in enumerate(eigenvalues):
                    count += 1
                    target = 2*mp.cos(phase)
                    v = vecs[:,i]
                    errors = (abs(determinant_trace(ring,g,lam)-target),
                              abs(direct_trace(g,lam)-target),
                              mp.norm(h*v-lam*v)/mp.norm(v))
                    maxima = [max(u,w) for u,w in zip(maxima,errors)]
            if max(maxima) >= tol:
                raise ArithmeticError(maxima)
            print("n",len(words[0]),"phase",mp.nstr(phase,3),
                  "max(det,trace,mode)",*(mp.nstr(x,5) for x in maxima))
            for j in (1,2):
                differences = [abs(a-b) for a,b in zip(spectra[j], spectra[0])]
                print("row",j,"vs 0 abs shifts in squared frequency",
                      *(mp.nstr(x,9) for x in differences))
            if len(words[0]) == 18:
                signed = spectra[2][0]-spectra[0][0]
                print("low C-A signed squared shift",mp.nstr(signed,18),
                      "relative speed",mp.nstr(mp.sqrt(spectra[2][0]/spectra[0][0])-1,18))
    if count != 198:
        raise ArithmeticError(count)
    print("PASS",count,"bands, 110 decimal digits, absolute tolerance",mp.nstr(tol,3))


if __name__ == "__main__":
    verify()

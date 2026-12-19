"""Original NumPy/SciPy FP64 recurrence with prefix reuse only."""
import numpy as np
from scipy.linalg import eigh_tridiagonal
from bench import gs

class Probe:
    def __init__(self,L,u,z):
        z=z-u*np.dot(u,z);self.w2=float(np.dot(z,z));self.q=z/np.sqrt(self.w2)
        self.old=np.zeros_like(z);self.last=0.;self.alpha=[];self.beta=[]
        self.u=u;self.L=L;self.stopped=False;self.done=0
    def advance(self,order):
        if self.stopped:return
        for j in range(self.done,order):
            v=self.L@self.q-self.last*self.old
            alpha=float(np.dot(self.q,v));v-=alpha*self.q
            v-=self.u*np.dot(self.u,v)
            beta=float(np.linalg.norm(v));self.alpha.append(alpha);self.beta.append(beta)
            self.done=j+1
            if beta<1e-14:
                self.stopped=True;break
            self.old,self.q=self.q,v/beta;self.last=beta
    def extract(self,order):
        m=min(order,len(self.alpha))
        vals,vec=eigh_tridiagonal(self.alpha[:m],self.beta[:m-1])
        assert vals.min()>=-1e-9
        vals=np.maximum(vals,0.);weights=(vec[0,:]**2)*self.w2/len(self.u)
        decay=np.exp(-gs.T[:,None]*vals)
        return np.array([1/len(self.u)+decay@weights,decay@(weights*vals)])

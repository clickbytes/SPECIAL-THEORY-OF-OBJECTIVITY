"""Audit 3x2 motifs, exact cycle-law solution in directed bond currents."""
import sympy as sp

def flux_tensors(channel, memory):
    # Unknown vector of 12 periodic directed currents.
    def edge(x, y, d):
        return 2*((x%3)+3*(y%2))+d
    def coeff(x, y):
        return [1,4,25][(x+channel+memory*(y%2)*[0,1,-1][channel])%3]
    J=sp.eye(12)
    def flow(x,y,d):
        return J.row(edge(x,y,d))
    def drop(x,y,d):
        return flow(x,y,d)/coeff(x,y)
    nodes=[(x,y) for y in range(2) for x in range(3)]
    rows=[]
    for x,y in nodes[:-1]:
        rows.append(flow(x,y,0)+flow(x,y,1)-flow(x-1,y,0)-flow(x,y-1,1))
        rows.append(drop(x,y,0)+drop(x+1,y,1)-drop(x,y+1,0)-drop(x,y,1))
    rows.append(drop(0,0,0)+drop(1,0,0)+drop(2,0,0))
    rows.append(drop(0,0,1)+drop(0,1,1))
    lhs=sp.Matrix.vstack(*rows)
    rhs=sp.zeros(12,2)
    rhs[-2,0]=3
    rhs[-1,1]=2
    currents=lhs.inv()*rhs
    assert lhs*currents==rhs
    tensor=sp.Matrix.vstack(*[sum([currents.row(edge(x,y,d)) for x,y in nodes],sp.zeros(1,2))/6 for d in (0,1)])
    assert tensor==tensor.T
    return tensor

for memory in (0,1):
    tensors=[flux_tensors(i,memory) for i in range(3)]
    scale=sum(t.trace() for t in tensors)/6
    D=max((t-u).norm() for t in tensors for u in tensors)/scale
    A=max((t-sp.eye(2)*t.trace()/2).norm() for t in tensors)/scale
    print(memory,tensors,"D",D,float(D),"A",A,float(A))

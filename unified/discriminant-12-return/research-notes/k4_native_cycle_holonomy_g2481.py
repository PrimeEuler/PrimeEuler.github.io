import numpy as np
import networkx as nx
from fractions import Fraction as F
for L in range(3,101):
    g=nx.Graph()
    for K in (L,L+2):
        g.add_nodes_from((K,i) for i in range(K+1))
        g.add_edges_from(((K,i),(K,i+2)) for i in range(K-1))
    g.add_edges_from([((L,1),(L+2,0)),((L,L-1),(L+2,L+2))])
    assert len(nx.cycle_basis(g))==int(L%2==0)
    if L%2==0:
        # Embed in (A,m), A=(K+2)/4, m=-K/4+i/2.
        p=[(L,i) for i in range(1,L,2)]+[(L+2,i) for i in range(L+2,-1,-2)]
        q=[(F(K+2,4),-F(K,4)+F(i,2)) for K,i in p]
        area=abs(sum(a*d-b*c for (a,b),(c,d) in zip(q,q[1:]+q[:1])))/2
        assert area==F(L,4)
# SU2 connection on a cycle; all but one link identity in tree gauge.
rng=np.random.default_rng(2481)
def su2():
    a,b,c,d=rng.normal(size=4); z=np.sqrt(a*a+b*b+c*c+d*d)
    return np.array([[a+1j*b,c+1j*d],[-c+1j*d,a-1j*b]])/z
for L in (4,6,8,16,32):
    r=L+2
    U=[su2() for _ in range(r)]; G=[su2() for _ in range(r)]
    def loop(U):
        W=np.eye(2,dtype=complex)
        for u in U: W=u@W
        return W
    W=loop(U); V=[G[(i+1)%r]@U[i]@G[i].conj().T for i in range(r)]
    assert np.allclose(loop(V),G[0]@W@G[0].conj().T)
    assert np.allclose(np.trace(loop(V)),np.trace(W))
    assert np.allclose(W.conj().T@W,np.eye(2))
print('PASS: 98 graphs, 49 exact areas, 15 SU2 controls')

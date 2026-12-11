import sympy as s
import numpy as np
from math import sqrt
# native cycle for even L; phases from physical axial rotation cancel
phi,ap,am=s.symbols('phi ap am',real=True)
for L in range(4,102,2):
    r=L+2
    assert s.expand((L-2)*phi/2-(L+2)*phi/2+ap-am)==ap-am-2*phi
    assert s.expand((L-2)*phi/2-(L+2)*phi/2+phi-(-phi))==0
# reflection-odd reference: phase difference twice independent boundary phase
# compare first flux-sensitive trace moment for small native cycles
for L in (4,6,8,10,12):
    low=list(range(1,L,2)); high=list(range(L+2,-1,-2))
    weights=[sqrt((L-i)*(i+2)/4) for i in low[:-1]]+[sqrt((L+1)/4)]+[sqrt((L+2-i)*(i+2)/4) for i in high[1:]]+[sqrt((L+1)/4)]
    r=len(weights); assert r==L+2
    # normalize to avoid large powers
    weights=np.array(weights)/max(weights)
    def H(angle):
        A=np.zeros((r,r),complex)
        for i,w in enumerate(weights):
            j=(i+1)%r; A[j,i]=w*np.exp(1j*angle*(i==r-1)); A[i,j]=A[j,i].conjugate()
        return A
    for a in (0.2,1.,np.pi):
        for k in range(1,r):
            assert abs(np.trace(np.linalg.matrix_power(H(a),k))-np.trace(np.linalg.matrix_power(H(0),k)))<1e-7
        delta=(np.trace(np.linalg.matrix_power(H(a),r))-np.trace(np.linalg.matrix_power(H(0),r))).real
        expected=2*r*np.prod(weights)*(np.cos(a)-1)
        assert abs(delta-expected)<1e-7
print('PASS: 49 even shells, 98 exact phase identities; 5 cycles, 15 flux comparisons through first sensitive moment')

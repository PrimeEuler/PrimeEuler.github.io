import numpy as np
from scipy.integrate import quad
from math import sqrt,log,pi
alpha=sqrt(2)+sqrt(3); L=log((alpha+1)/(alpha-1)); omega=pi/L
q=lambda s:(alpha+1)*np.exp(-s)-alpha
p=lambda s:sqrt(max(0.,1-q(s)**2))
def coeff(f,k,parity):
    if (1+parity*(-1)**k)==0:return 0j
    return (quad(lambda s:f(s)*np.cos(k*omega*s),0,L,epsabs=1e-12)[0]-1j*quad(lambda s:f(s)*np.sin(k*omega*s),0,L,epsabs=1e-12)[0])/L
print('alpha,L,omega',alpha,L,omega)
for k in range(9):
    c=coeff(q,k,-1); d=coeff(p,k,-1)
    if k%2:
        exact=2*alpha/(L*(1+1j*k*omega))-2*alpha/(L*1j*k*omega) # check integral: endpoint q changes sign, exponential integral =2alpha/(1+iw), constant integral=2alpha/(iw)
        assert abs(c-exact)<1e-11
    print(k,abs(c),abs(d),abs(coeff(lambda s:q(s)**2,k,1)),abs(coeff(lambda s:q(s)*p(s),k,1)))
# half-period inversion, branch reflection p->-p with q fixed; check time reflection fails
print('midpoint q',q(L/2),'q²',coeff(lambda s:q(s)**2,0,1),'qp',coeff(lambda s:q(s)*p(s),0,1))
# geometric V4 signs; character table
r=[1,5,7,11]; H=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])
assert np.array_equal(H@H.T,4*np.eye(4))
for i,a in enumerate(r):
 for j,b in enumerate(r):assert np.array_equal(H[i]*H[j],H[r.index(a*b%12)])
print('PASS')

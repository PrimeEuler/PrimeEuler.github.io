"""Volterra finite-separation bounds, constant and varying matrix controls."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import norm
from math import cosh,sqrt
rng=np.random.default_rng(2766)
def sym():
    a=rng.normal(size=(3,3));return (a+a.T)/2
max_rat=[0.,0.]
for it in range(16):
    T0=sym()
    T1=sym() if it%2 else np.zeros((3,3))
    for L in (.4,.2,.1,.05):
        omega=L*norm(T1,2); M=norm(T0,2)+omega
        for opt in (False,True):
            I=np.eye(3)
            z0=np.stack((0*I,I) if opt else (I,0*I)).ravel()
            def rhs(t,z):
                J,V=z.reshape(2,3,3)
                return np.stack((V,-(T0+t*T1)@J)).ravel()
            j=solve_ivp(rhs,(0,L),z0,rtol=2.3e-14,atol=1e-15).y[:9,-1].reshape(3,3)
            estimate=6*(L*I-j)/L**3 if opt else 2*(I-j)/L**2
            bound=omega+M*M*L*L*cosh(sqrt(M)*L)/(20 if opt else 12)
            err=norm(estimate-T0,2)
            assert err<=bound+1e-10
            max_rat[opt]=max(max_rat[opt],err/bound)
print('128 numerical Jacobi controls (64 timelike, 64 optical): PASS')
print('largest error/bound timelike / optical:',max_rat)
print('analytic bound: omega(L)+M^2 L^2 cosh(sqrt(M)L)/12 timelike, /20 optical')

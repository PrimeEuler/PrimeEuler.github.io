"""Static 1D Fermi-quadratic control: supported vs initially resting free mirror."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.special import hyp2f1
def model(e,L):
    a=e*L*L
    def light(X):return X*hyp2f1(.5,.5,1.5,-a*X*X)
    supp=light(1.)
    def ode(t,z):
        X,V=z
        return V,-a*X+2*a*X*V*V/(1+a*X*X)
    sol=solve_ivp(ode,(0,1.5),[1,0],rtol=2.3e-14,atol=1e-15,dense_output=True)
    free=brentq(lambda u:u-light(sol.sol(u)[0]),0,1.5,xtol=5e-15)
    # Round-trip times 2 L*supp/free; use dimensionless form for subtraction.
    return 6*(1-supp)/L**2,1.5*(1-free)/L**2
for e in (-2.,0.,3.):
    prior=None
    for L in (.1,.05,.025,.0125):
        a,b=model(e,L);err=max(abs(a-e),abs(b-e))
        print('e',e,'L',L,'supported',format(a,'.10f'),'free',format(b,'.10f'),'maxerr',format(err,'.6g'))
        if e and prior is not None:assert err<.27*prior
        prior=err
    assert err<.004
print('both calibrated coefficients converge; numerical toy control only')

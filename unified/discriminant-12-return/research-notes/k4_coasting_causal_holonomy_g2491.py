import numpy as np
from scipy.linalg import expm
from math import sinh, log, exp
Kx=np.array([[0.,1,0],[1,0,0],[0,0,0]])
Ky=np.array([[0.,0,1],[0,0,0],[1,0,0]])
eta=np.diag([-1.,1.,1.])
err=0.; count=0
for B in (.1,.25,.5,1.,2.,3.,4.):
    zmax=sinh(B/4)**4
    for f in np.linspace(.01,.99,99):
        a=B*f; b=B-a
        P=expm(-b*Ky)@expm(-a*Kx)
        Q=expm(-a*Kx)@expm(-b*Ky)
        W=np.linalg.solve(Q,P)
        z=sinh(a/2)**2*sinh(b/2)**2
        expected=(2-4*z)**2-1
        err=max(err,abs(np.trace(W)-expected))
        assert np.isclose(np.trace(W),expected,atol=1e-8)
        assert np.allclose(W.T@eta@W,eta,atol=1e-8)
        assert z<=zmax+1e-14
        assert abs(log(exp(a)*exp(b))-B)<1e-12
        count+=1
    print('budget',B,'max deficit',2*zmax)
# collinear transport null, arbitrary split
for a,b in ((.25,.5),(1.,2.),(.1,3.)):
    assert np.allclose(expm(-b*Kx)@expm(-a*Kx),expm(-a*Kx)@expm(-b*Kx))
print('PASS',count,'causal path pairs; max trace residual',err)

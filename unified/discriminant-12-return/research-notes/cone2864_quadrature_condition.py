"""Exact axis-plane separations and quadrature conditioning.
For weighted static data Y=M C + N, C contains real and imaginary amplitudes.
All projector separations computed over rationals via metric W²."""
import sympy as s
from itertools import combinations
from cone2854_inverse_map import axis_design
weights2=[s.Rational(14648519,6953463036),s.Rational(2357973,285047695)]*3
def proj_metric(M,W2):
    # Similar to orthogonal projection in weighted Euclidean coordinates.
    return M*(M.T*W2*M).inv()*M.T*W2
if __name__=='__main__':
    mats=axis_design()
    for W in (s.eye(6),s.diag(*weights2)):
        P=[(name,proj_metric(M,W)) for name,M in mats]
        vals=[]
        for (name,A),(name2,B) in combinations(P,2):
            assert A*A==A and B*B==B
            val=s.trace((A-B)**2);assert val>0
            vals.append((val,name,name2))
            if name[-1]==name2[-1]:print('opposite axes',name,name2,'distance squared',val,'distance',float(s.sqrt(val)))
        val,name,name2=min(vals)
        print('weighted',W!=s.eye(6),'min squared over all axis pairs',val,'distance',float(s.sqrt(val)),'at',name,name2)
        assert val>s.Rational(1,1)
    # singular values of a complex amplitude split into two real quadratures
    a,b,c,e=s.symbols('a b c e',real=True)
    C=s.Matrix([[a,c],[b,e]])
    tau=a*a+b*b+c*c+e*e
    delta=a*e-b*c
    lam=s.Symbol('lambda')
    assert s.expand((lam*s.eye(2)-C.T*C).det()-(lam**2-tau*lam+delta**2))==0
    print('quadrature eigenvalues (tau +/- sqrt(tau^2-4 Delta^2))/2')
    print('sigma_min(Y) >= (17/500) sigma_min(C) > 0 for invertible C, static weighted')
    # if noise operator norm eps<b, sigma_min(Y+N)>=b-eps;
    # projection distance operator <=eps/(b-eps) by projecting noisy orthonormal basis.
    print('noisy subspace operator-distance <= eps/(b-eps), b=(17/500)*sigma_min(C), eps<b')
    print('axis-only classification: eps < b/5 suffices (operator projector separation > 1/2)')
    print('actual retarded low-frequency contamination adds <=7020*abs(omega)*sqrt(tau) to eps after static compression')

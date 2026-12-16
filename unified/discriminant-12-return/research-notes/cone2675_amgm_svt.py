"""AM-GM midpoint and STF wave-symbol bridge (dimensions d>=2).
Exact symbolic checks plus independent rotated numerical checks.
No change to frozen K4 equations or constitutive law.
"""
import sympy as S
import numpy as np
from scipy.linalg import expm
d=S.symbols('d',integer=True,positive=True)
a,eta,e,v,z=S.symbols('alpha eta e v z', real=True)
def coeff2(f):
    return S.simplify(S.diff(f,z,2).subs(z,0)/2)
# Compute acoustic principal coefficients from two rank-one phonon controls.
# B=F F^T-(dot phi)(dot phi)^T; trace and determinant shown explicitly.
T_trans=d+z*z*(e*e-v*v);D_trans=1-z*z*v*v
T_long=d+2*z*e+z*z*(e*e-v*v);D_long=1+2*z*e+z*z*(e*e-v*v)
for name,T,D,c in [('transverse',T_trans,D_trans,a),
                    ('longitudinal',T_long,D_long,(2-d+2*a*(d-1))/d)]:
    q=coeff2((T/d)**a*D**((1-a)/d))
    assert S.simplify(q-(c*e*e-v*v)/d)==0
    print(name,'quadratic energy coefficient',S.factor(q),'speed squared',S.factor(c),'midpoint',S.factor(c.subs(a,S.Rational(1,2))))
# Match the two quadratic shear invariants on det-fixed exp(2M).
# A/G-1=2 eps² tr(M²)/d+O(eps³), J=4 eps² tr(M²)/d²+O(eps³).
assert S.solve(S.Eq(2*a/d,4*eta/d**2),eta)==[a*d/2]
print('matched eta =',a*d/2, 'midpoint eta =',d/4)
# General frozen family from exactly the same strain controls, J computed
# using tr B² (2x2 blocks transverse; diagonal longitudinal).
Btr=S.Matrix([[1+z*z*(e*e-v*v),z*e],[z*e,1]])
for name,T,D,T2,c in [
    ('transverse',T_trans,D_trans,S.trace(Btr*Btr)+d-2,2*eta/d),
    ('longitudinal',T_long,D_long,D_long**2+d-1,(2-d)/d+4*eta*(d-1)/d**2)]:
    J=T2/T**2-1/d
    q=coeff2(D**(1/d)*(1+eta*J))
    assert S.simplify(q-(c*e*e-v*v)/d)==0
    print('frozen family',name,'speed squared',S.factor(c))
# Any differentiable symmetric homogeneous idempotent outer mean M(A,G)
# obeys partial_A M=partial_G M=1/2 at equality. Check three distinct
# finite laws + show cubic mismatch to old invariant at same eta.
q=S.symbols('q',positive=True)
means={'arithmetic':(q+1)/2,'geometric':S.sqrt(q),'harmonic':2*q/(q+1)}
for name,h in means.items():
    assert h.subs(q,1)==1 and S.diff(h,q).subs(q,1)==S.Rational(1,2)
    print('outer mean',name,'first slope',S.diff(h,q).subs(q,1),'second slope',S.diff(h,q,2).subs(q,1))
A3=(S.exp(4*z)+2*S.exp(-2*z))/3
J3=(S.exp(8*z)+2*S.exp(-4*z))/(3*A3)**2-S.Rational(1,3)
for name,h in means.items():
    # Evaluate formal composition by first expanding A3 to degree 3.
    h3=S.series(h,q,1,3).removeO().subs(q,S.series(A3,z,0,4).removeO())
    vals=[S.expand(h3).coeff(z,k) for k in (2,3)]
    assert vals==[2,S.Rational(4,3)]
    print(name,'quadratic,cubic coefficient',vals)
frozen3=S.series(1+S.Rational(3,4)*J3,z,0,4).removeO().expand()
assert [frozen3.coeff(z,k) for k in (2,3)]==[2,4]
print('frozen cubic mismatch',frozen3)
# Exact finite uniaxial (fixed-metric longitudinal) test of midpoint.
x=S.symbols('x',positive=True)
L=1/d+x/(x+d-1)
c=S.factor(L-1+2*x*S.diff(L,x)/L)
assert S.simplify(c.subs(x,1)-1/d)==0
assert S.simplify(S.limit(c,x,0,dir='+')-(1/d-1))==0
assert S.simplify(S.limit(c,x,S.oo)-1/d)==0
print('midpoint finite longitudinal c^2, x=stretch²:',c)
c3=S.factor(c.subs(d,3))
print('d=3:',c3,'roots numerator',S.solve(S.fraction(c3)[0],x))
threshold=S.sqrt((-11+3*S.sqrt(17))/4)
print('midpoint compression instability threshold stretch=',float(threshold))
# For t>=1, numerator positive, denominator-numerator positive.
assert S.Poly(S.fraction(c3)[0].subs(x,1+z),z).all_coeffs()==[2,15,9]
assert S.Poly((3*(x+2)*(2*x+1)-(2*x*x+11*x-4)).expand(),x).all_coeffs()==[4,4,10]

for xx in [S.Rational(1,100),S.Rational(1,4),1,4,9,25,100]:
    print('stretch²',xx,'c_L²',S.factor(c3.subs(x,xx)),float(c3.subs(x,xx)))
# Match entire one-parameter principal-symbol family, not only midpoint.
lambda0=2*(1-a)
cV=1-lambda0/2
cS=1-lambda0*(d-1)/d
assert S.simplify(cV-a)==0
assert S.simplify(cS-(2-d+2*a*(d-1))/d)==0
assert S.simplify(d*(cV-cS)-(d-2)*(1-cV))==0
print('whole-family match lambda =',lambda0,'gap identity (d-2)*(T-V)=d*(V-S)')
# Nonnegative quadratic scalar response does not imply nonnegative finite seat.
# d=3, alpha=0.4 (stable, lambda=1.2), choose traceless normal scalar M=diag(2r,-r,-r).
val=-S.Rational(1,5)*(S.cosh(8)-1)+2*(S.cosh(4)-1)
assert float(val)<0
print('stable-but-negative finite directional AMGM control alpha=0.4,d=3,r=4:',float(val))
# STF geometry exact for n=e_0, verify each rational sector Gram ratio
# and conditional projection family parameter, including two-side control.
lam=S.symbols('lambda',real=True)
for D in range(2,11):
    n=S.eye(D)[:,0]; N=n*n.T; P=S.eye(D)-N
    scalar=N-S.eye(D)/D
    V=n*S.eye(D)[:,1].T+S.eye(D)[:,1]*n.T
    modes=[('S',scalar,S.Rational(1,D)),('V',V,S.Rational(1,2))]
    if D>=3:
        TT=S.diag(0,1,-1,*([0]*(D-3)))
        modes.append(('TT',TT,S.Integer(1)))
    for name,M,r in modes:
        den=S.trace(M*M); ret=S.trace(P*M*M)/den
        assert S.simplify(ret-r)==0
        F=S.eye(D)-lam*N
        assert S.simplify(S.trace(F*M*M)/den-(1-lam*(1-r)))==0
        two=S.trace((P*M*P)**2)/den
        assert two==(0 if name=='V' else r)
    assert 1+(D-1)+((D-1)*D//2-1)==D*(D+1)//2-1
print('exact rational STF projection, multiplicity and negative controls: d=2..10 PASS')
# Random symmetric STF, arbitrarily oriented unit n. Verify on whole STF
# space (not just sector vectors), using polarization/Hessian formula.
rng=np.random.default_rng(2675);res=0.;numerr=0.;Ntest=0
for D in [3,4,5,8]:
    for _ in range(25):
        n=rng.normal(size=D);n/=np.linalg.norm(n); N=np.outer(n,n);P=np.eye(D)-N
        M=rng.normal(size=(D,D));M=(M+M.T)/2;M-=np.eye(D)*np.trace(M)/D
        M/=np.linalg.norm(M)
        ns=M@n; A=np.outer(n,ns)+np.outer(ns,n);A-=np.eye(D)*np.trace(A)/D
        K=M-A/2
        q=np.sum(M*K)
        res=max(res,abs(q-np.trace(P@M@M)))
        # Finite differences for actual reciprocal-pair AM–GM gap.
        h=1e-3
        gap=(expm(h*M)+expm(-h*M))/2-np.eye(D)
        fd=2*np.trace(P@gap)/h**2
        numerr=max(numerr,abs(fd-q));Ntest+=1
assert res<1e-13 and numerr<1e-6
print('rotated random tests',Ntest,'quadratic form max error',res,'finite-h AMGM gap max error',numerr)

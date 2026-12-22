"""Static 2D isotropic elastic sheet in proper radial chart, clamped circle.
First-order weak curvature, no pre-stress or self-gravity. Effective 2D Lame
coefficients and areal mass; optical mounts follow sheet through ideal links.
"""
import sympy as S
from cone2821_proper_radial_support import A,B,C,U,V,X,Y,Z,gam,xi
lam,mu,m,Rd=S.symbols('lam mu m Rd',real=True)
x=S.Matrix([X,Y]);H=S.Matrix([[A,B],[B,C]]);F=S.Matrix([U,V]);t=A+C
I=S.eye(2);r2=x.dot(x);Hd=H-t*I/2
# m=areal density*c^2, positive; mu>0 and lam+mu>0
em=gam[:2,:2].subs(Z,0)/2
def stress(e):return 2*mu*e+lam*S.trace(e)*I
def div(T):return S.Matrix([sum(S.diff(T[i,j],x[j]) for j in range(2)) for i in range(2)])
def symgrad(v):
    J=v.jacobian(x);return (J+J.T)/2
assert (div(stress(em))-(mu-lam)*t*x/3).applyfunc(S.simplify)==S.zeros(2,1)
d=m/(4*(lam+3*mu))
b=(m/2-(mu-lam)/3)/(8*(lam+2*mu))
j=m/(2*(lam+3*mu))
w=-(Rd**2-r2)*(d*Hd*x+b*t*x+j*F)
balance=(div(stress(em+symgrad(w)))-m*(H*x+F)).applyfunc(S.factor)
assert balance==S.zeros(2,1)
# all components vanish on r=Rd because factor exactly (Rd²-r²)
for z in w:assert S.rem(S.together(z).as_numer_denom()[0],Rd**2-X**2-Y**2,Rd)==0
# Elliptic energy: mu>0 and lam+mu>0 (2D), homogeneous Dirichlet removes rigid modes.
print('exact elastic equilibrium including metric prestrain, clamped boundary PASS')
print('coefficients (deviatoric, trace, uniform)',d,b,j)
print('metric prestrain stress divergence',div(stress(em)).applyfunc(S.factor))
# Independent polynomial ansatz: solve directly for six affine forcing
# coefficients of (R²-r²)*(M x+c); no substitution of derived d,b,j.
mm=S.symbols('m00 m01 m10 m11 c0 c1')
M=S.Matrix(2,2,mm[:4]);c=S.Matrix(mm[4:])
ans=(Rd**2-r2)*(M*x+c)
res=div(stress(em+symgrad(ans)))-m*(H*x+F)
equations=[z for e in res for z in S.Poly(e,X,Y).coeffs()]
sol=S.solve(equations,mm,dict=True)[0]
assert (ans.subs(sol)-w).applyfunc(S.factor)==S.zeros(2,1)
print('direct six-parameter Navier polynomial solve PASS')
# Static body-force sign/metric controls
assert w.subs({m:0,lam:mu})==S.zeros(2,1)
assert w.subs({A:0,B:0,C:0})==-(Rd**2-r2)*j*F
# generalized response parameters for uncertainty analysis
dd,bb,jj=S.symbols('d b j',real=True)
wfree=-(Rd**2-r2)*(dd*Hd*x+bb*t*x+jj*F)
xi2d=xi[:2,:].subs(Z,0)

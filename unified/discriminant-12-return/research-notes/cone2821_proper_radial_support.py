"""Spatial normal coordinates about static central clock; first-order optical time.
A specified radial-length/direction support convention, NOT elastic rigidity.
"""
import sympy as S
from cone2816_tidal_relay import tidal,f,g,D,L
A,B,C,U,V,W=S.symbols('A B C U V W',real=True)
X,Y,Z=S.symbols('X Y Z',real=True)
Xv=S.Matrix([X,Y,Z]);H=S.Matrix([[A,B,0],[B,C,0],[0,0,-A-C]])
F=S.Matrix([U,V,W]);rho2=Xv.dot(Xv);Q=Xv.dot(H*Xv)
phi=Q/2+F.dot(Xv)
# Spatial geodesic x(s)=sX+s² xi_linear+s³ xi_tidal at linear order.
xi2=Xv*F.dot(Xv)-rho2*F/2
xi3=(2*Xv*Q-rho2*H*Xv)/6
xi=xi2+xi3
J=xi.jacobian(Xv);gam=(-2*phi*S.eye(3)+J+J.T).applyfunc(S.simplify)
# Radial lengths and directions: g_ij X^j = X_i (linearized Gauss lemma).
assert (gam*Xv).applyfunc(S.simplify)==S.zeros(3,1)
assert gam.subs({A:0,B:0,C:0})==S.zeros(3)
# On z=0, 2D normal spatial metric equals -(A+C)/3 times transverse projector tensor.
want=-(A+C)/3*S.Matrix([[Y*Y,-X*Y],[-X*Y,X*X]])
assert (gam[:2,:2].subs(Z,0)-want).applyfunc(S.simplify)==S.zeros(2)
# Verify normal-coordinate transformation by geodesic equation in original spatial metric
s=S.symbols('s',real=True)
Gamma=lambda i,j,k: -int(i==j)*S.diff(phi,Xv[k])-int(i==k)*S.diff(phi,Xv[j])+int(j==k)*S.diff(phi,Xv[i])
for i in range(3):
    accel=sum(S.sympify(Gamma(i,j,k)).subs(dict(zip(Xv,s*Xv)),simultaneous=True)*Xv[j]*Xv[k] for j in range(3) for k in range(3))
    assert S.simplify(accel+2*xi2[i]+6*s*xi3[i])==0
print('normal chart geodesic, radial Gauss lemma, 2D metric and uniform-gradient flat spatial metric PASS')
# Paths P,Q and exterior planes; equal mirrors. Fixed normal-coordinate geometry.
h=f;p=h*(D**2-1);y=2*h*D;r=h*(1+D**2)
S0=S.Matrix([L,y,0]);P=S.Matrix([p,y,0]);Q0=-P;E0=-S0
u=S.Matrix([-1,0,0]);v=-P/r
def at(p):return xi.subs(dict(zip(Xv,p)),simultaneous=True)
# Original-coordinate geometry change for same support convention, independent endpoint formula.
correction=S.expand(u.dot(at(E0)-at(S0))+(u-v).dot(at(P)-at(Q0)))
K=tidal(f,f)[3,:]
iso=(K*S.Matrix([A,B,C]))[0]
normal=S.factor(iso/2-(A+C)*y*y*(L-p)/3)
assert S.simplify(iso+correction-normal)==0
assert S.simplify(normal.subs({A:0,B:0,C:0}))==0
# Direct integration of the linear optical metric in normal chart along each leg.
def leg(o,k,l):
    Xs=o+s*k
    pp=phi.subs(dict(zip(Xv,Xs)),simultaneous=True)
    metric=gam.subs(dict(zip(Xv,Xs)),simultaneous=True)
    return S.integrate(S.expand(-pp+(k.dot(metric*k))/2),(s,0,l))
direct=leg(S0,u,L-p)+leg(P,v,2*r)+leg(Q0,u,L-p)
assert S.simplify(direct-normal)==0
print('direct optical metric vs transformed worldtube endpoints exactly agree')
print('normal-frame coordinate time coefficients', [S.factor(S.diff(normal,c)) for c in (A,B,C)])
# Proper time half of round trip measured at the same launch clock.
# Reversal at actual downstream hit and reciprocity; no time synchronization needed.
T0=2*L+4*h
proper=S.factor(normal+T0*phi.subs(dict(zip(Xv,S0)),simultaneous=True))
print('same launch-clock half-trip coefficients', [S.factor(S.diff(proper,c)) for c in (A,B,C,U,V)])
if __name__=='__main__':
    print('uniform gradient proper-half-time', S.factor(proper.subs({A:0,B:0,C:0})))

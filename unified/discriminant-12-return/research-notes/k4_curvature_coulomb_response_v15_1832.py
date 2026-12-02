import sympy as s
x,y,z=s.symbols('x y z',real=True); X=s.Matrix([x,y,z]); r=s.sqrt(X.dot(X)); C=s.symbols('C',positive=True)
F=-C*X/r**3
J=F.jacobian(X); Q=X*X.T/r**2-s.eye(3)/3
assert (J-3*C/r**3*Q).applyfunc(s.simplify)==s.zeros(3)
assert s.simplify(s.trace(J))==0
assert s.simplify(s.trace(Q*Q))==s.Rational(2,3)
a,b,d,e,f=s.symbols('a b d e f',real=True)
E=s.Matrix([[a,d,e],[d,b,f],[e,f,-a-b]])
phi=(X.T*E*X)[0]/2
lap=lambda p:sum(s.diff(p,u,2) for u in X)
grad=lambda p:s.Matrix([s.diff(p,u) for u in X])
# Static weak-field Newtonian gauge: g00=-(1+2phi), gij=(1-2phi)deltaij.
# Maxwell equation div((1-2phi) grad U)=0 outside point source.
U=1/r; delta=phi/r
assert s.simplify(lap(phi))==0
assert s.simplify(lap(delta)-2*grad(phi).dot(grad(U)))==0
print('PASS central force gradient, STF norm, vacuum trace and linearized Maxwell particular solution')
# Leading tidal Hamiltonian in atomic units: H1=epsilon/2 r^2 Y_E, E:E=1.
t=s.symbols('t',positive=True)
L=lambda p:-s.diff(p,t,2)/2+(1-1/t)*s.diff(p,t)+3*p/t**2
P=t**2/2+t**3/3
assert s.expand(L(P)-t*t)==0
avg=lambda p:s.integrate(4*t*t*s.exp(-2*t)*p,(t,0,s.oo))*s.Rational(2,15)
assert avg(t*t*P)==5
# Affine STF tangent source t; overlap with tidal source t^2 and stiffness.
assert avg(t**3)==1
assert avg(t*L(t))==s.Rational(7,15)
# Mixed inverse moment for coordinate source r and r^2; L^-1 r=r^2/2.
assert s.expand(L(t*t/2)-t)==0
assert avg(t* t*t/2)==s.Rational(1,2)
assert avg(t*P)==s.Rational(3,2)
print('PASS exact tidal inverse moment 5, affine overlap 1, Hessian 14/15')
print('PASS cross inverse moment 3/2 and r-source inverse moment 1/2')
print('full direct tidal energy shift coefficient',-s.Rational(5,4),'affine coefficient',-s.Rational(15,28),'fraction',s.Rational(3,7))

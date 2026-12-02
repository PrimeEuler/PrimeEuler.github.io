import sympy as s
r=s.symbols('r',positive=True)
x,y,z=s.symbols('x y z',real=True)
X=s.Matrix([x,y,z]); R=s.sqrt(X.dot(X))
a,b,d,e,f=s.symbols('a b d e f',real=True)
E=s.Matrix([[a,d,e],[d,b,f],[e,f,-a-b]])
phi=(X.T*E*X)[0]/2
lap=lambda p:sum(s.diff(p,u,2) for u in X)
psi=s.exp(-R)
assert s.simplify(lap(phi))==0
assert s.simplify((-lap(phi*psi)-phi*lap(psi))/psi-phi*(8/R-2))==0
# Static scalar Klein-Gordon free square-root expansion, linear curvature.
# A= m^2+ p^2+2m^2 phi+2{phi,p^2}; H^2=A.
# coefficient c of {phi,p^2}/m in H: 2c+1/2=2.
c=s.symbols('c'); assert s.solve(2*c+s.Rational(1,2)-2,c)==[s.Rational(3,4)]
B=lambda p:s.expand(-s.diff(p,r,2)/2+(1-1/r)*s.diff(p,r)+3*p/r**2)
P=[r*r/2,r*r/2+r**3/3]
assert [B(p) for p in P]==[r,r*r]
avg=lambda p:s.Rational(2,15)*s.integrate(4*r*r*s.exp(-2*r)*p,(r,0,s.oo))
M=s.Matrix(2,2,lambda i,j:avg([r,r*r][i]*P[j])); assert M==s.Matrix([[s.Rational(1,2),s.Rational(3,2)],[s.Rational(3,2),5]])
u=s.Matrix([0,s.Rational(1,2)]); v=s.Matrix([s.Rational(5,2),-s.Rational(3,4)])
assert (u.T*M*v)[0]==0
assert (v.T*M*v)[0]==s.Rational(5,16)
g=s.symbols('gamma',real=True)
assert s.expand(((u+g*v).T*M*(u+g*v))[0])==s.Rational(5,4)+s.Rational(5,16)*g*g
print('PASS general STF harmonic potential and anticommutator source')
print('PASS square-root coefficient, inverse radial solutions and Gram matrix')
print('direct-correction overlap =', (u.T*M*v)[0])
print('correction norm =', (v.T*M*v)[0])
print('truncated response =',s.expand(((u+g*v).T*M*(u+g*v))[0]))

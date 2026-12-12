import sympy as s
from fractions import Fraction as F
u,v=s.symbols('u v',positive=True)
X=(u-v)/2; Y=s.sqrt(u*v); T=(u+v)/2
assert s.simplify(X**2+Y**2-T**2)==0
assert s.simplify(u/2-Y**2/(2*u)-X)==0
assert s.simplify(-v/2+Y**2/(2*v)-X)==0
assert s.simplify(1-Y**2/(u*v))==0
P=s.Matrix([[1,T],[0,1]])
M=lambda f:s.Matrix([[1,0],[-1/f,1]])
H=s.simplify(M(v/2)*P*M(u/2))
assert H==s.Matrix([[-v/u,T],[0,-u/v]])
assert s.simplify(H.det()-1)==0
assert s.simplify(M(u/2)*P*M(v/2)*H)==s.Matrix([[1,-u*(u+v)/v],[0,1]])
for n in range(1,101):
    a=F(n+1,2); x=F(n-1,2)
    assert a*a-x*x==n
    assert (a/2)**2-(x/2)**2==F(n,4)
    assert F(1,n)*a==F(n+1,2*n)
print('PASS: 7 symbolic identities, 300 exact shell checks')

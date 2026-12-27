"""Direct geometric rederivation of G2879 and complementary 45-degree roll."""
import sympy as s
from cone2854_inverse_map import high,sym_map
x,y,z=s.symbols('x y z',real=True);k=s.Matrix([x,y,z]);d=1+x
A,B=s.symbols('A B');U=s.eye(3)
# p,q are the transported y,z basis by the minimal rotation ex->k.
P=s.Matrix([-y*d,d-y*y,-y*z]);Q=s.Matrix([-z*d,-y*z,d-z*z])
def red(v):return s.rem(s.expand(v),x*x+y*y+z*z-1,z)
def zero(v):return red(v)==0
for f in (k.dot(P),k.dot(Q),P.dot(Q),P.dot(P)-d*d,Q.dot(Q)-d*d):assert zero(f)
assert all(zero(v) for v in P.cross(Q)-d*d*k)
EE=[P*P.T-Q*Q.T,P*Q.T+Q*P.T]  # d^2 times TT basis
c=s.sqrt(2)/2
R=s.Matrix([[1,0,0],[0,c,-c],[0,c,c]])
assert R.T*R==s.eye(3) and R.det()==1
assert all(zero(v) for v in [high(k,EE[0])[1],high(k,EE[1])[1]+d**4])
assert all(zero(v) for v in [high(R.T*k,R.T*EE[0]*R)[1]-d**4,high(R.T*k,R.T*EE[1]*R)[1]])
# Independent one-line contraction: -d^2 p^TEq expands to H5 by Ek=0.
xx,xy,yy,xz,yz=s.symbols('xx xy yy xz yz')
E=s.Matrix([[xx,xy,xz],[xy,yy,yz],[xz,yz,-xx-yy]])
assert s.expand(high(k,E)[1]-(-d*d*yz+d*z*xy+d*y*xz-y*z*xx))==0
for e in [s.Matrix([[0,0,0],[0,A,B],[0,B,-A]])]:
 assert high(-U[:,0],e)[1]==0 and s.simplify(high(R.T*(-U[:,0]),R.T*e*R)[1])==0
print('TT transported basis exact for x>-1; H5=-d^2 p^TEq by transverse condition')
print('base/rolled odd outputs (-d^2 B, +d^2 A); squared row norm d^4')
print('common first moment ratio J=(1+x)B0 in both orientations')
# Verify cyclic relation between x and y transported bases (needed for both-zero branches).
p=P/d;q=Q/d;r=U[:,2]-z/(1+y)*(k+U[:,1]);t=U[:,0]-x/(1+y)*(k+U[:,1])
C=-z*(1+x+y)/(d*(1+y));S=(x*x+x*y+x+y*y+y)/(d*(1+y))
for test in (p.dot(r)-C,q.dot(r)-S,p.dot(t)+S,q.dot(t)-C):
 assert zero(s.fraction(s.cancel(test))[0])
assert zero(s.fraction(s.cancel(C*C+S*S-1))[0])
print('cyclic basis relations cos=-z(1+x+y)/[(1+x)(1+y)], sin=(x^2+xy+x+y^2+y)/[(1+x)(1+y)]')
# For y,z bases: sin numerator=((1+y+z)^2-x^2)/2 on the sphere.
assert zero(2*(y*y+y*z+y+z*z+z)-((1+y+z)**2-x*x))

import sympy as s
from fractions import Fraction as F
from itertools import product
a,b=s.symbols('a b',positive=True)
d=b-1
W=s.Matrix([[0,1,0],[0,0,2],[4,0,2],[0,3,0]])
gaps=[a,s.Integer(1),b,d]
def moment(r):
    return W.T*s.Matrix([g**r for g in gaps])
assert moment(0)==s.Matrix([4,4,4])
for r in range(-4,5):
    m=moment(r)
    assert s.simplify(m[0]-m[2]-2*(b**r-1))==0
P=moment(1); J=moment(-1)
R=[s.factor(P[i]*J[i]/16-1) for i in range(3)]
assert R[0]==0
assert s.simplify(R[1]-3*(a-d)**2/(16*a*d))==0
assert s.simplify(R[2]-(b-1)**2/(4*b))==0
# Independent finite spectral Hamiltonian realization of commutator sum rules.
H=s.diag(0,*gaps); gs=s.eye(5)[:,0]
for i in range(3):
    D=s.zeros(5)
    for j in range(4):D[0,j+1]=D[j+1,0]=s.sqrt(W[j,i])
    C=H*D-D*H
    assert s.simplify((gs.T*(D*C-C*D)*gs)[0]/2-P[i])==0
    assert s.simplify((C*gs).dot(C*gs)-moment(2)[i])==0
count=0
for A,B,r in product([F(1,3),F(1),F(7,3),F(4)],[F(5,4),F(3,2),F(2),F(5)],range(-5,6)):
    m=[4*B**r,A**r+3*(B-1)**r,2+2*B**r]
    assert m[0]-m[2]==2*(B**r-1)
    assert (m[0]==m[2])==(r==0)
    count+=1
print('PASS symbolic moments r=-4..4, three dispersion identities, six commutator checks')
print('PASS',count,'exact rational moment checks')
print('Dispersion:',R)
print('Stable example a=11/4, b=7/4:',[s.factor(v.subs({a:s.Rational(11,4),b:s.Rational(7,4)})) for v in R])
# Coulomb TRK local operator identity via arbitrary polynomial test functions.
x,y,z=s.symbols('x y z',real=True); coords=[x,y,z]
V=s.Function('V')(x,y,z)
def Hc(f):return -sum(s.diff(f,c,2) for c in coords)/2+V*f
f=s.Function('f')(x,y,z)
for i,j in product(range(3),repeat=2):
    xi,xj=coords[i],coords[j]
    comm=lambda g:Hc(xj*g)-xj*Hc(g)
    assert s.simplify(xi*comm(f)-comm(xi*f)-int(i==j)*f)==0
print('PASS 9 symbolic Cartesian double commutators (local scalar potential, atomic units)')

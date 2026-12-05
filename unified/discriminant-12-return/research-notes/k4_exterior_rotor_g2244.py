import sympy as s
from sympy.physics.wigner import clebsch_gordan as cg
h,T,u=s.symbols('h T u',positive=True)
r=s.sqrt(T*T+h*h)
assert s.simplify(-1+s.diff(r,T)**2+h*h/r**2)==0
assert s.simplify(-s.diff(h*s.sinh(u),u)**2+s.diff(h*s.cosh(u),u)**2+h*h)==0
# AB coupled states and rotor spherical harmonics coupled to total F=0.
# Q_AB = Q_A + Q_B, rank two; N = n n^T - I/3.
# scalar matrix element = (15/2) times z-z component product.
def qz(L,K,m):
 return sum(cg(3,3,K,a,m-a,m)*cg(3,3,L,a,m-a,m)*(a*a+(m-a)**2-8) for a in range(-3,4) if abs(m-a)<=3)
def nz(l,m):
 return s.sqrt(s.Rational((l+1)**2-m*m,(2*l+1)*(2*l+3)))
def edge(L):
 K=L+2
 return s.simplify(s.Rational(15,2)*sum(cg(L,L,0,m,-m,0)*cg(K,K,0,m,-m,0)*qz(L,K,m)*nz(L,m)*nz(L+1,m) for m in range(-L,L+1)))
for L in [0,2,4]:
 v=edge(L); assert v!=0
 print('F=0 even channel',L,L+2,'amplitude',v,'square',s.simplify(v*v))
# independent scalar via angular quadrupole spherical components for L=0 edge:
# Q_AB:Q_AB on singlet = 2*90+2*90=360, sphere average N N yields 2/15
assert s.simplify(edge(0)**2-48)==0
print('PASS metric and 3 nonzero exact edges; singlet norm check')

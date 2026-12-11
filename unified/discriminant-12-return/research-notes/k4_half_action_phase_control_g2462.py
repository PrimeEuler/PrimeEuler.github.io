import sympy as s
from fractions import Fraction as F
q,p,t=s.symbols('q p t', real=True)
h=s.symbols('h', positive=True)
# Coordinate transformation from theta to physical 2pi angle phi.
S=s.diag(2,s.Rational(1,2))
O=s.Matrix([[0,1],[-1,0]])
assert S.T*O*S==O
# Exact boundary graph across all L=3..100, including targets 101,102.
edges=[]
for L in range(3,101):
    edges.extend([((L,1),(L+2,0)),((L,L-1),(L+2,L+2))])
sources={a for a,b in edges}; targets={b for a,b in edges}
assert len(sources)==len(targets)==196
assert not sources & targets
for a,b in edges:
    A=lambda v:F(v[0]+2,4)
    J=lambda v:2*A(v)
    assert A(b)-A(a)==F(1,2)
    assert J(b)-J(a)==1
    assert (-1)**(b[0]//2)==-(-1)**(a[0]//2)
    assert b[0]%2==a[0]%2
# Dimer characteristic polynomial independent of link phase.
d,g,w,z=s.symbols('d g w z', real=True)
H=s.Matrix([[-d/2,g*w*s.exp(-s.I*t)],[g*w*s.exp(s.I*t),d/2]])
assert s.simplify(((z*s.eye(2)-H).det())-(z*z-d*d/4-g*g*w*w))==0
U=s.diag(1,s.exp(s.I*t))
assert s.simplify(U*H.subs(t,0)*U.conjugate().T-H)==s.zeros(2)
print('PASS: symplectic transform, 196 links, 784 link checks, disjoint dimers, phase-independent spectrum and gauge equivalence')

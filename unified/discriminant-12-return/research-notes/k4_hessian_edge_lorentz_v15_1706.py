import sympy as s
from itertools import combinations
T,X,Y,Z=s.symbols('T X Y Z', real=True)
q=s.Matrix([T,X,Y,Z]); H=s.Matrix([[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]])
a=s.symbols('a b c d',positive=True); F=s.sqrt(s.prod(a)); D=s.diag(*a); M=s.ones(4)-2*s.eye(4); eta=s.diag(1,-1,-1,-1)
assert s.simplify(s.hessian(F,a)/2-F/8*D.inv()*M*D.inv())==s.zeros(4)
assert H.T*M*H==8*eta
P=s.prod(H*q); print('quartic:',s.expand(P)); print('signature:',M.eigenvals())
edges=[]; J=[]; K=[]
def wedge(i,j):
 A=s.zeros(4); A[i,j]=1; A[j,i]=-1; return A
def comm(A,B):return A*B-B*A
for i,j in combinations(range(4),2):
 A=wedge(i,j)*M; B=H.inv()*A*H; edges.append(B); assert B.T*eta+eta*B==s.zeros(4)
assert s.Matrix.hstack(*[A.reshape(16,1) for A in edges]).rank()==6
for i,j,k in [(1,2,3),(2,3,1),(3,1,2)]:
 J.append(-wedge(j,k)); K.append(wedge(0,i)*eta*-1)
for i in range(3):
 for j in range(3):
  expectedJ=sum((s.LeviCivita(i,j,k)*J[k] for k in range(3)),s.zeros(4)); expectedK=sum((s.LeviCivita(i,j,k)*K[k] for k in range(3)),s.zeros(4))
  assert comm(J[i],J[j])==expectedJ
  assert comm(J[i],K[j])==expectedK
  assert comm(K[i],K[j])==-expectedJ
print('PASS 27 Lorentz commutators; six edge rank 6')
for name,gens in [('J',J),('K',K)]:
 for i,A in enumerate(gens):
  deriv=s.expand((s.Matrix([s.diff(P,v) for v in q]).T*A*q)[0]);print(name,i+1,'quartic derivative:',s.factor(deriv));assert deriv!=0
# all linear product-preservers: coefficient constraints
v=s.symbols('v:16'); A=s.Matrix(4,4,v); f=s.prod(a); expr=s.Poly(sum(s.diff(f,a[i])*(A*s.Matrix(a))[i] for i in range(4)),*a); eq=s.linear_eq_to_matrix(expr.coeffs(),v)[0]; assert eq.rank()==13
# intersection with fixed quadratic Lorentz algebra
w=s.symbols('w:6'); B=sum((w[i]*edges[i] for i in range(6)),s.zeros(4)); expr=s.Poly((s.Matrix([s.diff(P,t) for t in q]).T*B*q)[0],*q); eq=s.linear_eq_to_matrix(expr.coeffs(),w)[0];assert eq.rank()==6
print('product stabilizer dimension',16-13,'intersection with fixed Lorentz algebra dimension',6-eq.rank())
# Euclidean spatial sectional curvature for log metric d tau²-tau² d shape² nonzero
# exact product-null vs quadratic-null examples
for p in [(1,1,0,0),(1,s.Rational(1,2),s.Rational(1,2),0),(1,s.Rational(3,5),s.Rational(4,5),0)]:
 print('point',p,'factors',list(H*s.Matrix(p)),'Q',p[0]**2-sum(x*x for x in p[1:]),'P',P.subs(dict(zip(q,p))))
print('PASS')
# Pull back the affine Hessian metric using logarithmic factor coordinates.
# log(a)=H*(t,x,y,z), F=exp(2t); da=diag(a) H d(log coordinates).
t=s.symbols('t',real=True); assert H.T*M*H/8==eta
print('log pullback = exp(2t) diag(1,-1,-1,-1)')
# Product-positive domain at fixed T is tetrahedral (all factors positive).
for i in range(4):
    vertex=H.inv()[:,i]*4
    assert vertex[0]==1 and sum(v*v for v in vertex[1:])==3
    assert list(H*vertex)==[4 if j==i else 0 for j in range(4)]
    normal=H[i,1:]
    touch=-normal.T/3
    p=s.Matrix([1,*touch]); assert sum(v*v for v in touch)==s.Rational(1,3)
    assert (H*p)[i]==0 and all(v>=0 for v in H*p)
print('PASS tetrahedral inradius T/sqrt(3), circumradius sqrt(3)*T')
# Riemann curvature of g=diag(1,-tau^2,-tau^2,-tau^2).
tau=s.symbols('tau',positive=True); coords=(tau,X,Y,Z); g=s.diag(1,-tau**2,-tau**2,-tau**2); gi=g.inv()
Gamma=[[[s.simplify(sum(gi[a,d]*(s.diff(g[d,b],coords[c])+s.diff(g[d,c],coords[b])-s.diff(g[b,c],coords[d]))/2 for d in range(4))) for c in range(4)] for b in range(4)] for a in range(4)]
Ric=s.Matrix(4,4,lambda b,d:s.simplify(sum(s.diff(Gamma[a][d][b],coords[a])-s.diff(Gamma[a][a][b],coords[d])+sum(Gamma[a][a][e]*Gamma[e][d][b]-Gamma[a][d][e]*Gamma[e][a][b] for e in range(4)) for a in range(4))))
R=s.simplify(s.trace(gi*Ric)); print('Ricci scalar',R); assert R==-6/tau**2
print('PASS curved log metric')
# True global Killing fields in log chart: rotations and translations.
# Use homogeneous 4x4 affine matrices acting on (1,x,y,z).
U=[]
for i in range(1,4):
 A=s.zeros(4);A[i,0]=1;U.append(A)
for i in range(3):
 for j in range(3):
  assert comm(U[i],U[j])==s.zeros(4)
  assert comm(J[i],U[j])==sum((s.LeviCivita(i,j,k)*U[k] for k in range(3)),s.zeros(4))
# Edge reciprocal scaling vectors, pushed into mean/shape coordinates.
V=[]
for i,j in combinations(range(4),2):
 v=s.eye(4)[:,i]-s.eye(4)[:,j]; w=H.inv()*v; assert w[0]==0; V.append(w)
assert s.Matrix.hstack(*V).rank()==3
print('PASS iso(3) global algebra; six reciprocal edge directions span rank 3')

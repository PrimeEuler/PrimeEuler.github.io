"""Exact point Hessian via scalar Schur eigenvalue equation; not neighborhood convexity."""
from fractions import Fraction as F
from pathlib import Path
import sympy as S
from cone2977_exact_basin_points import inertia
from itertools import permutations
class I:
 def __init__(self,a,b=None):self.a=F(a);self.b=F(a if b is None else b);assert self.a<=self.b
 def __add__(self,y):
  if not isinstance(y,I):y=I(y)
  return I(self.a+y.a,self.b+y.b)
 __radd__=__add__
 def __neg__(self):return I(-self.b,-self.a)
 def __sub__(self,y):return self+-y if isinstance(y,I) else self+I(-y)
 def __rsub__(self,y):return -self+y
 def __mul__(self,y):
  if not isinstance(y,I):y=I(y)
  p=[self.a*y.a,self.a*y.b,self.b*y.a,self.b*y.b];return I(min(p),max(p))
 __rmul__=__mul__
 def __truediv__(self,y):
  if not isinstance(y,I):y=I(y)
  assert y.a*y.b>0
  return self*I(1/y.b,1/y.a)
 def show(self):return (float(self.a),float(self.b))
def det(A):
 n=len(A);v=I(0)
 for p in permutations(range(n)):
  t=I((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n)))
  for i in range(n):t*=A[i][p[i]]
  v+=t
 return v
def matvec(A,x):return [sum(a*b for a,b in zip(r,x)) for r in A]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
q=[F(1127383,16777216),F(-791479,8388608),F(-11979235,16777216),F(1)]
rows=[list(map(int,s.split())) for s in Path('cone2919_chart_coeffs.txt').read_text().splitlines()[1:]]
D=1+sum(x*x for x in q[:3]);pw=[[x**i for i in range(9)] for x in q]
orders=[(0,0,0),*(tuple(int(i==j) for i in range(3)) for j in range(3)),*(tuple(int(k==i)+int(k==j) for k in range(3)) for i in range(3) for j in range(i,3))]
out={d:[F(0)]*32 for d in orders}
for r in rows:
 e=r[:4]
 for d in orders:
  if any(e[j]<d[j] for j in range(3)):continue
  m=pw[3][e[3]]
  for j in range(3):
   m*=pw[j][e[j]-d[j]]
   for k in range(d[j]):m*=e[j]-k
  if m:
   for a,n in enumerate(r[36:68]):
    if n:out[d][a]+=m*n
N=[S.Matrix(8,4,[S.Rational(x) for x in out[d]]) for d in orders]
C=N[0]/S.Rational(64*D**4);Ci=[];Cij={};f=S.Rational(1/(64*D**4))
for i in range(3):Ci.append(f*N[1+i]-S.Rational(8*q[i]/D)*C)
k=4
for i in range(3):
 for j in range(i,3):
  Cij[i,j]=(f*N[k]-S.Rational(8*q[i]/D)*f*N[1+j]-S.Rational(8*q[j]/D)*f*N[1+i]+S.Rational(80*q[i]*q[j]/D**2-8*int(i==j)/D)*C);k+=1
W=S.diag(*([S.Rational(14648519,6953463036),S.Rational(2357973,285047695)]*3+[S.Rational(14648519,13906926072),S.Rational(2357973,285047695)]))
G=C.T*W*C;Gi=[x.T*W*C+C.T*W*x for x in Ci]
Gij={(i,j):Cij[i,j].T*W*C+C.T*W*Cij[i,j]+Ci[i].T*W*Ci[j]+Ci[j].T*W*Ci[i] for i in range(3) for j in range(i,3)}
lo=S.Rational(91607,10**9)**2;hi=S.Rational(91609,10**9)**2
assert inertia(G,lo)==0 and inertia(G,hi)==1
for _ in range(28):
 mid=(lo+hi)/2
 if inertia(G,mid)==0:lo=mid
 else:hi=mid
lam=I(lo,hi);A=[[I(G[i,j])-(lam if i==j else 0) for j in range(1,4)] for i in range(1,4)]
assert A[0][0].a>0 and det([r[:2] for r in A[:2]]).a>0
D3=det(A);assert D3.a>0
B=[[det([[A[k][l] for l in range(3) if l!=i] for k in range(3) if k!=j])*((-1)**(i+j))/D3 for j in range(3)] for i in range(3)]
w=[I(1)]+matvec(B,[-I(G[i,0]) for i in range(1,4)]);n=dot(w,w);assert n.a>0
p=[matvec([[I(x) for x in r] for r in g.tolist()],w) for g in Gi]
g=[dot(w,z)/n for z in p];z=[[p[i][k]-g[i]*w[k] for k in range(1,4)] for i in range(3)]
H=[[None]*3 for _ in range(3)]
for i in range(3):
 for j in range(i,3):
  h=(dot(w,matvec([[I(x) for x in r] for r in Gij[i,j].tolist()],w))-2*dot(z[i],matvec(B,z[j])))/n
  H[i][j]=H[j][i]=h
print('lambda bracket',lam.show(),flush=True)
print('tangent gradient intervals',[x.show() for x in g],flush=True)
for r in H:print('tangent Hessian intervals',[x.show() for x in r],flush=True)
floor=F(3,10**6);shift=[[h-(floor if i==j else 0) for j,h in enumerate(r)] for i,r in enumerate(H)]
piv=[det([r[:k] for r in shift[:k]]) for k in (1,2,3)]
assert all(p.a>0 for p in piv)
print('exact tangent Hessian lower > 3e-6; shifted minor intervals',[p.show() for p in piv])
print('point-only strict positive curvature, not a stationary point or uniform convexity theorem')

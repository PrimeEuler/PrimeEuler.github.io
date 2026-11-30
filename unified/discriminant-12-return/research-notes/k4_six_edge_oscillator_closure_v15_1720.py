from itertools import product
import sympy as s
# Exact normal-ordered boson monomials (creation exponents, annihilation exponents).
from math import comb, factorial
z=(0,)*4
def mode(i,create):
 e=tuple(int(j==i) for j in range(4));return {(e,z) if create else (z,e):1}
def add(A,B,sign=1):
 C=A.copy()
 for k,v in B.items(): C[k]=C.get(k,0)+sign*v
 return {k:v for k,v in C.items() if v}
def mul(A,B):
 C={}
 for (p,q),v in A.items():
  for (r,t),w in B.items():
   for h in product(*(range(min(q[i],r[i])+1) for i in range(4))):
    k=(tuple(p[i]+r[i]-h[i] for i in range(4)),tuple(q[i]+t[i]-h[i] for i in range(4)))
    c=v*w
    for i in range(4): c*=comb(q[i],h[i])*comb(r[i],h[i])*factorial(h[i])
    C[k]=C.get(k,0)+c
 return {k:v for k,v in C.items() if v}
def comm(A,B):return add(mul(A,B),mul(B,A),-1)
def scale(A,c):return {k:v*c for k,v in A.items() if v*c}
def adj(A):return {(q,p):v for (p,q),v in A.items()}
I={(z,z):1}; c=[mode(i,True) for i in range(4)]; d=[mode(i,False) for i in range(4)]
L=mul(c[0],d[1]); R=mul(c[2],d[3]); P={(i,j):mul(c[i],c[j+2]) for i,j in product(range(2),repeat=2)}
N=[mul(c[i],d[i]) for i in range(4)]; E=add(I,scale(sumop:=add(add(N[0],N[1]),add(N[2],N[3])),s.Rational(1,2)))
Q=add(add(N[0],N[1]),add(N[2],N[3]),-1)
for A in [L,R,*P.values()]:assert comm(Q,A)=={}
for i,j in P:
 assert comm(L,P[i,j])==(P[0,j] if i==1 else {})
 assert comm(R,P[i,j])==(P[i,0] if j==1 else {})
 assert comm(E,P[i,j])==P[i,j]
 for k,l in P:
  rhs={}
  if i==k:rhs=add(rhs,mul(c[l+2],d[j+2]))
  if j==l:rhs=add(rhs,mul(c[k],d[i]))
  if i==k and j==l:rhs=add(rhs,I)
  assert comm(adj(P[i,j]),P[k,l])==rhs
assert mul(P[0,0],P[1,1])==mul(P[0,1],P[1,0])
# span dimension and closure of full 15-generator set
ZL=add(N[0],N[1],-1); ZR=add(N[2],N[3],-1)
G=[L,adj(L),R,adj(R),ZL,ZR,E,*P.values(),*(adj(x) for x in P.values())]
C=[comm(x,y) for x in G for y in G]; keys=sorted(set().union(*(x.keys() for x in G+C)))
M=s.Matrix([[x.get(k,0) for x in G] for k in keys]); assert M.rank()==15
for x in C:assert M.row_join(s.Matrix([x.get(k,0) for k in keys])).rank()==15
print('PASS 15 independent generators, 225 commutators closed, charge conserved, pair diamond identity')
# sum norms for pair creation/annihilation and internal ladder directions
p,q,N0=s.symbols('p q N', integer=True,nonnegative=True)
up=(N0+2)**2; down=N0**2; internal=2*p*(N0-p)+2*q*(N0-q)+2*N0
assert s.expand(up-down)==4*(N0+1)
for n in range(1,13):
 N0=n-1
 for p in range(n):
  for q in range(n):
   occ=[p,N0-p,q,N0-q]; U=sum((occ[i]+1)*(occ[j]+1) for i in (0,1) for j in (2,3)); D=sum(occ[i]*occ[j] for i in (0,1) for j in (2,3)); A=sum((occ[i]+1)*occ[j]+(occ[j]+1)*occ[i] for i,j in [(0,1),(2,3)])
   assert U==(n+1)**2 and D==(n-1)**2 and U-D==4*n and A==2*p*(N0-p)+2*q*(N0-q)+2*N0
print('PASS 650 occupation states; radial norm difference 4n; angular norm variable')

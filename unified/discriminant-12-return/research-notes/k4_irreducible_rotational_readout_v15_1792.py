import sympy as s
from collections import defaultdict
from itertools import product
I=s.I; r=s.sqrt(2)
# Operators as sums of (coefficient, ordered ladder operations), rightmost acts first.
def op(c,*a): return [(c,a)]
def add(*a):return sum(a,[])
def scale(c,a):return [(c*v,t) for v,t in a]
def adj(a):return [(s.conjugate(c),tuple((i,-d) for i,d in reversed(t))) for c,t in a]
def herm(a):return add(a,adj(a))
def act(a,psi):
 out=defaultdict(lambda:s.S(0))
 for z,v in psi.items():
  for c,t in a:
   zz=list(z); w=c*v
   for i,d in reversed(t):
    if zz[i]+d<0:break
    w*=s.sqrt(zz[i]+int(d>0));zz[i]+=d
   else:out[tuple(zz)]+=w
 return {z:s.simplify(v) for z,v in out.items() if s.simplify(v)!=0}
def mul(a,b):return [(c*d,t+u) for c,t in a for d,u in b]
def comm(a,b):return add(mul(a,b),scale(-1,mul(b,a)))
def spin(i,j):
 p=op(1,(i,1),(j,-1)); m=adj(p)
 return [scale(s.Rational(1,2),add(p,m)),scale(-I/2,add(p,scale(-1,m))),add(op(s.Rational(1,2),(i,1),(i,-1)),op(-s.Rational(1,2),(j,1),(j,-1)))]
A=spin(0,1);B=spin(2,3);L=[add(a,b) for a,b in zip(A,B)];J=[add(a,scale(-1,b)) for a,b in zip(A,B)]
P=[op(1,(i,1),(j,1)) for i,j in product(range(2),range(2,4))]
p00,p01,p10,p11=P
S=scale(1/r,add(p01,scale(-1,p10)))
T=[scale(1/r,add(p11,scale(-1,p00))),scale(I/r,add(p00,p11)),scale(1/r,add(p01,p10))]
V=list(map(herm,T)); scalar=herm(S)
count=0
for z in product(range(2),repeat=4):
 psi={z:s.S(1)}
 for i in range(3):
  assert not act(comm(L[i],scalar),psi)
  for j in range(3):
   for vec in [V,J]:
    rhs=add(*(scale(I*s.LeviCivita(i,j,k),vec[k]) for k in range(3)))
    assert not act(add(comm(L[i],vec[j]),scale(-1,rhs)),psi)
    count+=1
print('PASS',count,'vector commutator tests and 48 scalar commutator tests')
psi={(1,0,0,1):1/r,(0,1,1,0):-1/r}
def dot(a,b):return s.simplify(sum(s.conjugate(v)*b.get(z,0) for z,v in a.items()))
def gram(vec,N):
 out=[{z:v for z,v in act(o,psi).items() if z[0]+z[1]==N} for o in vec]
 return s.Matrix(3,3,lambda i,j:dot(out[i],out[j]))
for N in range(3):
 assert gram(V,N)==(2*s.eye(3) if N==2 else s.zeros(3))
 assert gram(J,N)==(s.eye(3) if N==1 else s.zeros(3))
 print('N=',N,'pair vector:',gram(V,N),'difference spin:',gram(J,N))
print('PASS six shell Gram matrices')

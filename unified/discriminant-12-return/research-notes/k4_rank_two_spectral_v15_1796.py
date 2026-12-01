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
psi={(1,0,0,1):1/r,(0,1,1,0):-1/r}
def dot(a,b):return s.simplify(sum(s.conjugate(v)*b.get(z,0) for z,v in a.items()))
def stf(U,W,i,j):
 a=scale(s.Rational(1,4),add(mul(U[i],W[j]),mul(W[j],U[i]),mul(U[j],W[i]),mul(W[i],U[j])))
 if i==j:a=add(a,scale(-s.Rational(1,6),add(*(add(mul(U[k],W[k]),mul(W[k],U[k])) for k in range(3)))))
 return a
L2=add(*(mul(o,o) for o in L))
for name,U,W,c in [('VV',V,V,1),('VJ',V,J,2),('JJ',J,J,1)]:
 outs=[act(scale(c,stf(U,W,i,j)),psi) for i,j in product(range(3),repeat=2)]
 for N in range(4):
  os=[{z:v for z,v in o.items() if z[0]+z[1]==N} for o in outs]
  G=s.Matrix(9,9,lambda i,j:dot(os[i],os[j])); strength=s.trace(G)/5
  projector=s.Matrix(9,9,lambda a,b:s.Rational(int(a//3==b//3 and a%3==b%3)+int(a//3==b%3 and a%3==b//3),2)-s.Rational(int(a//3==a%3 and b//3==b%3),3))
  assert G==strength*projector
  for o in os:assert act(L2,o)=={z:6*v for z,v in o.items()}
  print(name,'N=',N,'per STF component',strength,'total',s.trace(G))
print('PASS 12 shell Gram projector tests and 108 spin eigenvector checks')

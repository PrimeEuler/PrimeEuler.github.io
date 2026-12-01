import sympy as s
from itertools import product
from fractions import Fraction as F
count=0
for N in range(31):
 for p,q in product(range(N+1),repeat=2):
  a,b=2*p-N,2*q-N
  U=2*p*(N-p)+2*q*(N-q)+2*N
  Cplus=sum((i+1)*(j+1) for i,j in product([p,N-p],[q,N-q]))
  Cminus=sum(i*j for i,j in product([p,N-p],[q,N-q]))
  assert Cplus==(N+2)**2 and Cminus==N*N
  assert Cplus-U==2*N+4+F(a*a+b*b,2)
  assert Cminus-U==-2*N+F(a*a+b*b,2)
  count+=1
print('PASS ordering',count)
# Direct Fock action in original modes, coherent state both antisymmetric modes occupied.
from math import comb
from collections import defaultdict
rt=s.sqrt
def state(N):
 return {(p,N-p,q,N-q):s.Integer((-1)**(2*N-p-q))*rt(comb(N,p)*comb(N,q))/2**N for p,q in product(range(N+1),repeat=2)}
E=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
V=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
def edge(psi,i,j):
 out=defaultdict(lambda:s.S(0))
 for z,v in psi.items():
  for sign in [-1,1]:
   ds=[0]*4;ds[i]=sign;ds[j]=sign if i<2<=j else -sign
   zz=tuple(a+b for a,b in zip(z,ds))
   if min(zz)<0:continue
   amp=rt(s.prod(z[k]+int(ds[k]>0) for k in [i,j]))
   out[zz]+=v*amp
 return out
def dot(a,b):return s.simplify(sum(v*b.get(k,0) for k,v in a.items()))
for N in range(7):
 psi=state(N); assert dot(psi,psi)==1
 outputs=[]
 for axis in range(3):
  out=defaultdict(lambda:s.S(0))
  for i,j in E:
   w=(V[i][axis]-V[j][axis])/rt(8)
   for k,v in edge(psi,i,j).items():out[k]+=w*v
  mu=dot(psi,out)
  for k,v in psi.items():out[k]-=mu*v
  outputs.append({k:s.simplify(v) for k,v in out.items()})
 A=s.Matrix(3,3,lambda i,j:dot(outputs[i],outputs[j]))
 assert A==s.diag(2,N+1,N+1),(N,A)
 print('PASS coherent N=',N,'covariance=',list(A.diagonal()))

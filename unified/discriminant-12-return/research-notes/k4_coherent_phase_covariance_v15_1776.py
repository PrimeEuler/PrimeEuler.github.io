import sympy as s
from itertools import product
from collections import defaultdict
x,y,u,v=s.symbols('x y u v',real=True)
I=s.I
V=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
E=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
def red(z):
 return s.rem(s.rem(s.expand(z),y*y+x*x-1,y),v*v+u*u-1,v).expand()
def cov(a,b,reduce=s.simplify):
 psi={(p,1-p,q,1-q):(-a)**(1-p)*(-b)**(1-q)/2 for p,q in product(range(2),repeat=2)}
 def dot(A,B):return reduce(sum(s.conjugate(z)*B.get(k,0) for k,z in A.items()))
 out=[]
 for axis in range(3):
  o=defaultdict(lambda:s.S(0))
  for i,j in E:
   w=(V[i][axis]-V[j][axis])/s.sqrt(8)
   for z,c in psi.items():
    for sign in [-1,1]:
     ds=[0]*4;ds[i]=sign;ds[j]=sign if i<2<=j else -sign
     zz=tuple(t+d for t,d in zip(z,ds))
     if min(zz)<0:continue
     o[zz]+=w*c*s.sqrt(s.prod(z[k]+int(ds[k]>0) for k in [i,j]))
  mu=dot(psi,o)
  for k,c in psi.items():o[k]-=mu*c
  out.append({k:reduce(c) for k,c in o.items()})
 return s.Matrix(3,3,lambda i,j:reduce(s.re(dot(out[i],out[j]))))
A=cov(x+I*y,u+I*v,red)
print('Symbolic covariance:',A)
print('A at locked:',A.subs({x:1,y:0,u:1,v:0}))
print('A at opposite:',A.subs({x:1,y:0,u:-1,v:0}))
print('A common:',A.subs({u:x,v:y}).applyfunc(red))
print('A opposite phases:',A.subs({u:x,v:-y}).applyfunc(red))
assert A.subs({x:1,y:0,u:1,v:0})==2*s.eye(3)
count=0
for t,r in product(map(s.Rational,['0','1/3','1','2','-1']),repeat=2):
 a=(1-t*t+2*I*t)/(1+t*t);b=(1-r*r+2*I*r)/(1+r*r)
 subs={x:s.re(a),y:s.im(a),u:s.re(b),v:s.im(b)}
 assert cov(a,b)==A.subs(subs)
 count+=1
print('PASS',count,'exact phase pairs')

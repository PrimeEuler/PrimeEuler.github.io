import sympy as s
from itertools import product
from collections import defaultdict
I=s.I
V=[(1,1,1),(1,-1,-1),(-1,1,-1),(-1,-1,1)]
E=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
basis=[(1-p,p,1-q,q) for p,q in product(range(2),repeat=2)]
def dot(a,b):return s.simplify(sum(s.conjugate(z)*b.get(k,0) for k,z in a.items()))
def cov(vec):
 psi=dict(zip(basis,vec)); out=[]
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
  out.append(o)
 return s.Matrix(3,3,lambda i,j:s.simplify(s.re(dot(out[i],out[j]))))
X=s.Matrix([[0,1],[1,0]]);Y=s.Matrix([[0,-I],[I,0]]);Z=s.diag(1,-1)
H=sum((s.kronecker_product(P,P)/4 for P in [X,Y,Z]),s.zeros(4))
locked=s.Matrix([1,-1,-1,1])/2
sing=s.Matrix([0,1,-1,0])/s.sqrt(2)
assert H*locked==locked/4 and H*sing==-3*sing/4
print('locked',cov(locked));print('singlet',cov(sing))
for v in [locked,sing,s.Matrix([1,0,0,0]),s.Matrix([0,1,1,0])/s.sqrt(2),s.Matrix([0,0,0,1])]:
 A=cov(v);print('cov',A,'F',s.simplify(s.trace(A*A)/s.trace(A)**2-s.Rational(1,3)))
t=s.symbols('t',real=True)
# initial antipodal x product: (|+->), evolution via singlet/triplet projectors
v=s.Matrix([1,-1,1,-1])/2
Ps=sing*sing.T;Pt=s.eye(4)-Ps
w=Pt*v+s.exp(I*t)*Ps*v
print('antipodal evolution:',s.simplify(cov(w)))
assert cov(locked)==2*s.eye(3) and cov(sing)==4*s.eye(3)
expected=s.Matrix([[4,0,0],[0,3,-2*s.cos(t)],[0,-2*s.cos(t),4-s.cos(2*t)]])
assert (cov(w)-expected).applyfunc(s.simplify)==s.zeros(3)
# Spectral decomposition by output principal occupation and total spin.
# On singlet D has zero mean. Angular output has L=1; pair channels checked by L^2.
psi=dict(zip(basis,sing))
def Dact(psi,axis):
 o=defaultdict(lambda:s.S(0))
 for i,j in E:
  weight=(V[i][axis]-V[j][axis])/s.sqrt(8)
  for z,c in psi.items():
   for sign in [-1,1]:
    ds=[0]*4;ds[i]=sign;ds[j]=sign if i<2<=j else -sign
    zz=tuple(t+d for t,d in zip(z,ds))
    if min(zz)<0:continue
    o[zz]+=weight*c*s.sqrt(s.prod(z[k]+int(ds[k]>0) for k in [i,j]))
 return {k:s.simplify(v) for k,v in o.items() if s.simplify(v)!=0}
def raiseL(psi,lower=False):
 o=defaultdict(lambda:s.S(0))
 for z,c in psi.items():
  for i,j in ([(1,0),(3,2)] if lower else [(0,1),(2,3)]):
   if not z[j]:continue
   zz=list(z);zz[i]+=1;zz[j]-=1
   o[tuple(zz)]+=c*s.sqrt((z[i]+1)*z[j])
 return o
for N in range(3):
 outs=[{z:c for z,c in Dact(psi,i).items() if z[0]+z[1]==N} for i in range(3)]
 A=s.Matrix(3,3,lambda i,j:dot(outs[i],outs[j]))
 print('singlet output N',N,'Gram',A)
 for axis,o in enumerate(outs):
  # norm L² = norm L+² + expectation Lz(Lz+1)
  L2=dot(raiseL(o),raiseL(o))+sum(s.conjugate(c)*c*s.Rational(z[0]-z[1]+z[2]-z[3],2)*(s.Rational(z[0]-z[1]+z[2]-z[3],2)+1) for z,c in o.items())
  target=[[0,0,0],[0,0,2],[2,0,2]][N][axis]
  L2o=raiseL(raiseL(o),lower=True)
  for z,c in o.items():
   m=s.Rational(z[0]-z[1]+z[2]-z[3],2)
   L2o[z]+=m*(m+1)*c
  assert all(s.simplify(L2o.get(z,0)-target*o.get(z,0))==0 for z in set(L2o)|set(o))
  assert s.simplify(L2-target*dot(o,o))==0
 assert A==[s.diag(0,1,0),s.diag(0,0,2),s.diag(4,3,2)][N]
print('PASS locked and singlet, exact time evolution, three shell Gram matrices and spin eigenvector checks')

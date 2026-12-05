import numpy as np
import sympy as s
from sympy.physics.wigner import clebsch_gordan as cg
# basis |((3,3)L,(1/2,1/2)S)F,M=F>
a=s.Rational(1,2)
# relative Rz and R+ for first pair; Wz and W+ second pair
# exact coupled-basis vectors

def vec(L,S,F):
 out={}
 for m in range(-3,4):
  for n in range(-3,4):
   for c in [-a,a]:
    for d in [-a,a]:
     if m+n+c+d!=F or abs(m+n)>L or abs(c+d)>S:continue
     v=cg(3,3,L,m,n,m+n)*cg(a,a,S,c,d,c+d)*cg(L,S,F,m+n,c+d,F)
     if v:out[(m,n,c,d)]=v
 return out

def apply(v):
 out={}
 def add(k,x):out[k]=out.get(k,0)+x
 for k,x in v.items():
  m,n,c,d=k;add(k,x*(m-n)*(c-d))
  for i,sg in [(0,1),(1,-1)]:
   for j,tg in [(2,1),(3,-1)]:
    for e in [-1,1]:
     u=list(k);u[i]+=e;u[j]-=e
     if abs(u[i])>3 or abs(u[j])>a:continue
     add(tuple(u),x*sg*tg*s.sqrt(12-k[i]*(k[i]+e))*s.sqrt(a*(a+1)-k[j]*(k[j]-e))/2)
 return out

def dot(v,w):return s.simplify(sum(s.conjugate(x)*w.get(k,0) for k,x in v.items()))
count=0;dim=0
for F in range(8):
 ls=[(L,S) for L in range(7) for S in range(2) if abs(L-S)<=F<=L+S]
 vs=[vec(L,S,F) for L,S in ls];B=s.Matrix([[dot(v,apply(w)) for w in vs] for v in vs]);assert B==B.T
 for i,(L,S) in enumerate(ls):
  for j,(K,T) in enumerate(ls):
   if S==T or abs(L-K)!=1:assert B[i,j]==0
   if S==0 and T==1 and K==L+1:assert s.simplify(B[i,j]**2-s.Rational((L+1)*(49-(L+1)**2),2*L+1))==0
   if S==0 and T==1 and K==L-1:assert s.simplify(B[i,j]**2-s.Rational(L*(49-L*L),2*L+1))==0
  assert dot(vs[i],vs[i])==1
 count+=len(ls);dim+=len(ls)*(2*F+1)
 print('F',F,'basis',ls,'relative',B)
assert dim==196
print('multiplicities',count,'dimension',dim)
# F5 singlet L5 to triplet L4,L6, energies at h=1, g+=0
# F5: E4=-45, E5=-37.5,E6=37.5; L.S for L4=4, L6=-7
# target degeneracy E6-7gp=E5 => gp=75/7
# unwanted branch E4+4gp-E5 = -7.5+4gp
v4=float(s.sqrt(s.Rational(5*(49-25),11)));v6=float(s.sqrt(s.Rational(6*(49-36),11)))
gp=75/7
for gm in [.01,.1,1,5]:
 H=np.array([[-37.5,gm*v4,gm*v6],[gm*v4,-45+4*gp,0],[gm*v6,0,37.5-7*gp]])
 e,U=np.linalg.eigh(H);t=np.linspace(0,2*np.pi/(gm*v6),20001);amp=(U[2,:]*U[0,:])@np.exp(-1j*e[:,None]*t);p=abs(amp)**2
 print('gm',gm,'peak first two target periods',p.max(),'time',t[p.argmax()])

"""Exact vacuum pp-wave comparator, plane-ray first variations.
Coordinates u=t-z, v=(t+z)/2. Metric -2 du dv+dX^2+F du^2.
F=-X^T E(u) X, E tracefree. c=1. Numerical amplitudes use E=e^-iωu.
"""
import sympy as s
t,z,x,y,A,B,k=s.symbols('t z x y A B k',real=True)
u,v=s.symbols('u v', real=True)
a,b=s.Function('A')(u),s.Function('B')(u)
F=-a*(x*x-y*y)-2*b*x*y
g=s.Matrix([[F,-1,0,0],[-1,0,0,0],[0,0,1,0],[0,0,0,1]])
gi=g.inv();coords=[u,v,x,y];n=4
G=[[[s.simplify(sum(gi[i,l]*(s.diff(g[l,j],coords[m])+s.diff(g[l,m],coords[j])-s.diff(g[j,m],coords[l]))/2 for l in range(n))) for m in range(n)] for j in range(n)] for i in range(n)]
def R(i,j,k,l):
    return s.simplify(s.diff(G[i][l][j],coords[k])-s.diff(G[i][k][j],coords[l])+sum(G[i][k][m]*G[m][l][j]-G[i][l][m]*G[m][k][j] for m in range(n)))
Ric=s.Matrix(n,n,lambda j,l:s.simplify(sum(R(i,j,i,l) for i in range(n))))
assert Ric==s.zeros(n)
E=s.Matrix([[a,b],[b,-a]])
for i in (2,3):
    for j in (2,3):
        assert s.simplify(R(i,0,j,0)-E[i-2,j-2])==0
print('Exact Ricci tensor',Ric)
print('Transverse electric curvature at X=0',E)
# R_titj=E; R_zitj=-E. Magnetic convention H_ij=epsilon_i^kl R_kljt/2
# R_zajt=+E_aj from antisymmetry in last pair; epsilon_xzy=-1 etc.
Hmag=s.Matrix([[ -b, a,0],[a,b,0],[0,0,0]]) # verify via tensor transformation below
J=s.Matrix([[1,0,0,-1],[s.Rational(1,2),0,0,s.Rational(1,2)],[0,1,0,0],[0,0,1,0]])
Rlower={}
for i in range(n):
 for j in range(n):
  for k in range(n):
   for l in range(n):
    val=s.simplify(sum(g[i,m]*R(m,j,k,l) for m in range(n)))
    if val!=0:Rlower[i,j,k,l]=val
def Rt(i,j,k,l):
 return s.simplify(sum(val*J[I,i]*J[K,j]*J[M,k]*J[N,l] for (I,K,M,N),val in Rlower.items()))
mag=s.Matrix(3,3,lambda i,j:s.simplify(sum(s.LeviCivita(i,k,l)*Rt(k+1,l+1,j+1,0)/2 for k in range(3) for l in range(3))))
assert mag==Hmag
print('Magnetic curvature (specified epsilon convention)',mag)
# selected signed D, P and S, forward path S->P->-P->-S.
D,h,L,p,r,ell=s.symbols('D h L p r ell',real=True)
p=h*(D*D-1);r=h*(D*D+1);ell=L-p
S=s.Matrix([L,2*h*D]);P=s.Matrix([p,2*h*D]);U=s.Matrix([-1,0]);V=-P/r
T0=2*ell+2*r
E=s.Matrix([[A,B],[B,-A]])
def F0(X):return s.expand(-(X.T*E*X)[0])
S0=F0(S);zz=0;zzf=0
for i,(O,N,le) in enumerate(((S,U,ell),(P,V,2*r),(-P,U,ell))):
  integ=s.factor(s.integrate(F0(O+t*N)-S0,(t,0,le)))
  zz+=integ
  if i==0:zzf+=integ
  if i==1:zzf+=s.factor(s.integrate(F0(O+t*N)-S0,(t,0,r)))
zz=s.factor(zz);zzf=s.factor(zzf)
assert s.simplify(zz-2*zzf)==0
print('forward transverse z drift static',s.collect(s.expand(zz),[A,B]))
print('focal z drift static = half exit',s.factor(zzf))
print('cross odd normalized Z (= (1+D²)z_odd/D)',s.factor((1+D*D)*s.diff(zz,B)/D))
print('static exit axial slope zprime =',s.simplify(F0(-S)-S0))
print('static focal axial slope zprime =',s.factor(-S0))
# one-way proper-clock comparator static equal-local-lapse reference;
# half roundtrip direct proper time = int (F-F(S))/2 along forward.
assert s.simplify(zz/2-zzf)==0

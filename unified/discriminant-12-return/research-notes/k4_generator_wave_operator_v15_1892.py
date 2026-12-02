import sympy as s
import numpy as np
from scipy.linalg import expm
q,p,a,b,c,mu,eta,k,v=s.symbols('q p a b c mu eta k v',real=True)
T=(q*q+p*p)/2; X=(q*q-p*p)/2; Y=q*p
pb=lambda f,g:s.diff(f,q)*s.diff(g,p)-s.diff(f,p)*s.diff(g,q)
assert [s.expand(pb(T,X)),s.expand(pb(T,Y)),s.expand(pb(X,Y))]==[-2*Y,2*X,2*T]
H=a*T+b*X+c*Y
M=s.hessian(H,(q,p)); J=s.Matrix([[0,1],[-1,0]])
D=a*a-b*b-c*c
assert s.expand(M.det()-D)==0
assert (J*M*J*M+D*s.eye(2)).applyfunc(s.expand)==s.zeros(2)
# adding a constant shell energy cannot affect canonical dynamics
assert s.hessian(H+mu,(q,p))==M
# field extension: canonical oscillator for each Fourier mode
# H_k = (p² + (v² k²+eta) q²)/2, independently selectable eta
Mk=s.diag(v*v*k*k+eta,1)
assert (J*Mk*J*Mk+(v*v*k*k+eta)*s.eye(2)).applyfunc(s.expand)==s.zeros(2)
err=0; n=0
for aa in [1.,2.]:
 for bb in [0.,.5,1.,2.,3.]:
  for cc in [0.,.3]:
   G=np.array([[cc,aa-bb],[-aa-bb,-cc]])
   dd=aa*aa-bb*bb-cc*cc
   for t in [.1,.5,1.]:
    if abs(dd)<1e-12: U=np.eye(2)+t*G
    elif dd>0: U=np.cos(np.sqrt(dd)*t)*np.eye(2)+np.sin(np.sqrt(dd)*t)/np.sqrt(dd)*G
    else: U=np.cosh(np.sqrt(-dd)*t)*np.eye(2)+np.sinh(np.sqrt(-dd)*t)/np.sqrt(-dd)*G
    e=np.max(np.abs(U-expm(t*G)));err=max(err,e);assert e<1e-10;assert abs(np.linalg.det(U)-1)<1e-10;n+=1
print('PASS Poisson algebra, generator discriminant, constant offset independence, Fourier mode dispersion')
print('PASS',n,'matrix exponential and symplectic determinant checks; max error',err)

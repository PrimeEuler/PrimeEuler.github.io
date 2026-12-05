import numpy as np
from scipy.linalg import eigh
from sympy.physics.wigner import clebsch_gordan
from sympy import S, simplify, sqrt
# coupled basis for jA=jB=3, jC=1/2; exact CG evaluation
j=3; c=S(1)/2
# AB relative z element from L,M to L+1,M
for L in range(6):
 for M in range(-L,L+1):
  z=sum(clebsch_gordan(j,j,L+1,a,M-a,M)*clebsch_gordan(j,j,L,a,M-a,M)*(2*a-M) for a in range(-3,4) if abs(M-a)<=3)
  target=sqrt(((L+1)**2-M*M)*(49-(L+1)**2)/S((2*L+1)*(2*L+3)))
  assert simplify(z*z-target*target)==0
print('36 exact relative-vector magnitude checks')
def spin(s):
 m=np.arange(-s,s+1); p=np.diag(np.sqrt(s*(s+1)-m[:-1]*(m[:-1]+1)),-1);return [(p+p.T)/2,(p-p.T)/(2*1j),np.diag(m)]
A=spin(3); C=spin(.5); I=np.eye(7); K=np.eye(2)
L=[np.kron(a,I)+np.kron(I,a) for a in A]; R=[np.kron(a,I)-np.kron(I,a) for a in A]
L2=sum(a@a for a in L); L2=np.kron(L2,K)
F=[np.kron(a,K)+np.kron(np.eye(49),b) for a,b in zip(L,C)]
F2=sum(a@a for a in F); H=sum(np.kron(a,b) for a,b in zip(R,C)); G=sum(np.kron(a,b) for a,b in zip(L,C))
comm=lambda a,b:a@b-b@a
print('comm residual',max(np.max(abs(comm(H,f))) for f in F),'L2 comm norm',np.linalg.norm(comm(H,L2)))
assert max(np.max(abs(comm(H,f))) for f in F)<1e-12
assert np.max(abs(comm(G,L2)))<1e-12
# fixed F,M=F subspaces using exact CG coefficients, obtain blocks
for n in range(7):
 f=S(2*n+1)/2; ls=[l for l in range(7) if abs(S(l)-c)<=f<=l+c]; vec=[]
 for l in ls:
  v=[]
  for a in range(-3,4):
   for b in range(-3,4):
    for z in [-c,c]:
     m=a+b
     v.append(clebsch_gordan(j,j,l,a,b,m)*clebsch_gordan(l,c,f,m,z,f) if abs(m)<=l and m+z==f else S(0))
  vec.append(np.array(v,float))
 V=np.column_stack(vec); h=V.T@H@V; g=V.T@G@V
 assert np.max(abs(F2@V-float(f*(f+1))*V))<1e-12
 assert np.max(abs(H@V-V@h))<1e-12
 print('F',f,'L',ls,'relative',np.real_if_close(h),'common',np.real_if_close(g))
 if len(ls)==2: assert abs(abs(h[0,1])-np.sqrt(49-(n+1)**2)/2)<1e-12
 if n==5:
  coupling=abs(h[0,1]); assert abs(coupling-np.sqrt(13)/2)<1e-12
  # HQQ L5=-37.5,L6=37.5; detuning 75; common term difference -6
  for gp,gm in [(0,1),(12.5,1),(0,10)]:
   delta=75-6*gp; amp=4*gm**2*coupling**2/(delta**2+4*gm**2*coupling**2)
   print('transfer gp gm',gp,gm,'detuning',delta,'max probability',amp)

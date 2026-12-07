import numpy as np
import sympy as s
from scipy.linalg import eigvalsh
x,y,I=s.symbols('gs gp I', positive=True)
V=s.Matrix([[y,0],[x,2*y]])
M=-I*V*V.T
B=s.Matrix([x,y])/s.sqrt(x*x+y*y); D=s.Matrix([y,-x])/s.sqrt(x*x+y*y)
print('shift',M,'BD',s.simplify((B.T*M*D)[0]))
assert s.simplify(M[1,1]-M[0,0]+I*(x*x+3*y*y))==0

def full(I,g,h,det=0,nmax=16):
 st=[(0,0),(1,0),(0,1)]+[(r,n) for n in range(nmax+1) for r in (0,1) if r+n>=2]; ix={v:i for i,v in enumerate(st)}
 H=np.zeros((len(st),len(st)))
 for i,(r,n) in enumerate(st):
  N=r+n; H[i,i]=N*(N-1)/(2*I)+det*r
  for dest,c in [((1,n),g)]*(r==0)+[((r,n+1),h*(n+1))]*(n<nmax):
   k=ix[dest]; H[i,k]=H[k,i]=c
 return H
for g in [.04,.02,.01,.005]:
 h=g; I0=2.; H=full(I0,g,h); A=H[:3,:3]; W=H[:3,3:]; Q=H[3:,3:]; eff=A-I0*W@W.T
 exact=eigvalsh(H)[:3]; bare=eigvalsh(A); approx=eigvalsh(eff)
 # exact zero-energy Feshbach diagonal matching at bare resonance
 F=A-W@np.linalg.solve(Q,W.T)
 print(g,'bare_err',max(abs(exact-bare)),'dressed_err',max(abs(exact-approx)),'diag_diff',F[1,1]-F[2,2],'pred',4*I0*g*g)
 assert max(abs(exact-approx))<max(abs(exact-bare))
 assert np.max(abs(eigvalsh(full(I0,g,h,nmax=24))[:3]-exact))<1e-12
print('PASS')

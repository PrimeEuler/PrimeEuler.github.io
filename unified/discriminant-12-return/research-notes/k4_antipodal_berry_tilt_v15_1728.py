import sympy as s
import numpy as np
from math import comb
th,d,j=s.symbols('theta delta j',real=True)
# n2 = -n(theta+delta,phi); fixed delta pullback
F1=-j*s.sin(th); F2=j*s.sin(th+d)
assert s.simplify((F1+F2).subs(d,0))==0
assert s.simplify((F1-F2).subs(d,0)+2*j*s.sin(th))==0
assert s.simplify(s.diff(F1+F2,d).subs(d,0)-j*s.cos(th))==0
phase=2*s.pi*j*(s.cos(th)-s.cos(th+d))
assert s.simplify(s.diff(phase,th)-2*s.pi*(F1+F2))==0
assert s.simplify(s.diff(phase,d).subs(d,0)-2*s.pi*j*s.sin(th))==0
# numerical gauge-invariant polygon loop via product of overlaps
# coherent coefficients in north chart, degree N=2j

def state(N,theta,phi):
 return np.array([np.sqrt(comb(N,k))*np.cos(theta/2)**(N-k)*np.sin(theta/2)**k*np.exp(1j*k*phi) for k in range(N+1)])
def loop(N,theta,M):
 a=state(N,theta,0); b=state(N,theta,2*np.pi/M)
 return -M*np.angle(np.vdot(a,b))
wrap=lambda x: np.angle(np.exp(1j*x))
err=0; count=0
for N in [1,2,4,8]:
 for theta in [.3,.8,1.4,2.2]:
  for delta in [0,.02,.12]:
   total=loop(N,theta,8192)+loop(N,np.pi-theta-delta,8192)
   exact=np.pi*N*(np.cos(theta)-np.cos(theta+delta))
   err=max(err,abs(wrap(total-exact)));count+=1
   assert abs(wrap(total-exact))<2e-6
print('PASS symbolic curvature and phase identities; polygon cases',count,'max phase error',err)
# Singlet overlap from normalized spin-j tensor states, m=N/2-k
for N in range(1,9):
 for delta in [0,.02,.12,.5]:
  a=state(N,.8,.4); b=state(N,np.pi-.8-delta,.4+np.pi)
  amp=sum((-1)**k*a[k]*b[N-k] for k in range(N+1))/np.sqrt(N+1)
  assert abs(abs(amp)**2-np.cos(delta/2)**(2*N)/(N+1))<1e-12
print('PASS 32 singlet projection tests')

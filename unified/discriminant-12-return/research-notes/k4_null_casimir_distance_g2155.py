import numpy as np
import sympy as s
from fractions import Fraction as Q
h,t=s.symbols('h t',positive=True)
Y=h*s.cosh(t); L=h*s.sinh(t); d=h*s.exp(-t)
assert s.simplify(s.expand_trig(Y-L-d).rewrite(s.exp))==0
assert s.simplify(Y**2-L**2-h**2)==0
assert s.simplify(s.diff(Y,t)**2-s.diff(L,t)**2+h**2)==0
count=0; err=0.; rel=0.
for n in range(1,129):
 T=Q(n+1,2)
 for k in range(n+1):
  X=Q(n,2)-k; g=T*T-X*X; l=g-Q(1,4)
  assert l==Q(n*(n+2),4)-X*X and l>=0
  a,b=np.sqrt(float(g)),np.sqrt(float(l)); delta=.25/(a+b)
  eta=np.arcsinh(2*b)
  err=max(err,abs(delta-.5*np.exp(-eta)))
  rel=max(rel,abs((a-b)-delta)/delta)
  count+=1
assert err<1e-14 and rel<1e-10
print('states',count,'max stable offset discrepancy',err,'max direct subtraction relative discrepancy',rel)
for n,k in [(1,0),(2,1),(8,0),(8,4),(32,16),(128,64)]:
 T=(n+1)/2; X=n/2-k; Y=np.sqrt(T*T-X*X); L=np.sqrt(Y*Y-.25)
 print(n,k,Y,L,.25/(Y+L))

import sympy as s
import numpy as np
from scipy.special import roots_legendre
import mpmath as m
k=s.symbols('k',positive=True)
def rational(n,l,L):
 b=s.Rational(1,n); z=2*s.I*k/(b+s.I*k); a=L+1+s.I/k; c=2*L+2; p=n-l-1
 F=0
 for t in range(p+1):
  j=l+L+3+t
  poly=sum(s.rf(a,h)*s.rf(c-j-1,h)/s.rf(c,h)/s.factorial(h)*(z/(z-1))**h for h in range(j+2-c))
  F+=(-1)**t*s.binomial(p+2*l+1,p-t)*(2*b)**t/s.factorial(t)*s.factorial(j)/(b+s.I*k)**(j+1)*(1-z)**(-L-1)*poly
 return s.factor(s.cancel(F))
for n in range(1,7):
 for L in range(n+1):
  fs=[rational(n,l,L) for l in (L-1,L+1) if 0<=l<n]
  if not fs: continue
  orders=[]
  for f in fs:
   num,den=s.fraction(f); q=s.I/n; d=0
   while s.simplify(den.subs(k,q))==0:
    den=s.diff(den,k); d+=1
   orders.append(d-n)
  print(n,L,orders, 'ratio',s.factor(fs[0]/fs[1]) if len(fs)==2 else '',flush=True)

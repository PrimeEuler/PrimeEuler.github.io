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
count=0
for n in range(1,7):
 for L in range(n+1):
  for l in (L-1,L+1):
   if not 0<=l<n: continue
   R=rational(n,l,L)
   I=s.Integer(2)**(l-1)*s.sqrt(s.pi)*s.gamma(s.Rational(L+l+1,2))/s.gamma(s.Rational(L-l+2,2))
   predicted=s.simplify(4*s.binomial(n+l,2*l+1)*I*s.factorial2(2*L+1))
   num,den=s.fraction(R)
   degree=l+L+5
   assert s.degree(den,k)-s.degree(num,k)==degree
   lead=s.LC(s.Poly(num,k))/s.LC(s.Poly(den,k))
   assert s.simplify(lead-predicted)==0,(n,l,L,lead,predicted)
   count+=1
   print(n,l,L,'decay',degree,'coefficient',lead,flush=True)
print('PASS',count,'exact leading powers and coefficients')

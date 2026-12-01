import sympy as s
from fractions import Fraction as F
R,c,e=s.symbols('R c epsilon',positive=True)
z,q,p,h,T,X=s.symbols('eta q p h T X',real=True)
E=e*R*s.cosh(z); P=e*R*s.sinh(z)/c
assert s.simplify(E**2-c**2*P**2-(e*R)**2)==0
assert s.simplify(s.diff(E,z)/s.diff(P,z)-c*s.tanh(z))==0
assert s.simplify(s.diff(P,z)*c-E)==0
H=s.sqrt((e*R)**2+c*c*p*p)
assert s.simplify(s.diff(H,p)-c*c*p/H)==0
assert s.simplify(s.diff(H,p,2)-(c*c*(e*R)**2/H**3))==0
# RMS observable versus linear average of the two null vectors
u,v=s.symbols('u v',nonnegative=True)
assert s.expand((u*u+v*v)/2-((u+v)/2)**2-(u-v)**2/4)==0
# fixed-T real null pairs; exact squared RMS invariant, linear-average difference
count=0; unequal=0
for step in [F(1,2),F(1,4)]:
 for t in range(1,9):
  for k in range(-2*t+1,2*t):
   x=F(k,2); a=t*t-(x-step)**2; b=t*t-(x+step)**2
   assert min(a,b)>=0
   assert t*t-x*x-(a+b)/2==step*step
   assert (a-b)==4*x*step
   unequal+=int(a!=b);count+=1
print('PASS 6 exact symbolic identities; relativistic dispersion, velocity, convexity, RMS variance')
print('PASS',count,'exact null pairs;',unequal,'unequal transverse squares')
# observed illustrative station N=8, fractional rapidity .49
import math
N=8; eta=.49*math.log(N)/2; t=math.sqrt(N)*math.cosh(eta); x=math.sqrt(N)*math.sinh(eta)
print('N=8, f=.49: eta,T,X,K/epsilon,v/c=',eta,t,x,t-math.sqrt(N),x/t)

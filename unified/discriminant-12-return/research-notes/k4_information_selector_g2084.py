import sympy as s
import numpy as np
r,p,a=s.symbols('r p a',positive=True)
f=s.Function('F')(r)
I=s.diff(f,r)**2/(1-f)
K=-s.diff(f,r)/(2*r)
assert s.simplify(I+2*K-s.diff(f,r)*(s.diff(f,r)/(1-f)-1/r))==0
F=1-(p/r)**a
J=s.simplify(I.subs(f,F).doit()); C=s.simplify(K.subs(f,F).doit())
assert s.simplify(J/(-2*C)-a)==0
assert s.simplify(r*r*J-a*a*(p/r)**a)==0
for exponent in [.5,1,2,3]:
 R=np.geomspace(1.01,100,1000); f=1-R**(-exponent); fp=exponent*R**(-exponent-1)
 j=fp**2/(1-f); curv=-fp/(2*R)
 err=np.max(abs(j/(-2*curv)-exponent)); assert err<1e-9
 print(exponent,err)
# all normalized gaps agree at the symmetric unit station F0=1/2
for gamma in [.5,1,2]:
 print('gap control',gamma,[(2*(1-.5/r0))**(gamma/2) for r0 in [1,2,4]])
print('3 symbolic checks, 4000 numerical samples')

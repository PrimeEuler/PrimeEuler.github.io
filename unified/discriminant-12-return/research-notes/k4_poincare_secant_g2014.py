import sympy as s
from fractions import Fraction
from math import sqrt,log,atanh,asinh
z,rho,r,N,n=s.symbols('z rho r N n',positive=True)
x=2*rho*z/(1-z*z); D=rho*(1+z*z)/(1-z*z)
checks=[D**2-x**2-rho**2,x/(D+rho)-z,s.diff(x,z)**2/(1+x*x/rho**2)-4*rho**2/(1-z*z)**2,x*x/z**2-4*rho**2/(1-z*z)**2]
for c in checks: assert s.factor(c)==0
# Gaussian curvature of conformal disk metric
u,v=s.symbols('u v',real=True); sigma=s.log(2*rho/(1-u*u-v*v))
assert s.simplify(-s.exp(-2*sigma)*(s.diff(sigma,u,2)+s.diff(sigma,v,2))+1/rho**2)==0
# Variable shell reciprocal metric curvature combinations
h=s.Function('h')(r); f=1+r*r*h
assert s.simplify(r*r*s.diff(f,r,2)-2*r*s.diff(f,r)+2*(f-1)-(r**4*s.diff(h,r,2)+2*r**3*s.diff(h,r)))==0
assert s.simplify((1-f-r*s.diff(f,r))/r**2+3*h+r*s.diff(h,r))==0
# h=c0+c1/r is conformally flat; h=-2m/r^3 gives Schwarzschild, negative h
c0,c1,m,q=s.symbols('c0 c1 m q',real=True)
W=lambda g:s.simplify((r*r*s.diff(g,r,2)-2*r*s.diff(g,r)+2*(g-1))/(12*r*r))
assert W(1+c0*r*r+c1*r)==0
assert s.simplify(W(1-2*m/r+q*q/r**2+c0*r*r)+m/r**3-q*q/r**4)==0
count=0; err=0.; endpoint=0.
for N0 in range(2,129):
 for j in range(1,N0+1):
  k=N0/j; rr=sqrt(N0); xx=(j-k)/2; dd=(j+k)/2
  zz=(sqrt(j)-sqrt(k))/(sqrt(j)+sqrt(k)); chi=log(j/k)/2
  err=max(err,abs(zz-xx/(dd+rr)),abs(2*atanh(zz)-chi),abs(asinh(xx/rr)-chi)); count+=1
 endpoint=max(endpoint,abs((sqrt(N0)-1)/(sqrt(N0)+1)-(N0-1)/(N0+1+2*sqrt(N0))))
print('9 symbolic assertions passed; cases',count,'max coordinate residual',err,'endpoint residual',endpoint)

import numpy as np
from scipy.integrate import quad
from fractions import Fraction as F
err=0.; jacerr=0.; count=0
for N in range(1,65):
 for l in range(N):
  C=l*(l+1); a=N*N; e=np.sqrt(1-C/a)
  rp=a*(1+e); rm=N*N*C/rp # stable product
  X=(rp-rm)/2; Y=np.sqrt(rp*rm)
  err=max(err,abs((rp+rm)/(2*a)-1),abs((X*X+Y*Y)/a**2-1),abs(rp*rm/a**2-C/a))
  assert F(C,a)+F(a-C,a)==1
  count+=1
  # LC regularized oscillator ellipse: q=A cos u, w=B sin u, r=q²+w²
  A=np.sqrt(rp); B=np.sqrt(rm)
  for u in [.17,.51,1.1]:
   q=A*np.cos(u); w=B*np.sin(u); dq=-A*np.sin(u); dw=B*np.cos(u)
   r=q*q+w*w; dx=2*(q*dq-w*dw); dy=2*(dq*w+q*dw)
   lhs=dx*dx+dy*dy; rhs=4*r*(dq*dq+dw*dw)
   jacerr=max(jacerr,abs(lhs/rhs-1))
assert max(err,jacerr)<1e-12
print('states',count,'circle residual',err,'LC metric residual',jacerr)
# metric controls in units a0=1: fixed p=1, R=2..16
for R in [2,4,8,16]:
 p=1.; L=quad(lambda r:1/np.sqrt(1-p/r),2,R)[0]
 f=lambda r:np.sqrt(r*(r-p))+p*np.arccosh(np.sqrt(r/p))
 assert abs(L-(f(R)-f(2)))<1e-11
 print('R',R,'flat distance',R-2,'candidate distance',L,'F',1-p/R)

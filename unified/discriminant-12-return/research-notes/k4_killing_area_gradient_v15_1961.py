import sympy as s
import numpy as np
r,M,a,t,k,sw=s.symbols('r M a theta k spin', real=True)
D=r*r-2*M*r+a*a; S=r*r+a*a*s.cos(t)**2; X=r-M; Q=X**2/D+s.cot(t)**2
Gtt=-(1-2*M*r/S); Gtp=-2*M*a*r*s.sin(t)**2/S; Gpp=(r*r+a*a+2*M*a*a*r*s.sin(t)**2/S)*s.sin(t)**2
assert s.trigsimp(s.factor(Gtt*Gpp-Gtp**2+D*s.sin(t)**2))==0
rho2=D*s.sin(t)**2
A=s.trigsimp((D*s.diff(rho2,r)**2+s.diff(rho2,t)**2)/(4*S*rho2))
assert s.trigsimp(s.factor(A-rho2*Q/S))==0
assert s.trigsimp(s.factor(A-(X**2-(M*M-a*a)*s.cos(t)**2)/S))==0
fp=k*s.diff(D,r)/D
assert s.simplify(D*fp**2-4*k*k*X**2/D)==0
H=X**2-(M*M-a*a)*s.cos(t)**2
assert s.trigsimp(s.factor(rho2*Q-H))==0
print('PASS five symbolic geometric / representation identities')
for aa in [0,.3,.663,.9,.99]:
 for eta in [.1,.5,1.38,2]:
  for th in [20,90,145]:
   sig=np.sqrt(1-aa*aa); xx=sig*np.cosh(eta); yy=sig*np.sinh(eta); rr=1+xx; ang=np.deg2rad(th); dd=yy*yy; ss=rr*rr+aa*aa*np.cos(ang)**2
   q=xx*xx/dd+1/np.tan(ang)**2; rho2n=dd*np.sin(ang)**2; A1=rho2n*q/ss; A2=(xx*xx-sig*sig*np.cos(ang)**2)/ss
   assert abs(A1-A2)<1e-12
   if aa==.663 and eta==1.38 and th==145: print('user state',rr,q,A1, 'Q transformed k=.5',q-xx*xx/dd)
print('PASS 60 numerical checks')

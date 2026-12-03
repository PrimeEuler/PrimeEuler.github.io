import sympy as s
import numpy as np
r,m,R=s.symbols('r m R', positive=True)
p=s.Function('rho')(r)
D=s.sqrt(r*r+p*p); Y=s.sqrt(p*p-r*r)
BH=1-s.diff(D,r)**2; BC=1+s.diff(Y,r)**2
checks=[BH-(1-(r+p*s.diff(p,r))**2/(r*r+p*p)),BC-(1+(p*s.diff(p,r)-r)**2/(p*p-r*r)),BH.subs(p,R).doit()-R**2/(R**2+r*r),BC.subs(p,R).doit()-R**2/(R**2-r*r)]
Z=s.sqrt(8*m*(r-2*m)); f=1-2*m/r
checks += [1+s.diff(Z,r)**2-1/f, s.diff(Z,r)**2-2*m/(r-2*m)]
# equatorial Gaussian curvature for ds²=B dr²+r²dphi²: B'/(2r B²)
K=lambda B:s.simplify(s.diff(B,r)/(2*r*B**2))
checks += [K(1/f)+m/r**3,K(R**2/(R**2+r*r))+1/R**2,K(R**2/(R**2-r*r))-1/R**2]
# unique mass under reciprocal metric and vacuum angular/radial field equations
z=s.Function('z')(r); F=1/(1+s.diff(z,r)**2)
checks += [(r*s.diff(f,r)+f-1), (s.diff(f,r,2)/2+s.diff(f,r)/r)]
for i,c in enumerate(checks): assert s.simplify(c)==0,(i,c)
print('symbolic',len(checks),'passed')
rs=np.geomspace(2.001,1000,1000); zp=np.sqrt(2/(rs-2)); F0=1/(1+zp*zp); err=np.max(np.abs(F0-(1-2/rs)))
print('1000 radii max abs metric residual',err)
for rr in [2.01,3,4,8,20]:
 print(rr, np.sqrt(8*(rr-2)),np.sqrt(rr*rr+8*(rr-2)),1-2/rr,-1/rr**3)

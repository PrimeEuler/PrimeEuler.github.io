import sympy as s
import numpy as np

r,p,x=s.symbols('r p x', positive=True)
q=s.sqrt(4*p*(r-p)); F=1-p/r
B=1+s.diff(q,r)**2
checks=[B-1/F, s.diff(q,r)**2-(1-F)/F, q*q/(4*r*r)-F*(1-F), s.diff(q,r,2)/(B**s.Rational(3,2))+s.sqrt(p)/(2*r**s.Rational(3,2)), s.diff(q,r)/(r*s.sqrt(B))-s.sqrt(p)/r**s.Rational(3,2)]
for j,c in enumerate(checks):
    # square-root simplifications require exterior domain explicitly
    assert s.simplify(c.subs(r,p+x))==0,(j,c)
# meridional and azimuthal curvatures of surface of revolution, same normal
km=-s.sqrt(p)/(2*r**s.Rational(3,2)); ka=s.sqrt(p)/r**s.Rational(3,2)
assert s.simplify(km*ka+p/(2*r**3))==0
assert s.simplify(2*km+ka)==0
# clock controls: geometric tangent and spatial metric unchanged
for gamma in [s.Rational(1,2),1,2]:
    A=F**gamma
    radial=F/(2*r)*s.diff(s.log(A/F),r)
    assert s.simplify(radial-(gamma-1)*p/(2*r**3))==0
print('10 symbolic checks passed')
# exact tangent angle comparison in fixed-p meridian
R=np.geomspace(1.0001,1e4,2000); slope=1/np.sqrt(R-1)
N=1/np.hypot(1,slope); V=slope*N
print('2000 radial samples: max clock-square residual',np.max(np.abs(N*N-(1-1/R))))
print('max velocity-square residual',np.max(np.abs(V*V-1/R)))
print('max tangent product residual',np.max(np.abs(N*V-np.sqrt(R-1)/R)))
# fixed-shell osculation: circle vs hyperbola local second derivatives
z=s.symbols('z',real=True); rho=s.symbols('rho',positive=True)
H=s.sqrt(rho*rho+z*z); C=s.sqrt(rho*rho-z*z)
print('rest gap series:',s.series(H-C,z,0,8))

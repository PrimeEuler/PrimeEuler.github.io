import sympy as s
import numpy as np
from scipy.integrate import quad
r,p,g=s.symbols('r p g', positive=True)
F=1-p/r; A=F**g
# c=1, Killing energy of photon normalized to one
v=s.sqrt(A*F); affine=s.sqrt(F/A); lapse=s.sqrt(A)
checks=[s.simplify(v/lapse-s.sqrt(F)),s.simplify(s.diff(s.log(lapse),r)-g*p/(2*r*r*F)),s.simplify(s.diff(s.log(affine),r)-(1-g)*p/(2*r*r*F)),s.simplify(F/(2*r)*s.diff(s.log(A/F),r)-(g-1)*p/(2*r**3))]
# robust exterior simplification
x=s.symbols('x',positive=True)
assert all(s.simplify(z.subs(r,p+x))==0 for z in checks),checks
print('4 symbolic checks passed')
# dimensionless redshift ratio, normalized affine radial speed ratio, radar round-trip local time
for gamma in [.5,1.,2.]:
 f=lambda r:1-1/r
 a=lambda r:f(r)**gamma
 for lo,hi in [(1.1,2.),(2.,8.),(4.,16.)]:
  z=np.sqrt(a(hi)/a(lo)); geom=np.sqrt(f(hi)/f(lo)); D=np.log(z)/np.log(geom)
  aff=np.sqrt(f(hi)/a(hi))/np.sqrt(f(lo)/a(lo));
  radar=2*np.sqrt(a(lo))*quad(lambda r:1/np.sqrt(a(r)*f(r)),lo,hi,epsabs=1e-12,epsrel=1e-12)[0]
  assert abs(D-gamma)<1e-12
  assert abs(z*aff-geom)<1e-12
  print(f'gamma={gamma} radii={lo},{hi} redshift={z:.12g} D={D:.12g} affine_ratio={aff:.12g} radar={radar:.12g}')
# analytic Schwarzschild radar delay check
for lo,hi in [(1.1,2.),(2.,8.),(4.,16.)]:
 exact=2*np.sqrt(1-1/lo)*(hi-lo+np.log((hi-1)/(lo-1)))
 numerical=2*np.sqrt(1-1/lo)*quad(lambda r:1/(1-1/r),lo,hi)[0]
 assert abs(exact-numerical)<1e-11
 print('radar check',lo,hi,abs(exact-numerical))

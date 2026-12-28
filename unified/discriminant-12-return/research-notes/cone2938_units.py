"""Unit conversion only; not a detector sensitivity or mechanical model."""
from math import pi
c=299792458
w=3.6e-8
print('ell(m) focal_length(m) L(m) full_path(m) half_band(Hz)')
for ell in (.01,.1,1.,10.):
 print(ell,ell/2,5*ell,12*ell,w*c/(2*pi*ell))
# TT plane wave with exp[-i Omega (t-k.X/c)]:
# R_{0i0j}=-1/(2c²) d²hTT_ij/dt², x^0=ct.
# E_dimensionless=ell² R = w² hTT /2.
print('E_dimless per unit strain at full half-band',w*w/2)
print('E_dimless example hTT=1e-21',w*w/2*1e-21)
print('No strain noise, displacement noise, or physical mechanical coupling inferred.')

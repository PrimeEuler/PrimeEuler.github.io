# Gravity v15.2396 — Complementary aperture, acceptance optimum, isochronous action-circle transfer

Gates 2506–2508. Parent and prewrite latest commit fb15b36d8da7f677dd1ccd706053e5207ec64d39 (v15.2395). Additive only; independent Audit pending. Ideal geometrical optics, static flat vacuum, perfectly specular prescribed mirror patches; not a K4-derived material or spacetime model.

## 2506 [D/C] Accessible finite aperture
Let u>v>0, k=v/u, T=(u+v)/2, Y=sqrt(uv). Within the shared circle the full opposed parabolic caps satisfy x_A(y)>x_R(y) for |y|<Y. A ray arriving from negative x hits the full reaction cap first, and after the intended reaction reflection the full acceleration cap would block exit; full reflecting caps do not implement the proposed external two-reflection transfer.
Retain A only for a<|y|<=Y and R only for |y|<=b, 0<=a,b<=Y. In this ideal transparent-elsewhere model an incident +x ray at h=|y| has the intended transfer P_R=-k P_A if max(a,b)<h<min(Y,a/k,b/k), with grazing/aperture-edge equalities excluded. Between P_A and focus the other full-parabola intersection on its positive radial ray has radius ratio uv/h^2>1, hence is not encountered; beyond focus the intended R hit precedes the opposite A intersection by v/u<1. Thus no hidden intervening full-cap hit on the intended interior segments. Exit passes the A central aperture. By reciprocity a ray can retrace this path from the other side, not by a same-direction formal cascade.
## 2507 [D/C] Optimal complementary aperture in centered threshold family
Normalize a,b,h by Y. Write m=min(a,b), M=max(a,b), L=M, U=min(1,m/k). Accepted positive-height width is max(0,U-L). At fixed m, increasing M never helps; max(0,min(1,m/k)-m) increases up to m=k and decreases after. Unique maximum a=b=k, with width 1-k. Likewise axisymmetric accepted annular area fraction max(0,U^2-L^2) is maximized at a=b=k, with fraction 1-k^2 (relative to full circular input pupil). No claim about optimality over arbitrary mirror patterns, diffraction, power for nonuniform illumination, losses, or dynamical selection. n=u/v=10 gives k=0.1, 90% slit-width and 99% uniform-area acceptance in the prescribed idealized models. Unity k=1 has zero nondegenerate acceptance in this family; this is not a statement about all unity optical systems.
## 2508 [D/C] Exact axial optical path and [N/O] source-selection limit
Let P=(x,y), x=u/2-y^2/(2u), r=|P|=u/2+y^2/(2u), Q=-kP. Between the planes x=-T and x=T, the intended incoming and outgoing rays are +x, so L=(T+x)+(1+k)r+(T-Q_x)=2T+(1+k)(x+r)=4T. Direct planar distance is 2T; excess 2T. Independent of ray height, nonparaxial identity. For u=n,v=1, L=2(n+1) and excess n+1; for the uniformly half-scaled quarter grid L=n+1 and excess (n+1)/2. At fixed physical coordinate conversion ell, the ideal travel time is ell*L/c, excess ell*2T/c and propagation phase excess 2*pi*ell*2T/lambda (vacuum wavelength lambda). Reflection phase, diffraction, actual boundary placement and calibration are not fixed. No closed resonator, quantization condition, gravitational time delay, or gravitational energy transfer follows. Dimensionless delay ratio to direct path is 1 in either grid, not a distinguishing gravity observable. K4 source-selection remains open: maximizing acceptance under prescribed centered masks is a variational design result, not a K4 dynamical selection law. No new gravitational coupling or physical scale inferred. Next: recover the actual K4 action/stress and test whether an independent boundary equation picks these masks or the action radius; compare against arbitrary uniformly scaled optical control. Preserve other lanes.

## Numerical replay [N]
Executed locally: 3 SymPy identities, 9801 rational normalized accepted rays and 43659 rational aperture pairs passed. No finite-wavelength simulation or independent audit. Reproducer (same executed checks):
```python
from fractions import Fraction as F
import sympy as s
u,v,y=s.symbols('u v y',positive=True)
T=(u+v)/2; k=v/u
x=u/2-y*y/(2*u); r=u/2+y*y/(2*u); q=-k*x; z=-k*y
assert s.simplify(q+v/2-z*z/(2*v))==0
assert s.simplify(2*T+x-q+(1+k)*r-4*T)==0
assert s.simplify(v/(r-x)*r/r-u*v/y**2)==0
rays=0; apertures=0
for n in range(2,101):
    k=F(1,n)
    for j in range(1,100):
        h=k+(1-k)*F(j,100)
        assert k<h<1 and k*h<k and 1/h**2>1
        rays+=1
    for i in range(21):
        for j in range(21):
            a,b=F(i,20),F(j,20)
            lo=max(a,b); hi=min(1,a/k,b/k)
            assert max(0,hi-lo)<=1-k
            assert max(0,hi**2-lo**2)<=1-k*k
            apertures+=1
print('3 symbolic identities; rays',rays,'aperture pairs',apertures)
```

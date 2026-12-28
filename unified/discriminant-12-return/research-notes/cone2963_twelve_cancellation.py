"""Eliminate strong-plane determinant with original x-plane 12 cancellation."""
import sympy as S
from cone2959_planar_weak_mode import planar, r,t
C=planar();J=C[2:6,:];v=S.Matrix([(-1)**i*S.factor(C[[2,3,5],[j for j in range(4) if j!=i]].det(method='domain-ge')) for i in range(4)])
Q=(1+r*r)*(1+t*t)-12*r
for j in (0,1):
 res=S.factor((C[j,:]*v)[0]);assert S.cancel(res/Q).has(t)==False
 print('original x row',j,'factor after Q',S.factor(res/Q),flush=True)
det=S.factor(J.det(method='domain-ge'));num=S.fraction(det)[0]
# solve exactly t² -> 12r/(1+r²)-1
rest=S.factor(S.rem(num,Q,t));print('strong determinant on Q=0',rest,flush=True)
L=S.Poly(S.fraction(rest)[0],t);aa,bb=L.all_coeffs();tr=S.factor(-bb/aa);print('forced t',tr,flush=True)
elim=S.factor(Q.subs(t,tr));print('elimination equation',elim,flush=True)
fac=S.factor(r**6-6*r**5+r**4+12*r**3+r*r-6*r+1)
yy=-2*r/(1+r*r)
assert S.cancel(2*fac/(1+r*r)**3-(2-yy**2+6*yy-6*yy**3))==0
print('reciprocal sextic / D³ = 1 - y²/2 + 3 y - 3 y³')
z=S.symbols('z');cub=2-z*z+6*z-6*z**3
print('cubic discriminant',S.discriminant(cub,z),'real roots',S.nroots(cub),flush=True)
# no simultaneous zero near weak fold: exact rational root count in r .09-.10
E=S.Poly(S.fraction(elim)[0],r)
assert E.count_roots(S.Rational(9,100),S.Rational(1,10))==0
print('exact Q=0 intersection excluded for 0.09<=r<=0.10; near but not exact cancellation')

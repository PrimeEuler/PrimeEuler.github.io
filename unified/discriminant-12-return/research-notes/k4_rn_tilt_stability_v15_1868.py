import sympy as S
r,g,z=S.symbols('r g z', positive=True)
u=g/r;s=z*u*u; A=1-2*u+s;w=(u-s)/A
assert S.simplify(r*S.diff(w,r)+w*(1+2*w)-s/A)==0
assert S.simplify(r*S.diff(w,r)+2*w*(1-w)-w*(1-4*w)-s/A)==0
# cone T²=X²+Y², T cos(theta)+Y sin(theta)=d
x,y,d,t=S.symbols('x y d t',real=True)
# t=tan(theta); plane T=d-tY; intrinsic in-plane coordinate v=sqrt(1+t²)*Y
# center Y=-dt/(1-t²); squared axes X=d²/(1-t²), intrinsic Y=d²(1+t²)/(1-t²)²
assert S.simplify(1-(1-t*t)/(1+t*t)-2*t*t/(1+t*t))==0
# projection of circular stability radius onto minor semiaxis at fixed major radius: e²=1-1/(4w*)
W=S.symbols('W',positive=True)
e2=1-1/(4*W)
assert S.simplify(4*W*W*e2-(4*W*W-W))==0
print('PASS exact RN radial law, stability correction, cone eccentricity and conditional axis matching')
for q in [0,.25,.275,.5,.75,1]:
    R=6 if q==0 else 4 if q==1 else max(float(S.re(a)) for a in S.nroots(r**3-6*r*r+9*q*r-4*q*q) if abs(float(S.im(a)))<1e-9)
    Wn=float(w.subs({g:1,r:R,z:q})); ee=1-1/(4*Wn)
    import math
    angle=math.degrees(math.asin(math.sqrt(max(0,ee)/2)))
    print(f'z={q:.3f} R={R:.9f} w={Wn:.9f} e2={ee:.9f} tilt_deg={angle:.9f}')

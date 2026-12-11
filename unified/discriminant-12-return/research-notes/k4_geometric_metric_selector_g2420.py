import sympy as s
import numpy as np
z,p=s.symbols('z p', real=True); rho=s.symbols('rho',positive=True)
A=1-z*z; F=A**(2-p)
# dimensionless mixed Einstein components, areal radius r=rho*z
Gt=(F-1)/z**2+s.diff(F,z)/z
Gr=(F-1)/z**2+F*s.diff(A,z)/(z*A)
Gq=F*(s.diff(A,z,2)/(2*A)-s.diff(A,z)**2/(4*A**2)+s.diff(A,z)/(2*z*A))+s.diff(F,z)*(s.diff(A,z)/(4*A)+1/(2*z))
assert s.simplify(Gr-Gt-2*(1-p)*A**(1-p))==0
for g in (Gt,Gr,Gq): assert s.simplify(g.subs(p,1)+3)==0
# optical radius w/rho=z/sqrt(A); optical derivative rho*d/dell = A**((3-p)/2) d/dz
w=z/s.sqrt(A)
D=lambda f:A**((3-p)/2)*s.diff(f,z)
Kr=-D(D(w))/w; Ka=(1-D(w)**2)/w**2
assert s.simplify(s.powsimp(s.simplify(Kr),force=True)+p*A**(1-p))==0
W=s.simplify(w*w*(Ka-Kr)); target=1-(1-p*z*z)*A**(-p)
assert s.simplify(W-target)==0
for pp in (0,1): assert s.simplify(W.subs(p,pp))==0
assert s.simplify(W.subs(p,2)-z**4/A**2)==0
# local 1+1 static scalar curvature, rho^2 R2
L=A**(p/2); N=s.sqrt(A); derivative=lambda f:A*s.diff(f,z)
R2=-2/(N*L)*derivative(derivative(N)/L)
B=s.symbols("B",positive=True)
assert s.simplify(s.simplify(s.simplify(R2).subs(A,B)-2*B**(-p)*(1-(2-p)*z*z)).subs(B,A))==0
for pp in (0,1,2):
 for zz in (s.Rational(1,4),s.Rational(1,2)):
  print('p,beta',pp,zz,'R2,W,Grr-Gtt',*[s.simplify(v.subs({p:pp,z:zz})) for v in (R2,W,Gr-Gt)])
# numerical optical derivative check away from center and boundary
for pp in (0.,.5,1.,1.5,2.):
 for zz in (.25,.5,.7):
  ww=lambda x:x/np.sqrt(1-x*x); a=lambda x:(1-x*x)**((3-pp)/2)
  h=1e-4; dw=lambda x:a(x)*(ww(x+h)-ww(x-h))/(2*h)
  kr=-a(zz)*(dw(zz+h)-dw(zz-h))/(2*h)/ww(zz)
  ka=(1-dw(zz)**2)/ww(zz)**2
  assert abs(ww(zz)**2*(ka-kr)-(1-(1-pp*zz**2)*(1-zz**2)**(-pp)))<2e-5
print('PASS')

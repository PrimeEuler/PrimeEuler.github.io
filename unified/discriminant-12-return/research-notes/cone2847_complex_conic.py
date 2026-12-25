"""Complexified confocal conic, ray-direction Mobius map, exact static response roots."""
import sympy as s
D,h,L,Z,w=s.symbols('D h L Z w', real=True)
i=s.I;x=h*(D**2-1);y=2*h*D;r=h*(D**2+1)
zp=x+i*y;zm=x-i*y
assert s.expand(zp-h*(D+i)**2)==0
assert s.expand(zm-h*(D-i)**2)==0
assert s.expand(zp*zm-r*r)==0
M=s.cancel(-zp/r)
assert s.simplify(M+(D+i)/(D-i))==0
assert s.simplify(M*s.conjugate(M))==1
# inverse chart of (D-i)/(D+i) is i(1+w)/(1-w)
assert s.cancel(((i*(1+w)/(1-w)-i)/(i*(1+w)/(1-w)+i))-w)==0
print('complex coordinates',s.factor(zp,extension=i),s.factor(zm,extension=i))
print('squared radius',s.factor(zp*zm),'complex null values D=+/-i')
print('focal ray complex direction',M,'Cayley disk coordinate (D-i)/(D+i)')
# real intersection and double-root at vertex for vertical line x=c
c=s.symbols('c',real=True)
print('vertical line intersections D roots',s.solve(x-c,D))
print('unity crossings D roots',s.solve(x,D))
# projective parametrization [x:y:w] = [h(U²-V²):2h UV:V²].
U,V=s.symbols('U V')
X=h*(U**2-V**2);Y=2*h*U*V;W=V**2
assert s.expand(Y**2-4*h*W*(X+h*W))==0
print('projective conic equation Y²=4hW(X+hW); infinity [1:0:0], double contact W=0')
# Prior static curvature quotient, before shared-frame cancellation
CA=(2*D**4*h**3-3*D**2*L**2*h+8*D**2*h**3+2*L**3+3*L**2*h-2*h**3)/3
CB=2*D*h*(D**4*h**2-6*D**2*L*h-6*D**2*h**2+3*L**2+6*L*h+5*h**2)/3
for C in [CA,CB]:
    P=s.Poly(C.subs({h:s.Rational(1,2),L:5}),D)
    R=s.nroots(P,maxsteps=100)
    print('raw C polynomial',P.as_expr(),'complex roots',R)
    phys=[z for z in R if abs(s.im(z))<1e-12 and 1<abs(float(s.re(z)))<11**.5]
    print('physical single-ray zeros',phys)
# exact residue identities at infinity / coefficient extraction, not physical contour samples
assert s.Poly(CA,D).coeff_monomial(D**4)==2*h**3/3
assert s.Poly(CB,D).coeff_monomial(D**5)==2*h**3/3
print('highest coefficients A/B both 2h³/3; Cauchy coefficient annihilates lower-degree nuisance')

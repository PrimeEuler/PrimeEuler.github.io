"""Cubic supported-face deformations: exact timing identifiability obstruction."""
import sympy as S
from cone2821_proper_radial_support import proper,h,D,L,p,y,A,B,C
from cone2822_proper_clock_stencil import coef,KP
a1,a2,a3,a4=S.symbols('a1 a2 a3 a4',real=True)
dp=S.Matrix([a1*p**3+a2*p*y*y+a3*p*p*y,a4*p**3])
# Opposing face shifted by -dp; endpoints/launch clock fixed. Flat first
# variation applies to small deformation independently of curvature.
u=S.Matrix([-1,0]);v=-S.Matrix([p,y])/(h*(1+D**2))
dl=S.factor(2*(u-v).dot(dp))
K=coef(dl).jacobian([a1,a2,a3,a4]).applyfunc(S.factor)
assert K.rank()==4
print('cubic deformation map on e2,e3,o2,o3',K,'det',S.factor(K.det()))
# Match full tidal high coefficients including redundant odd identity.
m=(K.inv()*KP).applyfunc(S.factor)
assert (K*m-KP).applyfunc(S.factor)==S.zeros(4,3)
print('deformation coefficients mimicking each curvature column',m)
res=S.factor(proper.subs({S.Symbol('U',real=True):0,S.Symbol('V',real=True):0})-dl.subs(dict(zip([a1,a2,a3,a4],m*S.Matrix([A,B,C]))),simultaneous=True))
assert coef(res)==S.zeros(4,1)
# Residual has only flat timing nuisance basis, so exact full ray-height degeneracy.
c0,c1,c2,c3=S.symbols('c0 c1 c2 c3')
num=S.Poly(S.cancel((1+D**2)*res),D)
assert num.degree()<=3
fit=S.solve(S.Poly(S.cancel((1+D**2)*(res-c0-c1*D-c2/(1+D**2)-c3*D/(1+D**2))),D).coeffs(),[c0,c1,c2,c3])
assert S.simplify(res-(c0+c1*D+c2/(1+D**2)+c3*D/(1+D**2)).subs(fit))==0
print('all-height equality after flat nuisance correction PASS; timing-only curvature quotient rank 0 with these cubic modes')
print('No assertion actual material generates these modes: support metrology or constitutive model required.')

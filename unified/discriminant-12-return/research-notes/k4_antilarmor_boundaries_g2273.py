import sympy as s
import numpy as np
from scipy.linalg import eigvals
z,w,e=s.symbols('z w e',real=True)
p=(z+1)*((z+1-w)**2+4*w*z)-e**2*(z+1-w)
D=s.discriminant(p,z)
assert s.expand(p-(z**3+(3+2*w)*z**2+(3+w*w-e*e)*z+(w-1)*(w-1+e*e)))==0
print('discriminant',s.factor(D))
for v in [.1,.05,.025,.0125]:
 roots=np.roots([float(c) for c in s.Poly(D.subs(e,v),w).all_coeffs()]); real=sorted(r.real for r in roots if abs(r.imag)<1e-8 and r.real>0)
 near=[np.sqrt(r) for r in real if 3<r<5]; print('epsilon',v,'low band',np.sqrt(1-v*v),1.,'principal',near,'scaled offsets',[(r-2)/v for r in near])
 assert len(near)==2
# Exact zero eigenvalue boundary at Omega=1: stiffness rank two for nonzero e, algebraic mult two.
assert s.factor(p.subs(w,1))==z*(z*z+5*z+4-e*e)
J=s.Matrix([[0,-1,0],[1,0,0],[0,0,0]]);Q=s.Matrix([[0,0,e],[0,0,0],[e,0,0]])
B=s.zeros(3).row_join(s.eye(3)).col_join((-s.eye(3)-J*J-Q).row_join(-2*J))
assert len(B.subs(e,s.Rational(1,20)).nullspace())==1
print('Omega=1 defective zero eigenvalue confirmed')
# canonical change r=h*Jmax/J at zero detuning, p_r=psi/(dr/dJ)
j,h,jmax,psi=s.symbols('j h jmax psi',positive=True)
r=h*jmax/j; pr=psi/s.diff(r,j)
assert s.simplify(s.diff(r,j)*s.diff(pr,psi))==1
print('local canonical chart',r,pr)
# exact separatrix delay for two seed actions at exact resonance
for f in [1e-2,1e-4,1e-6]:
 print('seed fraction',f,'scaled delay',np.arccosh(1/f),'log approximation',np.log(2/f))

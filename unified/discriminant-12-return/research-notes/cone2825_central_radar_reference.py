"""Central clock radial metrology comparator; independent known radial lengths.
This is standard radar vs proper distance in a static local geometry, not a
new coupling law. Antipodal averaging removes uniform acceleration.
"""
import sympy as S
from cone2821_proper_radial_support import A,B,C,U,V,phi,Xv,gam
from cone2824_support_deformation import K as sagmap
s=S.symbols('s',real=True)
x,y=S.symbols('x y',real=True);w=S.Matrix([x,y,0]);rho=S.sqrt(x*x+y*y)
# Along a nominal radial segment, Gauss lemma kills spatial metric term.
assert (gam.subs(dict(zip(Xv,s*w)),simultaneous=True)*w).applyfunc(S.simplify)==S.zeros(3,1)
rad=-rho*S.integrate(phi.subs(dict(zip(Xv,s*w)),simultaneous=True),(s,0,1))
assert S.simplify(rad+rho*((A*x*x+2*B*x*y+C*y*y)/6+(U*x+V*y)/2))==0
bias=S.symbols('kappa',real=True)
a=S.simplify((rad+rad.subs({x:-x,y:-y},simultaneous=True))/(2*rho)+bias)
assert S.simplify(a-(bias-(A*x*x+2*B*x*y+C*y*y)/6))==0
print('antipodal central-clock radar fractional excess',a)
# Each sample consists of antipodal roundtrip rays with known proper radial lengths.
# Two independent axial baselines x1,x2, two signed magnitudes y1,y2.
x1,x2,y1,y2=S.symbols('x1 x2 y1 y2',positive=True)
def even(X,Y):
    return S.simplify((a.subs({x:X,y:Y})+a.subs({x:X,y:-Y}))/2)
def odd(X,Y):
    return S.simplify((a.subs({x:X,y:Y})-a.subs({x:X,y:-Y}))/2)
AA=-6*(even(x2,y1)-even(x1,y1))/(x2*x2-x1*x1)
CC=-6*(even(x1,y2)-even(x1,y1))/(y2*y2-y1*y1)
BB=-3*odd(x1,y1)/(x1*y1)
assert S.simplify(AA-A)==0 and S.simplify(BB-B)==0 and S.simplify(CC-C)==0
print('exact recovery of all 3 curvature components with unknown common clock gain')
# Combine with sag-affected relay timing: known radial reference restores rank
# after quotienting arbitrary cubic mirror sag. Need independent support/target geometry.
from cone2822_proper_clock_stencil import KP
J=S.Matrix.vstack(*[S.Matrix([a.subs({x:X,y:Y})]).jacobian([A,B,C,bias]) for X,Y in [(1,2),(1,-2),(1,3),(2,2)]])
N=sagmap.row_join(S.zeros(4,1)).col_join(S.zeros(4,4).row_join(J[:,3:]))
T=KP.col_join(J[:,:3])
assert N.rank()==5 and N.row_join(T).rank()-N.rank()==3
print('joint timing/radial metrology quotient rank 3 despite 4 cubic sag modes and common radar clock gain')
# Unknown independent radial length errors give arbitrary per-sample offsets,
# hence cannot recover curvature without calibrated proper radial lengths.
N2=N.row_join(S.zeros(4,4).col_join(S.eye(4)))
assert N2.row_join(T).rank()==N2.rank()
print('unknown independent target radial errors destroy joint curvature identifiability; rank increment 0')

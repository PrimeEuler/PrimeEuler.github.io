"""Exact omnidirectional two-polarization rank for three cyclic planes.
Direction assumed known, static curvature, independent rigid reference
quotient per plane. No quantitative certified gain lower bound.
"""
import sympy as s
x,y,z=s.symbols('x y z')
def P(a,b):return (1+a)**2+3*(1+a)*(a-4)*b*b+6*b**4
F=[x*x+y*y+z*z-1,P(x,y),P(y,z),P(z,x)]
# Exact rational Groebner reductions in two independent term orders.
for order in ('grevlex','lex'):
    G=s.groebner(F,x,y,z,order=order,domain=s.QQ)
    print('exact rational order',order,'basis',list(G))
    assert list(G)==[s.Integer(1)]
# Degenerate factors of det for one plane: z*(1+x)*P(x,y).
# An axis direction has a plane normal parallel to k; det = +/-1 there.
# If exactly one coordinate vanishes, cyclic relabel to x=0,
# y,z nonzero; use local ordering (z,x,y), det=y(1+z)^3.
assert s.factor(y*(1+z)*P(z,0))==y*(z+1)**3
for val in (-1,1):
    print('axis normal',val,'det',val*P(0,0))
print('one-zero-coordinate determinant witness',s.factor(y*(1+z)*P(z,0)))
print('all real unit directions: at least one cyclic plane has rank two')

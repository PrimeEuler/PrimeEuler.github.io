"""Exact discriminant-12 branch geometry of the two static odd channels."""
import sympy as s
u,v,t=s.symbols('u v t',real=True)
H=u+v+1; C=u*u+v*v+u+v
F=3*C*C-H*H
assert s.discriminant(t*t-3,t)==12
assert s.expand(C*C+H*H-((u+1)**2+v*v)*(u*u+(v+1)**2))==0
for sig in (-1,1):
    # C=(sig/sqrt(3))*H defines a circle.
    h=-s.Rational(1,2)+sig/(2*s.sqrt(3))
    circle=(u-h)**2+(v-h)**2-s.Rational(2,3)
    assert s.simplify(s.expand(circle-C+sig*H/s.sqrt(3)))==0
    for pt in [(-1,0),(0,-1)]:assert s.simplify(circle.subs(dict(zip((u,v),pt))))==0
    print('branch',sig,'center',h,'radius squared',s.Rational(2,3))
h1=-s.Rational(1,2)+1/(2*s.sqrt(3))
h2=-s.Rational(1,2)-1/(2*s.sqrt(3))
assert s.simplify(2*(h1-h2)**2)==s.Rational(2,3)
# At common endpoints, line and circle tangent directions differ by pi/3;
# all three undirected tangent lines are equally spaced.
P=s.Matrix([-1,0])
normals=[s.Matrix([1,1]),P-s.Matrix([h1,h1]),P-s.Matrix([h2,h2])]
for i in range(3):
    for j in range(i):
        assert s.simplify(normals[i].dot(normals[j])**2/(normals[i].dot(normals[i])*normals[j].dot(normals[j])))==s.Rational(1,4)
print('three branch tangent lines meet at 60 degrees, at w=-1 and w=-i')
# Möbius coordinate z=(w+1)/(w+i)=X+iY.
# Im(z^3)=Y(3X^2-Y^2) and slopes +/-sqrt(3).
X,Y=s.symbols('X Y',real=True)
assert s.expand(s.im((X+s.I*Y)**3)-Y*(3*X*X-Y*Y))==0
print('Mobius caustic: Im(z^3)=0, six oriented rays; slopes 0,+sqrt(3),-sqrt(3), disc=12')
# Rational V4 sign action; no identification with arithmetic residue action is required.
for ec in (-1,1):
    for eh in (-1,1):
        assert s.expand(3*(ec*C)**2-(eh*H)**2-F)==0
print('independent sign changes preserve quadratic branch equation; arithmetic identification not inferred')

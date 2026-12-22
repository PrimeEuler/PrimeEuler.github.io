"""Exact geometric-optics control for opposing confocal parabolas.
Axial x, transverse y, incoming/outgoing direction (-1,0). No wave/metric claim.
"""
import sympy as S
from fractions import Fraction as F
from itertools import product
f,g,y,d=S.symbols('f g y D',positive=True)
P=S.Matrix([y*y/(4*f)-f,y]);Q=-g/f*P
assert S.simplify(Q[0]-(g-Q[1]**2/(4*g)))==0
assert S.simplify(P.dot(P)-(P[0]+2*f)**2)==0
assert S.simplify(Q.dot(Q)-(2*g-Q[0])**2)==0
n=S.Matrix([1,-y/(2*f)]);n2=S.Matrix([1,Q[1]/(2*g)])
assert S.simplify(n-n2)==S.zeros(2,1)
def reflect(v,n):return S.simplify(v-2*v.dot(n)/n.dot(n)*n)
u=S.Matrix([-1,0]);v=reflect(u,n)
assert S.simplify(v+P/(P[0]+2*f))==S.zeros(2,1)
assert reflect(v,n2)==u
assert S.simplify(v.dot(u).subs(y,2*f*d)-(d*d-1)/(d*d+1))==0
assert S.simplify(v[1].subs(y,2*f*d)+2*d/(d*d+1))==0
assert S.simplify(P[0].subs(y,2*S.sqrt(f*g))-(g-f))==0
# Route path length excess between axial planes; exact for appropriately clipped reflecting branches.
assert S.simplify(-P[0]+(P[0]+2*f)+(2*g-Q[0])+Q[0])==2*(f+g)
# Four-reflection stage with reversed focal-scale ratio restores transverse position.
assert S.simplify(-f/g*Q[1]-y)==0
print('symbolic common focus, crossings, reflection, relay, axial projection and path-length identities PASS')
def dot(a,b):return sum(v*w for v,w in zip(a,b))
def R(v,n):return tuple(x-2*dot(v,n)/dot(n,n)*z for x,z in zip(v,n))
def mirror(f,g,Y):
    p=(Y*Y/(4*f)-f,Y)
    q=tuple(-g/f*z for z in p)
    a=(F(1),-Y/(2*f));b=(F(1),q[1]/(2*g))
    v=R((F(-1),F(0)),a)
    assert v==tuple(-z/(p[0]+2*f) for z in p) and R(v,b)==(F(-1),F(0))
    assert q[0]==g-q[1]**2/(4*g)
    assert -p[0]+(p[0]+2*f)+(2*g-q[0])+q[0]==2*(f+g)
    return q[1],v
N=0
for f,g,D,sgn in product([F(1,4),F(1,2),F(3,4)],[F(1,4),F(1,2),F(3,4)],[F(1,4),F(1,2),F(1),F(2),F(3)],[-1,1]):
    Y=sgn*2*f*D
    y1,v=mirror(f,g,Y);y2,_=mirror(g,f,y1)
    assert y2==Y and -v[0]==(D*D-1)/(D*D+1)
    N+=1
print(N,'exact rational two-stage ray map controls PASS (algebraic, branch visibility not asserted)')
for h in (F(1,2),F(1,4)):
    print('equal grid h',h,'unity transverse',2*h,'single pair excess',4*h,'two pair excess',8*h)
for D in (F(1,2),F(1),F(2)):
    print('D',D,'axial cosine',(D*D-1)/(D*D+1),'abs transverse',2*D/(D*D+1))

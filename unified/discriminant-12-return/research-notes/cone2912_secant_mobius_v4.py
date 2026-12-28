"""Möbius Klein-four on cubic caustic and exact finite-secant reduction."""
import sympy as s
X,Y,u,v=s.symbols('X Y u v',real=True)
w=u+s.I*v;z=(w+1)/(w+s.I)
# Factor locus is three projective lines through z=0 / infinity. Independent sign actions on z.
P=Y*(3*X*X-Y*Y)
maps={1:(1,1),5:(1,-1),7:(-1,1),11:(-1,-1)}
for a,(ex,ey) in maps.items():
    assert s.expand(P.subs({X:ex*X,Y:ey*Y},simultaneous=True)-ey*P)==0
    for b,(fx,fy) in maps.items():assert maps[(a*b)%12]==(ex*fx,ey*fy)
print('explicit group isomorphism units mod 12 -> sign group on caustic chart:',maps)
# This is a selected isomorphism; no equivariance of the full detector or lattice is implied.
inv=lambda zz:(1-s.I*zz)/(zz-1)
assert s.cancel(inv(z)-w)==0
assert s.cancel(inv(s.conjugate(z))-(-1-s.I-s.I*s.conjugate(w)))==0
print('conjugation in z chart -> reflection w -> -1-i-i conjugate(w), i.e. H=0')
print('negation in z chart -> involution',s.factor(s.cancel(inv(-z))))
# secant cubic factors
m,h,L=s.symbols('m h L')
A=m+1;B=m+s.I
f=A*(A*A+h);g=B*(B*B+h)
HH=(L*B**3-A**3)/(A-L*B)
assert s.cancel((f-L*g).subs(h,HH))==0
print('generic rank-one pair with f/g=L real and g!=0: d^2=(L B^3-A^3)/(A-L B)')
# Exceptional denominator A=L B with f=L g implies A^3=L B^3.
# B cannot be zero there (A-B=1-i). Hence L(L^2-1)=0. L=1 impossible.
for ell,mid in [(0,-1),(-1,-(1+s.I)/2)]:
    assert s.simplify((A-ell*B).subs(m,mid))==0
    assert s.simplify((f-ell*g).subs(m,mid))==0
print('denominator exceptions: L=0,m=-1; L=-1,m=-(1+i)/2; arbitrary d^2 subject to g!=0')
# g=0: B=0 or h=-B²; independ. f=0 case covered G2909.
assert s.expand(g-(m+s.I)*(h+(m+s.I)**2))==0
print('g=0 rank-one exceptions: m=-i or d²=-(m+i)², f!=0')
# In the infinitesimal limit h=0, ratio becomes (A/B)^3; real iff cubic caustic.
assert s.cancel((f/g).subs(h,0)-(A/B)**3)==0
print('as d -> 0, finite secant condition limits to Im(((w+1)/(w+i))^3)=0')

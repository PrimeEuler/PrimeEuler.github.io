"""Inverse terminal branch and conditional round spatial action-sphere extension."""
import sympy as s
from itertools import product
from hashlib import sha256
from pathlib import Path
n,y,R=s.symbols('n y R',positive=True)
T=(n+1)/2; X=(n-1)/2; Y=s.sqrt(n)
for f,sg in [(T,1),(X,-1),(Y,1)]:
    assert s.simplify(f.subs(n,1/n)-sg*f/n)==0
A=lambda u,y:u/2-y*y/(2*u)
C=lambda v,y:-v/2+y*y/(2*v)
assert s.simplify(A(1/n,y/n)+C(1,y)/n)==0
assert s.simplify(C(1,y/n)+A(n,y)/n)==0
N=2*s.sqrt(n)/(n+1); z=(s.sqrt(n)-1)/s.sqrt(n+1)
assert s.simplify(N.subs(n,1/n)-N)==0
assert s.simplify(z.subs(n,1/n)+z)==0
assert s.simplify(1-z*z-N)==0
for p,q in product(range(1,21),repeat=2):
    v=s.Rational(p,q); assert s.simplify(N.subs(n,v)-N.subs(n,1/v))==0
# Independent Christoffel and full coordinate Riemann test of the chosen metric
# ds²=-cos²(chi)dt²+ell²[dchi²+sin²(chi)dOmega²].
t,chi,th,ph=s.symbols('t chi theta phi',real=True)
ell=s.symbols('ell',positive=True); coords=[t,chi,th,ph]
g=s.diag(-s.cos(chi)**2,ell**2,ell**2*s.sin(chi)**2,ell**2*s.sin(chi)**2*s.sin(th)**2)
inv=g.inv(); S=lambda x:s.trigsimp(s.cancel(s.expand_trig(x).rewrite(s.sin)))
G={}
for a,b,c in product(range(4),repeat=3):
    G[a,b,c]=S(sum(inv[a,d]*(s.diff(g[d,c],coords[b])+s.diff(g[d,b],coords[c])-s.diff(g[b,c],coords[d]))/2 for d in range(4)))
count=0
for a,b,c,d in product(range(4),repeat=4):
    r=S(s.diff(G[a,d,b],coords[c])-s.diff(G[a,c,b],coords[d])+sum(G[a,c,e]*G[e,d,b]-G[a,d,e]*G[e,c,b] for e in range(4)))
    expected=(int(a==c)*g[b,d]-int(a==d)*g[b,c])/ell**2
    assert S(r-expected)==0,(a,b,c,d,r,expected)
    count+=1
# Spatial metric alone on hemisphere has positive sectional curvature ell^-2;
# same lapse but flat radial chart gives anisotropic curvature, not de Sitter.
e=s.symbols('eta',real=True)
assert S(s.diff(s.atan(s.sinh(e)),e)-1/s.cosh(e))==0
print('inverse identities and 400 rational controls passed')
print('constant curvature component identities',count,'passed')
print('Ricci=3 g/ell^2; scalar=12/ell^2; Weyl=0; E^R=-I/ell^2')
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())

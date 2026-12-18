"""Exact confocal half/quarter grids and a conditional response overlay."""
import sympy as S
from fractions import Fraction as F
from pathlib import Path
import json
h,y,d=S.symbols('h y d',positive=True)
xA=y*y/(4*h)-h
xR=-xA
# Squared distance to origin equals squared distance to corresponding
# directrix x=-2h or x=+2h; domain automatically gives nonnegative distance.
assert S.simplify(xA*xA+y*y-(xA+2*h)**2)==0
assert S.simplify(xR*xR+y*y-(xR-2*h)**2)==0
assert S.simplify(xA.subs(y,2*h*d)-h*(d*d-1))==0
assert S.simplify(xR.subs(y,2*h*d)+h*(d*d-1))==0
assert S.simplify(xA.subs({h:h/2,y:y/2})-xA/2)==0
assert S.simplify(xR.subs({h:h/2,y:y/2})-xR/2)==0
print('common focus, signed gap and exact half-to-quarter similarity PASS')
for n in (9,4,3,2,1):
    print('n',n,'normalized signed xA/h',F(1,n)-1,'half-grid xA',F(1,2)*(F(1,n)-1),'quarter-grid xA',F(1,4)*(F(1,n)-1))
# Conditional identification y=2h D; the sign change follows, not a new
# independent derivation of D. Exact outward decimal interval arithmetic.
pts={}
for name in ('cone2738_extended_points_results.txt','cone2742_crossing_points_results.txt'):
    for l in Path(name).read_text().splitlines():
        r=json.loads(l,parse_float=F);pts[r['t']]=r['D']
for t in (F('1.064'),F('1.085')):
    lo,hi=pts[t]
    for h in (F(1,2),F(1,4)):
        x=(h*(lo*lo-1),h*(hi*hi-1))
        assert x[1]<0 if t==F('1.064') else x[0]>0
        print('t',float(t),'h',float(h),'conditional xA interval',[float(v) for v in x])
# Projection no-go: P/2=R W with R a fixed or varying Hilbert contraction
# implies D<=1, contradicted at 1.085. At unity, saturation means W is in
# eigenspace with R*R=1; scalar norm equality alone does not establish this.
assert pts[F('1.085')][0]>1
print('contractive projection identification of D excluded at t=1.085')

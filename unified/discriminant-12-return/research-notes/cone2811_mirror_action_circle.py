"""Exact mirror steering / AM-GM action-circle correspondence and smoothed-root accounting."""
import sympy as S
from fractions import Fraction as F
from math import ceil
from pathlib import Path
import json
D,n,h,y,m=S.symbols('D n h y m',positive=True)
chi=(D**2-1)/(D**2+1);eta=2*D/(D**2+1)
assert S.simplify(chi**2+eta**2)==1
c=S.simplify(chi.subs(D,1/S.sqrt(n)));z=S.simplify(eta.subs(D,1/S.sqrt(n)))
assert S.simplify(c-(1-n)/(1+n))==0 and S.simplify(z-2*S.sqrt(n)/(1+n))==0
assert S.simplify(((n+1)*c/2)**2+((n+1)*z/2)**2-((n+1)/2)**2)==0
assert S.simplify(4*chi**2/(1-chi)**2-(D**2-1)**2)==0
# Same-parabola focal secant line x=m y, root product -4h².
assert S.Poly(y*y-4*h*(h+m*y),y).nth(0)==-4*h*h
assert S.simplify((-y+4*h*h/y)*y)==4*h*h-y*y
print('exact mirror steering circle at D=1/sqrt(n), diameter n+1; secant flip/reciprocal coincidence at unity PASS')
for N in (1,2,3,4,9,16):
    print('n',N,'axial normalized',F(1-N,1+N),'circle axial',F(1-N,2),'transverse squared',N,'radius',F(N+1,2))
def up(x,n=12):return float(F(ceil(x*10**n),10**n))
raw={(x['H'],x['k']):x for x in map(lambda z:json.loads(z,parse_float=F),Path('cone2806_folded_displacement_results.txt').read_text().splitlines())}
for p in map(lambda z:json.loads(z,parse_float=F),Path('cone2810_smoothed_uniqueness_results.txt').read_text().splitlines()[1:]):
    if not p['pass_']:continue
    r=raw[p['H'],p['k']]
    X=r['geometry']['x_A_over_h']
    o=r['folded']['local']
    # Raw zero must lie within the averaging window at a smoothed zero by continuity.
    out=dict(H=float(p['H']),k=float(p['k']),smoothed_root_error=up(o+p['halfwidth']),
             raw_root_error=float(o))
    # Conditional ideal optical steering at raw zero only; no actual mirrors inserted.
    if X<1:
        c=X/(2-X)
        # asin c <= c/(1-c) for c in [0,1); radians upper.
        out['raw_steering_abs_cos_upper']=up(c)
        out['raw_angle_from_transverse_rad_upper']=up(c/(1-c))
    print(json.dumps(out),flush=True)

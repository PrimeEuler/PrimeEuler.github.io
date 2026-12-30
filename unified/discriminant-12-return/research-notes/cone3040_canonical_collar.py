"""Embed the separated homogeneous-chart collar in the canonical chart cube.
Right-i swap is the audited involution F(x,y,z)=(-y/z,x/z,-1/z)."""
from cone2988_stationary_krawczyk import I,S
from cone3030_parametric_branches import cen
from fractions import Fraction as F
import json
from pathlib import Path
def pt(x):return I.raw(x)
def swap(q):
    x,y,z,t=q;assert z.a*z.b>0
    return [-y/z,x/z,-I(1)/z,t]
def inc(a,r):return I.raw(a.a-r,a.b+r)
def within(a,b):return b.a<=a.a<=a.b<=b.b
B=json.loads(Path('cone3037_wide_parametric_boxes.json').read_text())
orig=[pt(v) for v in cen[3:7]]
canon=swap(orig);r=S>>26
Q=[inc(v,r) for v in canon];back=swap(Q)
H=[inc(v,S>>25) for v in orig]
assert all(within(a,b) for a,b in zip(back,H))
assert all(-S<=q.a<=q.b<=S for q in Q)
root=swap([inc(v,r) for v,r in zip(orig,B['separated']['radii'][:4])])
assert all(within(a,b) for a,b in zip(root,Q))
print('canonical separated center 2^-160 intervals',[(v.a,v.b) for v in canon])
print('center approx',*[float(v.mid()) for v in canon])
print('canonical radius',float(F(r,S)),'homogeneous radius',float(F(S>>25,S)))
print('inverse image within homogeneous collar; image of full parametric root box inside canonical collar; all inside chart domain')
print('aligned canonical radius',float(F(S>>27,S)),'inward t one sided')

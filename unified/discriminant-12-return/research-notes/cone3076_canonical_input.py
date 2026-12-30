"""Move the separated branch's exact parametric box and frozen frame directly to canonical chart2."""
from cone3042_residual_hessian import *
from pathlib import Path
import json
face=False;name='separated'
T,K=loadT(face);q0=qcenter(face);rad=boxes[name]['radii'];W=I.raw(*boxes['common'])
Q=[I.raw(a.a-h,a.a+h) for a,h in zip(q0[:4],rad[:-1])]
def swap(q):
    x,y,z,t=q;assert z.a*z.b>0
    return [-y/z,x/z,-I(1)/z,t]
CQ=swap(Q);cc=swap(q0[:4])
assert all(-S<=x.a<=x.b<=S for x in CQ)
# A(canonical) = A(homogeneous) diag(1,1,-1,-1) (G3019 symmetry).
T2=[[v if i<2 else -v for v in row] for i,row in enumerate(T)]
lam=I.raw(cen[7]-rad[-1],cen[7]+rad[-1])
inp=''.join(ipt(x)+'\n' for x in CQ+[W])+''.join(ipt(v.r)+' '+ipt(v.i)+'\n' for row in T2 for v in row)+ipt(lam)+'\n'
Path('cone3076_separated_input.txt').write_text(inp)
Path('cone3076_canonical_root.json').write_text(json.dumps({'canonical_root_box':[[z.a,z.b] for z in CQ],'canonical_center_box':[[z.a,z.b] for z in cc]},indent=2)+'\n')
print('canonical root box',[[float(F(z.a,S)),float(F(z.b,S))] for z in CQ])
print('canonical max center displacement',float(F(max((a-b).absup() for a,b in zip(CQ,cc)),S)))

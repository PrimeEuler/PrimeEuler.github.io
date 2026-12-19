"""Reassemble the exact-decimal contiguous orientation and root certificates."""
import json
from fractions import Fraction as F
from pathlib import Path
def rows(name,prefix):
    return [json.loads(l[l.index('{'):],parse_float=F) for l in Path(name).read_text().splitlines() if any(l.startswith(p+'{') for p in prefix)]
def cover(rs,a,b):
    assert rs and rs[0]['a']==F(a) and rs[-1]['b']==F(b)
    assert all(r['a']<r['b'] for r in rs)
    assert all(x['b']==y['a'] for x,y in zip(rs,rs[1:]))
orientation=rows('cone2754_signed_hinge_cover_results.txt',['pass ']);cover(orientation,'1.064','1.085')
assert all(r['oriented_sin'][0]>F('0.3008') and r['Wnorm'][0]>F('0.0097') for r in orientation)
print('orientation:',len(orientation),'slabs, sin lower >.3008, nonzero A,R at unity')
signed=rows('cone2755_unity_signed_derivative_results.txt',['pass ']);cover(signed,'1.07','1.075')
assert all(r['F_s_lower']>0 for r in signed)
print('signed F_s positive on [1.07,1.075]')
root=rows('cone2758_root_transversality_results.txt',['pass ','no root '])
cover(root,'1.07','1.08')
assert all(r['status']=='no root' or r['root_radial_margin']>0 for r in root)
print('root transversality [1.07,1.08]:',len(root),'slabs')
new=rows('cone2760_improved_unity_results.txt',['pass ','no root '])
cover(new,'1.08','1.085')
assert all(r['status']=='no root' and r['sign']==1 or r['status']=='pass' and r['root_radial_margin']>0 for r in new)
print('root transversality or positive exclusion [1.08,1.085]:',len(new),'slabs')
post=rows('cone2761_postunity_cover_results.txt',['positive '])
cover(post,'1.085','1.10')
assert all(r['status']=='no root' and r['sign']==1 and r['rad'][0]>r['Wnorm'][1] for r in post)
print('root-free positive [1.085,1.10]:',len(post),'slabs, radial separation lower',float(min(r['rad'][0]-r['Wnorm'][1] for r in post)))
points=rows('cone2760_improved_unity_results.txt',['point '])+rows('cone2762_unity_bracket_results.txt',[''])
lo=max(r['t'] for r in points if r['D'][1]<1)
hi=min(r['t'] for r in points if r['D'][0]>1)
assert F('1.064')<=lo<hi<=F('1.08')
# Prior monotonicity [1,1.07], no zeros at apex. At every root beyond 1.07
# signed F is differentiable with strictly positive slope or root excluded.
# A compact root set with each isolated upward crossing has at most one root.
print('exactly one unity root on [1,1.10], in',str(float(lo)),str(float(hi)))

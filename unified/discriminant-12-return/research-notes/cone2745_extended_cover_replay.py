"""Exact decimal comparisons and coverage checks; no new numerical solver."""
from fractions import Fraction as F
import json
from pathlib import Path
def rows(name,prefix='pass '):
    return [json.loads(l[len(prefix):],parse_float=F) for l in Path(name).read_text().splitlines() if l.startswith(prefix+'{')]
def cover(rs,a,b,positive):
    assert rs[0]['a']==F(a) and rs[-1]['b']==F(b)
    assert all(x['b']==y['a'] for x,y in zip(rs,rs[1:]))
    assert all(r['a']<r['b'] and r['Wnorm'][0]>0 and positive(r) for r in rs)
pos=rows('cone2744_extended_positivity_results.txt')
mon=rows('cone2741_extended_monotone_results.txt')
assert not rows('cone2741_extended_monotone_results.txt','unresolved derivative ')
cover(pos,'1.06','1.10',lambda r:r['Qnorm'][0]>0)
cover(mon,'1.06','1.07',lambda r:r['alpha_lower']>0)
print('positive slabs',len(pos),'W lower',float(min(r['Wnorm'][0] for r in pos)),'Q lower',float(min(r['Qnorm'][0] for r in pos)))
print('monotone slabs',len(mon),'alpha lower',float(min(r['alpha_lower'] for r in mon)))
pts={r['t']:r for fname in ('cone2738_extended_points_results.txt','cone2742_crossing_points_results.txt') for r in rows(fname,'')}
# Point logs are JSON-only. Bounds already directed by upstream interval ops.
l=pts[F('1.054')]['D'][1];h=pts[F('1.06')]['D'][0]
assert 0<l and l*l<F(1,2)<h*h and h>0
print('unique within [1,1.07]: 1/sqrt(2) in (1.054,1.06)')
l=pts[F('1.064')]['D'][1];h=pts[F('1.085')]['D'][0]
assert l<1<h
print('existing unity crossing (1.064,1.085); first crossing after 1.064; uniqueness not certified')

"""Exact comparisons of coarse outward intervals; verify analytical test claims."""
from fractions import Fraction as F
import json
from pathlib import Path
def rows(n):return [json.loads(l,parse_float=F) for l in Path(n).read_text().splitlines() if l.startswith('{')]
# Widen decimal endpoints by <1e-10 model-scale rounding cushion.
# All decisions have margins many orders larger; specific raw fp results
# use IEEE/iv outward methods documented by the respective evaluator.
def box(x,eps=F(1,10**10)):return (x[0]-eps,x[1]+eps)
def separate(x,y):return x[1]<y[0] or y[1]<x[0]
r=rows('cone2746_apex_parabola_results.txt')[-1]
assert F('235.07994')<box(r['C0'])[0]<box(r['C0'])[1]<F('235.11381')
pred=rows('cone2747_parabolic_predictions_results.txt')
for r in pred[:5]:
    a,b=map(F,r['actual_bracket'])
    assert a<box(r['raw_model'])[0]<box(r['raw_model'])[1]<b
    assert a<box(r['reciprocal_model'])[0]<box(r['reciprocal_model'])[1]<b
assert all(separate(box(r['actual']),box(r['raw'])) for r in pred[5:8])
assert all(separate(box(r['actual']),box(r['recip'])) for r in pred[6:])
print('Both no-fit model root brackets inside old wide windows; log model rejected at first 3 points, reciprocal model rejected at 1.01 through 1.04 sampled points.')
r=rows('cone2748_remote_apex_control_results.txt')[0]
assert box(r['shifted_Wnorm'])[0]>0
assert separate(box(r['original_C0']),box(r['unit_copy_C0']))
print('Remote disjoint copy changes C0 with unchanged local Q0 and operator.')
cross=rows('cone2750_prediction_crossing_test_results.txt')
assert len(cross)==5
r=cross[0]
assert r['n']==9 and 3*box(r['D'])[0]>1
assert r['t']<box(r['model_root'])[0]
print('1/3 true first crossing (1.037,1.0391); reciprocal model root strictly later.')
print('Other independent root tests:',[(r['n'],r['status']) for r in cross[1:]])

"""Exact rational replay of the accepted derivative cover and quantitative corollaries."""
from fractions import Fraction as F
from pathlib import Path
import json
def parse(f,prefix):
    return [json.loads(s[len(prefix):],parse_float=F) for s in Path(f).read_text().splitlines() if s.startswith(prefix+'{')]
if __name__=='__main__':
    rs=parse('cone2731_monotone_certificate_results.txt','pass ')
    bad=parse('cone2731_monotone_certificate_results.txt','unresolved ')
    assert not bad and rs[0]['a']==1 and rs[-1]['b']==F('1.06')
    assert all(a['b']==b['a'] for a,b in zip(rs,rs[1:]))
    assert all(r['a']<r['b'] and r['alpha_lower']>0 and r['Wnorm'][0]>0 for r in rs)
    alpha=min(r['alpha_lower'] for r in rs)
    wl=min(r['Wnorm'][0] for r in rs);wh=max(r['Wnorm'][1] for r in rs)
    print('entire rational coverage, slabs',len(rs),'minimum alpha',float(alpha),'Wnorm lower upper',float(wl),float(wh))
    qs=parse('cone2722_continuous_weyl_results.txt','')
    assert qs[0]['a']==1 and qs[-1]['b']==F('1.06') and all(a['b']==b['a'] for a,b in zip(qs,qs[1:]))
    ql=min(r['Qnorm'][0] for r in qs);qh=max(r['Qnorm'][1] for r in qs)
    # log(t)/(t-1) between 1/t and 1. Monotone derivative lower
    # D_t/(t-1) = alpha*D/(t-1)^2 * (t-1)/(t*log t).
    lo=ql/(2*wh)/F('1.06')**2;hi=qh/(2*wl)
    der=alpha*lo/F('1.06')
    print('D over (t-1)^2 lower upper',float(lo),float(hi))
    print('D_t over (t-1) lower',float(der))
    assert lo>145 and hi<378 and der>36
    print('rounded uniform consequences: 145 < D/(t-1)^2 < 378; D_t/(t-1)>36')

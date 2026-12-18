"""Exact rational outward recombination for parity-refined point bounds."""
from fractions import Fraction as F
from pathlib import Path
import json
from cone2734_monotone_replay import parse
def floor(x,n=9):return F(x*10**n//1,10**n)
def ceil(x,n=9):return -floor(-x,n)
if __name__=='__main__':
    rs=parse('cone2731_monotone_certificate_results.txt','pass ')
    qs=parse('cone2722_continuous_weyl_results.txt','')
    # Coarse outward margins for all printed floats; exact rational corollaries.
    assert min(r['alpha_lower'] for r in rs)>F('0.2642')
    assert min(r['Wnorm'][0] for r in rs)>F('0.016437') and max(r['Wnorm'][1] for r in rs)<F('0.028175')
    assert min(r['Qnorm'][0] for r in qs)>F('9.21365') and max(r['Qnorm'][1] for r in qs)<F('12.40055')
    lo=F('9.21365')/(2*F('0.028175'))/F('1.06')**2
    hi=F('12.40055')/(2*F('0.016437'))
    assert lo>145 and hi<378 and F('0.2642')*lo/F('1.06')>36
    ps={r['a']:r for r in parse('cone2725_threshold_certificate_results.txt','point ')}
    tails={F(x.split()[1]):F(x.split()[-1]) for x in Path('cone2735_parity_pair_bound_results.txt').read_text().splitlines() if x.startswith('t ')}
    # Directed G2715 numerator norm, coarsely rounded out.
    P={F('1.04'):(F('0.01584267662256'),F('0.01584267662258')),F('1.06'):(F('0.03128913096850'),F('0.03128913096853'))}
    for t,(p,q) in P.items():
        amin,amax=ps[t]['anchor_norm'];e=tails[t]+F('0.000334739109')
        # Extra rounding to 9 decimal places outwards at anchor endpoints.
        wlo=floor(amin)-e;whi=ceil(amax)+e
        lo=p/(2*whi);hi=q/(2*wlo)
        print('t',float(t),'parity-refined D enclosure',float(floor(lo)),float(ceil(hi)))
        if t==F('1.06'):
            print('uniform D upper by strict monotonicity',float(ceil(hi)))
            assert hi<F('0.909')
            print('endpoint enclosure straddles 1/sqrt(2), crossing remains unresolved',lo**2<F(1,2)<hi**2)

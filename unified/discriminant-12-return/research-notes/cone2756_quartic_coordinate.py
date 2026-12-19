"""Directed already-certified G2687-88 second jet in reciprocal coordinate."""
from pathlib import Path
import json
from fractions import Fraction as F
from mpmath import iv
from cone2715_local_interval import I as rat
from cone2716_reference_interval import fromiv
iv.dps=40
def ibox(lo,hi):return iv.mpf([lo,hi])
def pair(v):
    x=fromiv(v);return [float(x.l),float(x.h)]
def main():
    r=[json.loads(l) for l in Path('cone2746_apex_parabola_results.txt').read_text().splitlines() if l.startswith('{')][-1]
    C=ibox(*r['C0']);W=[ibox(lo,hi) for lo,hi in zip(*r['apex_vec'])];wn=ibox(*r['Wnorm']);e=iv.mpf(r['tail'])
    k=[rat(F(243,800)),rat(F(243,50)),rat(F(-4131,800))]
    dot=sum(x*y for x,y in zip(W,k));cap=e*iv.sqrt(sum(x*x for x in k))
    dot+=iv.mpf([-cap.b,cap.b])
    p=12+dot/wn**2
    ke=-rat(F(677,180))-6-p/2
    ku=ke-3
    assert ku.a>0
    print(json.dumps(dict(p=pair(p),epsilon_quartic=pair(ke),reciprocal_quartic=pair(ku))),flush=True)
    for n in (9,4,3,2,1):
        z=1/(iv.sqrt(n)*C)
        # Solve z=u²+k_u u⁴ for positive u.
        u=iv.sqrt(2*z/(1+iv.sqrt(1+4*ku*z)))
        print(json.dumps(dict(n=n,quartic_model_t=pair(1/(1-u)))),flush=True)
    for r in [json.loads(l) for l in Path('cone2747_parabolic_predictions_results.txt').read_text().splitlines() if l.startswith('{') and '"t"' in l]:
        t=iv.mpf(r['t']);u=1-1/t
        model=C*u**2*(1+ku*u**2)
        Y=ibox(*r['actual'])
        disjoint=bool(Y.b<model.a or Y.a>model.b)
        print(json.dumps(dict(t=r['t'],quartic_model=pair(model),actual=r['actual'],disjoint=disjoint)),flush=True)
    print('coefficient is a directed asymptotic jet, not a uniform finite-time remainder theorem')
if __name__=='__main__':main()

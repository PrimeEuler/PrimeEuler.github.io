"""No-fit crossing predictions from the certified apex and direct point tests."""
import json
from fractions import Fraction as F
from pathlib import Path
from mpmath import iv
from cone2715_local_interval import data,I as rat
from cone2716_reference_interval import init,fromiv,I
from cone2738_extended_points import cert
def pair(x):
    k=fromiv(x);return [float(k.l),float(k.h)]
def coef():
    r=[json.loads(l,parse_float=F) for l in Path('cone2746_apex_parabola_results.txt').read_text().splitlines() if l.startswith('{')][-1]
    return iv.mpf([rat(r['C0'][0]).a,rat(r['C0'][1]).b])
def main():
    C=coef()
    br={9:('1.037','1.040'),4:('1.045','1.050'),3:('1.048','1.055'),2:('1.054','1.060'),1:('1.064','1.085')}
    for n,(a,b) in br.items():
        z=1/(iv.sqrt(iv.sqrt(n))*iv.sqrt(C))
        raw=pair(iv.exp(z));recip=pair(1/(1-z))
        assert F(a)<F(str(raw[0]))<F(str(raw[1]))<F(b)
        assert F(a)<F(str(recip[0]))<F(str(recip[1]))<F(b)
        print(json.dumps(dict(n=n,raw_model=raw,reciprocal_model=recip,actual_bracket=[a,b])),flush=True)
    D=data();J=96;fs=init(J)
    for t in map(F,('1.005','1.01','1.02','1.03','1.04')):
        r=cert(t,J,fs,D)
        s=iv.log(rat(t));u=1-1/rat(t)
        v=iv.mpf([r['D'][0],r['D'][1]])
        raw=C*s*s;rec=C*u*u
        row=dict(t=float(t),actual=r['D'],C_s=pair(v/s**2),C_u=pair(v/u**2),
                 raw=pair(raw),recip=pair(rec),raw_disjoint=bool(v.b<raw.a or v.a>raw.b),
                 reciprocal_disjoint=bool(v.b<rec.a or v.a>rec.b))
        print(json.dumps(row),flush=True)
if __name__=='__main__':main()

"""No local-grid-only determination of C0: distant disjoint initial copy."""
import json
from fractions import Fraction as F
import numpy as np
from cone2716_reference_interval import init
from cone2738_extended_points import ref_tail
from cone2737_euclidean_shell import ru,mul,add
from cone2746_apex_parabola import apex,C0,pair,norm_inflate,inflate
def main():
    J=96;fs=init(J);A=apex(J,fs);B=apex(J,fs,shift=True)
    e=ru(ref_tail(J,F(1)))
    e2=add(e,e)
    Bnorm=norm_inflate(B,e)
    assert Bnorm.l>0
    c=C0(A,e)
    d=C0(A+B,e2)
    # Test extra amplitudes only if unit copy has not separated enclosures.
    print('shift by pi, same bump; E0 supports disjoint; Q0 unchanged; all principal speeds unchanged')
    print(json.dumps(dict(J=J,shifted_W=[inflate(B,e).l.tolist(),inflate(B,e).h.tolist()],shifted_Wnorm=pair(Bnorm),original_C0=pair(c),unit_copy_C0=pair(d),disjoint=bool(c.h<d.l or d.h<c.l))),flush=True)
    for a in (2,4):
        d=C0(A+(a*a)*B,add(e,mul(a*a,e)))
        print(json.dumps(dict(amplitude=a,C0=pair(d),disjoint=bool(c.h<d.l or d.h<c.l))),flush=True)
if __name__=='__main__':main()

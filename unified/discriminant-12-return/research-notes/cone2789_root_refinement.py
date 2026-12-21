"""New directed J96 center anchors with refined G2759 shell quadrature."""
import json
from fractions import Fraction as F
from cone2715_local_interval import data
from cone2716_reference_interval import init
from cone2759_real_phase_tail import value_cap
import cone2760_improved_unity as U
if __name__=='__main__':
    J=96;fs=init(J);D=data()
    for t in map(F,('1.06555','1.0656','1.0789')):
        U.P.cap=lambda t,j:value_cap(t,j,32)
        row=U.P.cert(t,J,fs,D,Jshell=512)
        print(json.dumps(row),flush=True)

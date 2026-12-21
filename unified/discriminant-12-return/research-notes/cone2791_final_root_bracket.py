"""New lower point and refined upper point; retain G2763 uniqueness theorem."""
from fractions import Fraction as F
from cone2715_local_interval import data
from cone2716_reference_interval import init
from cone2759_real_phase_tail import value_cap
import cone2760_improved_unity as U
import json
if __name__=='__main__':
    J=96;fs=init(J);D=data()
    U.P.cap=lambda t,j:value_cap(t,j,64)
    out=[]
    for t in map(F,('1.065575','1.0789')):
        row=U.P.cert(t,J,fs,D,Jshell=512)
        print(json.dumps(row),flush=True);out.append(row)
    assert out[0]['D'][1]<1 and out[1]['D'][0]>1

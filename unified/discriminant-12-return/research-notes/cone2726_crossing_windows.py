"""Intermediate value threshold windows, and directed apex coefficient.
Requires continuous denominator coverage (G2722). Crossings not uniqueness.
"""
import json
from fractions import Fraction as F
from cone2715_local_interval import data
from cone2716_reference_interval import init
from cone2722_continuous_weyl import slab
from cone2725_threshold_certificate import cert
if __name__=='__main__':
    J=64;fs=init(J);D=data()
    row=slab(F(1),F(1),J,fs,D);print('apex',json.dumps(row),flush=True)
    for t in map(F,('1.035','1.045','1.05','1.052')):
        row=cert(t,t,J,fs,D);print('point',json.dumps(row),flush=True)

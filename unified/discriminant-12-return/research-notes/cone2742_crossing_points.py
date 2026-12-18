"""Directed tighter point brackets with enlarged Euclidean shell bound."""
from fractions import Fraction as F
import json
from cone2715_local_interval import data
from cone2716_reference_interval import init
from cone2738_extended_points import cert
if __name__=='__main__':
    D=data();J=96;fs=init(J)
    for t in map(F,('1.054','1.055','1.0575','1.064','1.065','1.066','1.083','1.084')):
        print(json.dumps(cert(t,J,fs,D)),flush=True)

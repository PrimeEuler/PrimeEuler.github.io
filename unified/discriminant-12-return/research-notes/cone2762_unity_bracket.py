"""Rational point refinement using improved real-phase cap and fast directed trig."""
import json
from fractions import Fraction as F
from cone2715_local_interval import data
from cone2716_reference_interval import init
import cone2760_improved_unity as U
if __name__=='__main__':
    S=init(96);D=data()
    for t in map(F,('1.065','1.0655','1.0791','1.0792')):
        print(json.dumps(U.P.cert(t,96,S,D)),flush=True)

"""Direct canonical chart separated degree-8 growth test (G3076 carrier)."""
import cone3069_degree8_remainder as d
from cone3073_physical_hat import physical_proof
from pathlib import Path
from fractions import Fraction as F
import json
def canonical_data():
    # Reuse exact parser with explicit input file selection, restore module afterward.
    P=d.Path
    mapping={'cone3067_separated_taylor.txt':'cone3076_separated_taylor.txt',
             'cone3069_separated_det.txt':'cone3076_separated_det.txt'}
    try:
        d.Path=lambda s:P(mapping.get(s,s))
        return d.extended8(False)
    finally:d.Path=P
if __name__=='__main__':
    data=canonical_data()
    for r in [F(1),F(31,32),F(7,8),F(3,4)]:
        print('direct canonical trial',float(r),flush=True)
        C=physical_proof(False,r,data,limit=1800)
        if C:
            Path('cone3080_separated_certificate.json').write_text(json.dumps(C,indent=2)+'\n');break

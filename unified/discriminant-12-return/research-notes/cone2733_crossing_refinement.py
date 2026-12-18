"""Tighten crossing brackets from validated pointwise values and strict monotonicity."""
import json
from pathlib import Path
from fractions import Fraction as F
from cone2715_local_interval import data
from cone2716_reference_interval import init
from cone2725_threshold_certificate import cert
def old():
    rs=[]
    for f in ('cone2725_threshold_certificate_results.txt','cone2726_crossing_windows_results.txt'):
        rs.extend(json.loads(s[6:],parse_float=F) for s in Path(f).read_text().splitlines() if s.startswith('point {'))
    return rs
if __name__=='__main__':
    D=data();J=64;fs=init(J);rs=old()
    for t in map(F,('1.037','1.038','1.039','1.046','1.047','1.048','1.049','1.054','1.055','1.0575')):
        row=cert(t,t,J,fs,D);s=json.dumps(row);print(s,flush=True);rs.append(json.loads(s,parse_float=F))
    for label,pow_,v in [('1/3',1,F(1,3)),('1/2',1,F(1,2)),('1/sqrt(3)',2,F(1,3)),('1/sqrt(2)',2,F(1,2))]:
        below=[r['a'] for r in rs if r['D'][1]**pow_<v]
        above=[r['a'] for r in rs if r['D'][0]**pow_>v]
        if below and above:
            a=max(below);b=min(above)
            assert a<b
            print('strict crossing bracket',label,str(a),str(b),float(a),float(b),flush=True)
        else:print('no certified crossing',label,flush=True)

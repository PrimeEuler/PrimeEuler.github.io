"""Sharper value bracket and root-only derivative with real-phase STF cap."""
import json
from fractions import Fraction as F
import cone2738_extended_points as P
import cone2758_root_transversality as H
from cone2759_real_phase_tail import value_cap,derivative_cap
from cone2715_local_interval import data
from cone2716_reference_interval import init
# G2758 already installs directed fast trig, including into reference evaluator.
P.cap=value_cap;H.valerr=value_cap;H.dyerr=derivative_cap
if __name__=='__main__':
    D=data();fs={64:init(64),96:init(96)}
    for t in map(F,('1.066','1.075','1.0775','1.079','1.08','1.085')):
        print('point',json.dumps(P.cert(t,96,fs[96],D)),flush=True)
    done=[];bad=[]
    def cover(a,b,J=64):
        r=H.cert(a,b,J,fs[J],D)
        if r['status']!='unresolved':done.append(r);print(r['status'],json.dumps(r),flush=True)
        elif J==64:print('retry',json.dumps(r),flush=True);cover(a,b,96)
        elif b-a>F(1,3200):
            print('split',json.dumps(r),flush=True);m=(a+b)/2;cover(a,m,96);cover(m,b,96)
        else:bad.append(r);print('unresolved',json.dumps(r),flush=True)
    for k in range(4):
        a=F('1.08')+F(k,800);cover(a,a+F(1,800))
    print('resolved',len(done),'unresolved',len(bad),flush=True)

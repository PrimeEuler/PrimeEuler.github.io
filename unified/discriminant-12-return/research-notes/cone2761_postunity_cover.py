"""Exclude any later unity roots by directed mean-value radius separation."""
import json
from fractions import Fraction as F
import cone2758_root_transversality as H
from cone2759_real_phase_tail import value_cap,derivative_cap
from cone2715_local_interval import data
from cone2716_reference_interval import init
H.valerr=value_cap;H.dyerr=derivative_cap
if __name__=='__main__':
    D=data();fs={64:init(64),96:init(96)};done=[];bad=[]
    def cover(a,b,J=64):
        r=H.cert(a,b,J,fs[J],D)
        if r['status']=='no root' and r['sign']==1:
            done.append(r);print('positive',json.dumps(r),flush=True)
        elif J==64:
            print('retry',json.dumps(r),flush=True);cover(a,b,96)
        elif b-a>F(1,1600):
            print('split',json.dumps(r),flush=True);m=(a+b)/2;cover(a,m,96);cover(m,b,96)
        else:
            bad.append(r);print('unresolved',json.dumps(r),flush=True)
    for k in range(6):
        a=F('1.085')+F(k,400);cover(a,a+F(1,400))
    print('positive',len(done),'unresolved',len(bad),flush=True)

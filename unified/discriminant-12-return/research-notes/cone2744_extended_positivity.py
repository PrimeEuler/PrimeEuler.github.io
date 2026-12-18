"""Independent continuous positivity cover to t=1.10, no derivative needed."""
import json
from fractions import Fraction as F
from cone2715_local_interval import data
from cone2716_reference_interval import ref,init,fromiv,pack,lower,upper,I
from cone2722_continuous_weyl import TBox,normbox
from cone2738_extended_points import local_slab,ref_tail
from cone2737_euclidean_shell import cap,ru,add
def cert(a,b,J,fs,D):
    T=TBox(a,b);Wl,Q,s,_=local_slab(T.numerator,D)
    W=ref(J,T,fs)+pack([fromiv(x) for x in Wl]);lo,hi=normbox(W)
    e=add(ru(ref_tail(J,b)),cap(b,256,tlo=a))
    low=max(0.,lower(lo-e));high=upper(hi+e);p=fromiv(Q)
    row=dict(a=float(a),b=float(b),J=J,Wnorm=[low,high],Qnorm=[float(p.l),float(p.h)],error=float(e))
    if low>0:
        v=fromiv(Q*s**2)/(2*I(low,high));row['D']=[float(v.l),float(v.h)]
    return row
if __name__=='__main__':
    J=47;fs=init(J);D=data();rows=[]
    def cover(a,b):
        row=cert(a,b,J,fs,D)
        if row['Wnorm'][0]>0 and row['Qnorm'][0]>0:
            rows.append(row);print('pass',json.dumps(row),flush=True)
        else:
            assert b-a>F(1,16000)
            m=(a+b)/2;cover(a,m);cover(m,b)
    for k in range(24,40):cover(1+F(k,400),1+F(k+1,400))
    print('extended positivity slabs',len(rows),'Wnorm lower',min(r['Wnorm'][0] for r in rows),'Qnorm lower',min(r['Qnorm'][0] for r in rows),flush=True)

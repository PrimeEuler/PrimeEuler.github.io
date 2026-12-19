"""Directed full-continuum antisymmetric orientation, mixed curvature balance."""
import json
import numpy as np
from fractions import Fraction as F
from mpmath import iv
from cone2715_local_interval import data
from cone2716_reference_interval import ref,init,fromiv,pack,lower,upper,I,rationalI
from cone2722_continuous_weyl import TBox,normbox
from cone2738_extended_points import local_slab,ref_tail
from cone2737_euclidean_shell import cap,ru,add,mul
def box(x):return [float(x.l),float(x.h)]
def sym(e):return I(-e,e)
def cert(a,b,J,fs,D):
    T=TBox(a,b);Wl,Qn,s,Qi=local_slab(T.numerator,D)
    W=ref(J,T,fs)+pack([fromiv(x) for x in Wl]);Q=pack([fromiv(x) for x in Qi]);qn=fromiv(Qn)
    lo,hi=normbox(W)
    e=add(ru(ref_tail(J,b)),cap(b,256,tlo=a))
    wn=I(max(0.,lower(lo-e)),upper(hi+e))
    row=dict(a=float(a),b=float(b),J=J,Wnorm=box(wn),Qnorm=box(qn),E=float(e))
    if wn.l<=0:return row
    # In the exactly trace-free diagonal plane, cross product is parallel
    # to (1,1,1). Each component bounded by e*||Q||/sqrt(3).
    root3=fromiv(iv.sqrt(3));delta=mul(e,float(qn.h))
    dw=(I(delta)/root3).h
    dot=(W*Q).sum()+sym(delta)
    wedge=W[0]*Q[1]-W[1]*Q[0]+sym(dw)
    den=wn*qn
    rho=dot/den
    sin=-(root3*wedge)/den
    row.update(dot=box(dot),wedge=box(wedge),rho=box(rho),oriented_sin=box(sin))
    return row
if __name__=='__main__':
    J=47;D=data();fs=init(J);rows=[]
    def cover(a,b):
        r=cert(a,b,J,fs,D)
        if r.get('oriented_sin',[0,0])[0]>0:
            print('pass',json.dumps(r),flush=True);rows.append(r)
        else:
            print('split',json.dumps(r),flush=True);assert b-a>F(1,16000)
            m=(a+b)/2;cover(a,m);cover(m,b)
    # 1.064 to 1.085 in 14 rational slabs at width .0015.
    for k in range(14):
        a=F('1.064')+F(3*k,2000);cover(a,a+F(3,2000))
    print('slabs',len(rows),'rho upper',max(r['rho'][1] for r in rows),'oriented sin lower',min(r['oriented_sin'][0] for r in rows),'Wnorm lower',min(r['Wnorm'][0] for r in rows),flush=True)

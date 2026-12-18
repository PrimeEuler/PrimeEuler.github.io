"""Continuum strict monotonicity certificate using derivative bounds and mean value.
s D_s / D = 2 + s (Q·Q_s/||Q||² - W·W_s/||W||²).
All intervals in binary64 outward or mpmath.iv as in G2720.
"""
import json
from fractions import Fraction as F
import numpy as np
from mpmath import iv
from cone2715_local_interval import data,I as ivrat
from cone2716_reference_interval import ref,init,I,fromiv,pack,lower,upper
from cone2722_continuous_weyl import TBox,local_slab,normbox
from cone2724_reference_derivative import derivative
from cone2723_piecewise_remainder import cap as valerr
from cone2717_refined_reference_tail import sharp
from cone2728_derivative_tail import cap as dyerr
from cone2729_reference_derivative_tail import cap as ryerr
from cone2730_local_derivative import local_derivative
def cert(a,b,J,fs,D):
    T=TBox(a,b);m=(a+b)/2
    Wl,Qn,_,_=local_slab(TBox(m,m).numerator,D)
    Xl,Q,Qd,Qlog=local_derivative(T.numerator,D)
    Wm=ref(J,m,fs)+pack([fromiv(x) for x in Wl])
    X=derivative(J,T,fs)+pack([fromiv(x) for x in Xl])
    d=fromiv(iv.log(T.numerator)-iv.log(ivrat(m)))
    W=Wm+X*d
    alo,ahi=normbox(W);_,xhi=normbox(X)
    e=upper(float(sharp(J)+valerr(b,128,tlo=a,n=8)))
    de=upper(float(ryerr(J)+dyerr(b,128,tlo=a,n=8)))
    wlo=max(0.,lower(alo-e));whi=upper(ahi+e)
    ql=fromiv(Qlog)
    row=dict(a=float(a),b=float(b),J=J,Wnorm=[wlo,whi],anchor_norm=[alo,ahi],E=e,Eder=de,Qlog=[float(ql.l),float(ql.h)],anchor_der_norm_upper=xhi)
    if wlo>0:
        # W·W_s = W_a·W_a,s + e_vec·W_a,s + W·e_vec,s.
        # Bound the first two with a scalar upper and divide by W norm squared.
        A=((W*X).sum()+I(e)*I(xhi)).h
        n=I(wlo,whi)
        Wlog=(I(A)/(n*n)+I(de)/n).h
        ss=fromiv(iv.log(T.numerator))
        alpha=(2+ss*(I(ql.l)-I(Wlog))).l
        row.update(Wlog_upper=float(Wlog),anchor_dot_upper=float(A),alpha_lower=float(alpha))
    else:row.update(alpha_lower=-1e9)
    return row
if __name__=='__main__':
    D=data();fs={J:init(J) for J in (47,64)};rows=[];fail=[]
    def cover(a,b,J):
        row=cert(a,b,J,fs[J],D)
        if row['alpha_lower']>0:
            rows.append(row);print('pass',json.dumps(row),flush=True)
        elif b-a>F(1,1600):
            print('split',json.dumps(row),flush=True)
            m=(a+b)/2;cover(a,m,J);cover(m,b,J)
        else:fail.append(row);print('unresolved',json.dumps(row),flush=True)
    for k in range(12):cover(1+F(k,200),1+F(k+1,200),47 if k<8 else 64)
    print('pass slabs',len(rows),'unresolved slabs',len(fail),'minimum alpha lower',min(r['alpha_lower'] for r in rows),flush=True)

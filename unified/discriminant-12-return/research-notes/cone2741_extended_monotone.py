"""Extend positivity/monotonicity using directed value, derivative and spherical inversion."""
import json
from fractions import Fraction as F
import numpy as np
from mpmath import iv
from cone2715_local_interval import data,I as ivrat
from cone2716_reference_interval import ref,init,I,fromiv,pack,lower,upper
from cone2722_continuous_weyl import TBox,normbox
from cone2724_reference_derivative import derivative
from cone2738_extended_points import local_slab,ref_tail
from cone2740_extended_local_derivative import local_derivative
from cone2737_euclidean_shell import cap as valerr,sup_log,ru,add
from cone2739_euclidean_derivative import cap as dyerr
from cone2729_reference_derivative_tail import pt
def ryerr(J,t):
    s=sup_log(t)
    A,Aw=pt([(1,'F'),(2,'D'),(1,'F')],J)
    B,Bw=pt([(1,'D'),(2,'F'),(1,'F')],J)
    C,Cw=pt([(1,'qF'),(2,'qF'),(1,'F')],J)
    AB=(A+B)/100;ABw=(Aw+Bw)/100;C/=400;Cw/=400
    a=21+42*s;k=3+6*s;v=69+288*s;w=48*s
    return F(3,2)*((a/2+2*v)*AB+(k/2+2*w)*ABw+2*v*C+2*w*Cw)
def cert(a,b,J,fs,D,Jshell=256):
    T=TBox(a,b);m=(a+b)/2
    Wl,Qn,_,_=local_slab(TBox(m,m).numerator,D)
    Xl,Q,Qd,Qlog=local_derivative(T.numerator,D)
    Wm=ref(J,m,fs)+pack([fromiv(x) for x in Wl])
    X=derivative(J,T,fs)+pack([fromiv(x) for x in Xl])
    d=fromiv(iv.log(T.numerator)-iv.log(ivrat(m)))
    W=Wm+X*d
    alo,ahi=normbox(W);_,xhi=normbox(X)
    e=add(ru(ref_tail(J,b)),valerr(b,Jshell,tlo=a))
    de=add(ru(ryerr(J,b)),dyerr(b,Jshell,tlo=a))
    wlo=max(0.,lower(alo-e));whi=upper(ahi+e)
    ql=fromiv(Qlog)
    row=dict(a=float(a),b=float(b),J=J,Jshell=Jshell,Wnorm=[wlo,whi],anchor_norm=[alo,ahi],E=float(e),Eder=float(de),Qlog=[float(ql.l),float(ql.h)],anchor_der_norm_upper=xhi)
    if wlo>0:
        # Inversion maps ball W_a+e to ball centered W_a/(|W_a|²-E²)
        # radius E/(|W_a|²-E²). Exact support bound for fixed X_a.
        A=((W*X).sum()+I(e)*I(xhi)).h
        an=I(alo,ahi);den=an*an-I(e)*I(e)
        assert den.l>0
        n=I(wlo,whi)
        Wlog=(I(A)/den+I(de)/n).h
        ss=fromiv(iv.log(T.numerator));alpha=(2+ss*(I(ql.l)-I(Wlog))).l
        row.update(Wlog_upper=float(Wlog),anchor_dot_upper=float(A),alpha_lower=float(alpha))
    else:row.update(alpha_lower=-1e9)
    return row
if __name__=='__main__':
    D=data();fs={J:init(J) for J in (64,96)};rows=[];fail=[];stop=[False]
    def cover(a,b,J):
        row=cert(a,b,J,fs[J],D)
        if row['alpha_lower']>0:
            rows.append(row);print('pass',json.dumps(row),flush=True)
        elif not stop[0] and J==64:
            print('retry',json.dumps(row),flush=True);cover(a,b,96)
        elif (not stop[0] and b-a>F(1,1600)) or (row['Wnorm'][0]<=0 and b-a>F(1,3200)):
            print('split',json.dumps(row),flush=True)
            m=(a+b)/2;cover(a,m,J);cover(m,b,J)
        else:
            fail.append(row);stop[0]=True;print('unresolved derivative',json.dumps(row),flush=True)
    for k in range(12,14):cover(1+F(k,200),1+F(k+1,200),64)
    print('pass slabs',len(rows),'unresolved derivative slabs',len(fail),flush=True)
    print('min W lower all accepted slabs',min(r['Wnorm'][0] for r in rows+fail),flush=True)

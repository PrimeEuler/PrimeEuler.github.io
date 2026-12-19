"""Prove sign of derivative of F=||P||²/4-||W||²; no log-ratio division."""
import json
from fractions import Fraction as F
from mpmath import iv
from cone2715_local_interval import data,I as rat
from cone2716_reference_interval import ref,init,I,fromiv,pack,lower,upper
from cone2722_continuous_weyl import TBox,normbox
from cone2724_reference_derivative import derivative
from cone2738_extended_points import local_slab,ref_tail
from cone2740_extended_local_derivative import local_derivative
from cone2737_euclidean_shell import cap as valerr,ru,add
from cone2739_euclidean_derivative import cap as dyerr
from cone2741_extended_monotone import ryerr
def box(x):return [float(x.l),float(x.h)]
def cert(a,b,J,fs,D):
    T=TBox(a,b);m=(a+b)/2;M=TBox(m,m)
    Wl,_,_,_=local_slab(M.numerator,D)
    Xl,Q,Qd,Qlog=local_derivative(T.numerator,D)
    Wm=ref(J,m,fs)+pack([fromiv(x) for x in Wl])
    X=derivative(J,T,fs)+pack([fromiv(x) for x in Xl])
    s=fromiv(iv.log(T.numerator))
    W=Wm+X*fromiv(iv.log(T.numerator)-iv.log(M.numerator))
    wn=normbox(W);_,xhi=normbox(X)
    E=add(ru(ref_tail(J,b)),valerr(b,256,tlo=a))
    Ep=add(ru(ryerr(J,b)),dyerr(b,256,tlo=a))
    qn=fromiv(iv.sqrt(sum(z**2 for z in Q)));ql=fromiv(Qlog)
    assert qn.l>0;s3=s*s*s
    pdot=s3*qn*qn*(1+s*ql/2)
    # Signed upper envelope for W.W_s, including unknown derivative error.
    base=(W*X).sum();a2=I(wn[0],wn[1]);e=I(E);ep=I(Ep)
    U0=(base+e*I(xhi)+ep*(a2+e)).h
    # For any r>0, ||a+evec|| <= (||a+evec||²+r²)/(2r).
    # Maximize the LINEAR support term jointly instead of taking separate norms.
    opts=[U0]
    for r0 in (0.015,0.02,0.025,0.03):
        r=I(r0)
        _,vhi=normbox(X+(ep/r)*W)
        U=base+ep*(a2*a2+e*e+r*r)/(2*r)+e*I(vhi)
        opts.append(U.h)
    Wdot=min(opts)
    fder=(pdot-2*I(Wdot))
    return dict(a=float(a),b=float(b),J=J,E=float(E),Eder=float(Ep),Pdot_half=box(pdot),
                Wdot_upper=float(Wdot),Wdot_naive_upper=float(U0),F_s_lower=float(fder.l))
if __name__=='__main__':
    D=data();fs={64:init(64),96:init(96)};rows=[];unresolved=[]
    def cover(a,b,J=64):
        r=cert(a,b,J,fs[J],D)
        if r['F_s_lower']>0:rows.append(r);print('pass',json.dumps(r),flush=True)
        elif J==64:print('retry',json.dumps(r),flush=True);cover(a,b,96)
        elif b-a>F(1,1600):
            print('split',json.dumps(r),flush=True);m=(a+b)/2;cover(a,m,96);cover(m,b,96)
        else:unresolved.append(r);print('unresolved',json.dumps(r),flush=True)
    for k in range(2):
        a=F('1.07')+F(k,400);cover(a,a+F(1,400))
    print('pass',len(rows),'unresolved',len(unresolved),'min accepted F_s lower',min((r['F_s_lower'] for r in rows),default=None),flush=True)

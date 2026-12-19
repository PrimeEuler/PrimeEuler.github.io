"""At unity roots only: directed signed radial derivative on curvature sphere."""
import json
from fractions import Fraction as F
from mpmath import iv
import cone2716_reference_interval as R
import cone2724_reference_derivative as RD
from cone2757_fast_trig import trigs
from cone2715_local_interval import data
from cone2716_reference_interval import I,fromiv,pack,lower,upper
from cone2722_continuous_weyl import TBox,normbox
from cone2738_extended_points import local_slab,ref_tail
from cone2740_extended_local_derivative import local_derivative
from cone2737_euclidean_shell import cap as valerr,ru,add
from cone2739_euclidean_derivative import cap as dyerr
from cone2741_extended_monotone import ryerr
R.trigs=trigs;RD.trigs=trigs
def box(x):return [float(x.l),float(x.h)]
def cert(a,b,J,fs,D):
    T=TBox(a,b);m=(a+b)/2;M=TBox(m,m)
    Wl,_,_,_=local_slab(M.numerator,D)
    Xl,Q,Qd,Qlog=local_derivative(T.numerator,D)
    Wm=R.ref(J,m,fs)+pack([fromiv(x) for x in Wl])
    X=RD.derivative(J,T,fs)+pack([fromiv(x) for x in Xl])
    W=Wm+X*fromiv(iv.log(T.numerator)-iv.log(M.numerator))
    wn=normbox(W);_,xhi=normbox(X)
    E=add(ru(ref_tail(J,b)),valerr(b,256,tlo=a))
    Ep=add(ru(ryerr(J,b)),dyerr(b,256,tlo=a))
    Wn=I(max(0.,lower(wn[0]-E)),upper(wn[1]+E))
    qn=fromiv(iv.sqrt(sum(z**2 for z in Q)));ql=fromiv(Qlog);s=fromiv(iv.log(T.numerator))
    rad=s*s*qn/2;rad_s=s*qn*(1+s*ql/2)
    row=dict(a=float(a),b=float(b),J=J,E=float(E),Eder=float(Ep),Wnorm=box(Wn),rad=box(rad),rad_s=box(rad_s))
    if rad.h<Wn.l or Wn.h<rad.l:
        row.update(status='no root',sign=-1 if rad.h<Wn.l else 1);return row
    # At any root W lies on sphere radius rad, and within E of anchor W_a.
    # W.W_a >= (rad²+||W_a||²-E²)/2.
    an=I(*wn);e=I(E);base=(W*X).sum()
    limits=[float(xhi),float(((base+e*I(xhi))/rad).h)]
    for l0 in (2,4,8,12,20,32,48,64,96):
        lam=I(l0);_,vhi=normbox(X+lam*W)
        lim=I(vhi)-lam*(rad*rad+an*an-e*e)/(2*rad)
        limits.append(float(lim.h))
    # root F_s/(2rad) = rad_s-W.W_s/rad
    M=rad_s-I(min(limits))-I(Ep)
    row.update(status='pass' if M.l>0 else 'unresolved',root_radial_margin=float(M.l),
               projection_upper=min(limits),naive_projection_upper=limits[1])
    return row
if __name__=='__main__':
    D=data();fs={64:R.init(64),96:R.init(96)};done=[];bad=[]
    def cover(a,b,J):
        r=cert(a,b,J,fs[J],D)
        if r['status']!='unresolved':done.append(r);print(r['status'],json.dumps(r),flush=True)
        elif J==64:print('retry',json.dumps(r),flush=True);cover(a,b,96)
        elif b-a>F(1,3200):
            print('split',json.dumps(r),flush=True);m=(a+b)/2;cover(a,m,J);cover(m,b,J)
        else:bad.append(r);print('unresolved',json.dumps(r),flush=True)
    for k in range(8):
        a=F('1.07')+F(k,800);cover(a,a+F(1,800),64)
    print('resolved',len(done),'unresolved',len(bad),flush=True)

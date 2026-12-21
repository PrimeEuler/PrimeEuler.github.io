"""Directed radial-slope certificate, generalized from sphere to near-zero band.
Frozen pointwise g=||P||/2-||W||; no finite detector derivatives assumed.
"""
import json
from fractions import Fraction as F
from math import isqrt
from mpmath import iv
import cone2716_reference_interval as R
import cone2724_reference_derivative as RD
from cone2757_fast_trig import trigs
from cone2715_local_interval import data
from cone2716_reference_interval import I,fromiv,pack,lower,upper
from cone2722_continuous_weyl import TBox,normbox
from cone2738_extended_points import local_slab,ref_tail
from cone2740_extended_local_derivative import local_derivative
from cone2759_real_phase_tail import value_cap,derivative_cap
from cone2737_euclidean_shell import ru,add
from cone2741_extended_monotone import ryerr
R.trigs=trigs;RD.trigs=trigs
def f(x):return F(float(x))
def sqrtlo(c,n=15):
    z=c*10**(2*n);return F(isqrt(z.numerator//z.denominator),10**n)
def sqrthi(c,n=15):
    y=sqrtlo(c,n);return y+(F(1,10**n) if y*y<c else 0)
def cone_support(c,l,h):
    # f(w)=(w+c/w)/2 minimum over positive interval, exact rational fallback.
    if h*h<c:return (h+c/h)/2
    if l*l>c:return (l+c/l)/2
    return sqrtlo(c)
def box(x):return [float(x.l),float(x.h)]
BANDS=[F('0'),F('.00001'),F('.00005'),F('.0001'),F('.0002'),F('.0004'),F('.001'),F('.1')]
def cert(a,b,J,fs,D):
    T=TBox(a,b);m=(a+b)/2;M=TBox(m,m)
    Wl,_,_,_=local_slab(M.numerator,D)
    Xl,Q,Qd,Qlog=local_derivative(T.numerator,D)
    Wm=R.ref(J,m,fs)+pack([fromiv(x) for x in Wl])
    X=RD.derivative(J,T,fs)+pack([fromiv(x) for x in Xl])
    s=fromiv(iv.log(T.numerator))
    W=Wm+X*fromiv(iv.log(T.numerator)-iv.log(M.numerator))
    wn=normbox(W);_,xhi=normbox(X)
    E=add(ru(ref_tail(J,b)),value_cap(b,256,16,tlo=a))
    Ep=add(ru(ryerr(J,b)),derivative_cap(b,256,tlo=a))
    Wn=I(max(0.,lower(wn[0]-E)),upper(wn[1]+E))
    qn=fromiv(iv.sqrt(sum(z**2 for z in Q)));ql=fromiv(Qlog)
    rad=s*s*qn/2;rad_s=s*qn*(1+s*ql/2)
    B=W-pack([fromiv(z*iv.log(T.numerator)**2/2) for z in Q])
    Bs=X-pack([fromiv((2*iv.log(T.numerator)*q+iv.log(T.numerator)**2*qd)/2) for q,qd in zip(Q,Qd)])
    bm=add(normbox(B)[1],E);bs=add(normbox(Bs)[1],Ep)
    row=dict(a=float(a),b=float(b),J=J,Wnorm=box(Wn),rad=box(rad),rad_s=box(rad_s),Bmax=float(bm),Ws=float(add(xhi,Ep)),Bs=float(bs),E=float(E),Ep=float(Ep))
    c=f(wn[0])**2-f(E)**2
    assert c>0 and Wn.l>0
    lambdas=[F(k) for k in (0,1,2,3,4,6,8,12,16,24,32,48,64,96,128)]
    V=[f(normbox(X+I(float(k))*W)[1]) for k in lambdas]
    results={}
    for d in BANDS:
        wl=max(f(Wn.l),f(rad.l)-d);wh=min(f(Wn.h),f(rad.h)+d)
        if wl>wh:results[str(d)]=None;continue
        z=cone_support(c,wl,wh)
        proj=min(v-k*z for v,k in zip(V,lambdas))
        lo=f(rad_s.l)-proj-f(Ep)
        results[str(d)]=float(lower(float(lo)))
    row['g_s_lower']=results
    return row
if __name__=='__main__':
    D=data();J=96;fs=R.init(J)
    # Include outer endpoints of finite measurement certificate. Use enough regular slabs,
    # and split any slab whose .0004 near-zero slope is not yet positive.
    done=[]
    def cover(a,b):
        row=cert(a,b,J,fs,D);v=row['g_s_lower'][str(F('.0004'))]
        if v is None or v>0 or b-a<=F(1,8000):
            done.append(row);print('accept',json.dumps(row),flush=True)
        else:
            print('split',json.dumps(row),flush=True);m=(a+b)/2;cover(a,m);cover(m,b)
    for j in range(16):
        a=F('1.064')+F(j,1000);cover(a,a+F(1,1000))
    for d in BANDS:
        v=[r['g_s_lower'][str(d)] for r in done if r['g_s_lower'][str(d)] is not None]
        print('band',float(d),'accepted slabs',len(done),'active',len(v),'min slope',min(v),flush=True)

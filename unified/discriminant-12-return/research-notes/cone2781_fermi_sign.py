"""Directed frozen-continuum supported/free Fermi clock sign and reconstruction.
Reference + dynamic tail inherited G2759 and local/space modulus G2769/2771.
"""
from fractions import Fraction as F
import json
from mpmath import iv
from cone2715_local_interval import data
import cone2716_reference_interval as R
import cone2724_reference_derivative as RD
from cone2757_fast_trig import trigs
from cone2716_reference_interval import I,fromiv,pack,upper,lower
from cone2722_continuous_weyl import TBox,normbox
from cone2738_extended_points import local_slab,ref_tail
from cone2740_extended_local_derivative import local_derivative
from cone2741_extended_monotone import ryerr
from cone2759_real_phase_tail import value_cap,derivative_cap
from cone2737_euclidean_shell import ru,add
from cone2771_even_envelope import cap
R.trigs=trigs;RD.trigs=trigs
def asF(x):return F(float(x))
def upf(x):return asF(ru(x))
def spatial(r):
    # trE coefficient <= 4.5 c_q; cap(r) uses 5.4 c_q. Common density center cancels.
    return (F('38.371645')+F('14.645159')/2)*r*r+F(23,18)*cap(r)
def run(t,L,J,fs,D):
    a=t-L*L;b=t+2*L;T=TBox(a,b)
    Wl,Qnorm,s,Q=local_slab(TBox(t,t).numerator,D)
    W=R.ref(J,t,fs)+pack([fromiv(z) for z in Wl])
    P=pack([fromiv(z*s*s) for z in Q]);B=W-P/2
    eW=asF(add(ru(ref_tail(J,t)),value_cap(t,256)))
    Xl,Q,Qd,_=local_derivative(T.numerator,D)
    X=RD.derivative(J,T,fs)+pack([fromiv(z) for z in Xl])
    ss=iv.log(T.numerator)
    Pd=pack([fromiv(2*ss*z+ss*ss*zd) for z,zd in zip(Q,Qd)])
    X=X-Pd/2
    eD=asF(add(ru(ryerr(J,b)),derivative_cap(b,256,tlo=a)))
    Bs=asF(normbox(X)[1])+eD
    er=spatial(2*L)
    print('point',float(t),'L',float(L),'B anchor box',B.l.tolist(),B.h.tolist(),'Werr',float(eW),'Bs bound',float(Bs),'space per axis',float(er),flush=True)
    for protocol,k in [('fixed',F(1)),('free',F(1,2))]:
        ds=k*L+L*L/(1-L*L)
        errB=Bs*ds+F(7,4)*er
        # differences of STF clock estimates (same as full clock estimates)
        errdiff=F(3,2)*(eW+Bs*ds)+2*er
        pairs={}
        for i,j in [(0,1),(0,2),(1,2)]:
            z=B[i]-B[j]
            lo=asF(z.l)-errdiff;hi=asF(z.h)+errdiff
            pairs[f'{i}-{j}']=[float(lower(float(lo))),float(upper(float(hi)))]
        mass=L**3*(F(1,3) if k==1 else F(4,3))
        delay=[float(lower(float(-mass*F(pairs['0-1'][1])))),float(upper(float(-mass*F(pairs['0-1'][0]))))]
        print(json.dumps(dict(t=float(t),L=float(L),protocol=protocol,Bclock_error=float(upper(float(errB))),diff=pairs,delay_xy=delay)),flush=True)
        assert all(z[1]<0 for z in pairs.values())
    return Bs
if __name__=='__main__':
    J=64;fs=R.init(J);D=data()
    for t in map(F,('1.06','1.085')):
        run(t,F('.001'),J,fs,D)

"""Directed actual-center W_s and B_s rates on symmetric t slab t0 +/- .002."""
from fractions import Fraction as F
from mpmath import iv
import cone2716_reference_interval as R
import cone2724_reference_derivative as RD
from cone2757_fast_trig import trigs
from cone2715_local_interval import data
from cone2716_reference_interval import fromiv,pack
from cone2722_continuous_weyl import TBox,normbox
from cone2740_extended_local_derivative import local_derivative
from cone2741_extended_monotone import ryerr
from cone2759_real_phase_tail import derivative_cap
from cone2737_euclidean_shell import ru,add
R.trigs=trigs;RD.trigs=trigs
if __name__=='__main__':
    J=64;fs=R.init(J);D=data()
    for ts in ('1.06','1.064','1.08','1.085'):
        t=F(ts);a=t-F('.002');b=t+F('.002');T=TBox(a,b)
        Xl,Q,Qd,_=local_derivative(T.numerator,D)
        X=RD.derivative(J,T,fs)+pack([fromiv(z) for z in Xl])
        ss=iv.log(T.numerator)
        Pd=pack([fromiv(2*ss*z+ss*ss*zd) for z,zd in zip(Q,Qd)])
        e=add(ru(ryerr(J,b)),derivative_cap(b,256,tlo=a))
        ws=add(normbox(X)[1],e);bs=add(normbox(X-Pd/2)[1],e)
        print(ts,'W_s upper',ws,'B_s upper',bs,'slab',float(a),float(b),flush=True)

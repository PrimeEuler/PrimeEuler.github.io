"""Known common phasor re-reference to tighten retarded estimates.
No direction-dependent rephase; identical output multiplication for all states."""
from fractions import Fraction as F
from cone2873_first_moment import moments,bounds
from cone2874_explicit_bandwidth import constants,gamma
if __name__=='__main__':
    f0,f1=moments()
    for t in (0,6,9,10,11,12,13,14,15,18):
        n,m,bb=bounds(f1-t*f0)
        print('clock',t,'first moment E,k',bb,flush=True)
    # travel from common focus at t=6 is null, so |X|<=t-6 <=6.
    # t-k.X in [6,18]; subtract 12 gives |u|<=6 and |Du|<=6.
    _,_,(le,lk)=bounds(f1-12*f0);le,lk=F(le),F(lk)
    re=48*6**2//2+72*6
    rk=60*6**2//2+48*6*6+144*6+72*6
    assert (re,rk)==(1296,4104)
    RE,RK=6*re,6*rk
    print('centered remainder E,k',RE,RK)
    eta=F(1,2);Kd,Ke,_,_=constants(eta)
    A=le*Ke+lk*Kd;B=RE*Ke+RK*Kd
    # choose exact rational slope with >1/2 retained distance.
    c=F(1,10**12)
    while (c+F(1,10**12))*eta*A+(c+F(1,10**12))**2*eta**2*B<F(1,2):
        c+=F(1,10**12)
    upper=c*eta*A+c*c*eta*eta*B
    assert upper<F(1,2)
    print('certified global half-width coefficient times eta',float(c),'retained >',float(1-upper))
    for w in [F(1,2000),F(1,1500),F(1,1000),F(1,800)]:
        gain=F(17,500)-F(3,2)*(le*w+RE*w*w)
        print('known direction w',float(w),'lower bound',float(gain))

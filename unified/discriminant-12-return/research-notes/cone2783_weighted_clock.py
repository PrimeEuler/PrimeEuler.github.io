"""Use concavity in r^2 of inherited phase envelope and exact clock spatial moments."""
from fractions import Fraction as F
from math import floor,ceil
import sympy as S
from cone2781_fermi_sign import spatial
from cone2782_clock_hinge import EW,rates
from cone2772_spacetime_tube import rows
z,r,u,L=S.symbols('z r u L',positive=True)
a=2*S.integrate(S.integrate((r-z)*z*z,(z,0,r)),(r,0,L))
b=2*S.integrate(S.integrate((L-u)*z*z,(z,0,L)),(u,0,L))
assert S.simplify(a/(L**3/3)-L**2/10)==0
assert S.simplify((a+b)/(4*L**3/3)-S.Rational(11,40)*L**2)==0
def bound(t,L,k):
    ef=F('0.633') if k==1 else F('1.05')
    assert ef*ef>=(F(2,5) if k==1 else F(11,10))
    # x_inf <= 2 z; E centered cap is nondecreasing concave in x_inf^2.
    eb=rates[t]*(k*L+L*L/(1-L*L))+F(7,4)*spatial(ef*L)
    ea=2*EW+eb
    wl,wu,pl,pu=map(F,rows[t]);err=(ea+eb)*(wu+pu/2)+ea*eb
    return eb,wl*wl-pu*pu/4-err,wu*wu-pl*pl/4+err
if __name__=='__main__':
    from cone2713_pair_tail import upp
    print('exact normalized spatial second moments fixed L^2/10, free 11 L^2/40')
    for l in map(F,('.001','.0009','.0008','.00075','.0007','.0006','.0005')):
        for name,k in [('fixed',F(1)),('free',F(1,2))]:
            ok=True
            for t in rates:
                eb,lo,hi=bound(t,l,k);ok &= lo>0 if t=='1.06' else hi<0
                print(t,float(l),name,'Berr up',upp(eb),'S enclosure',floor(lo*10**12)/10**12,ceil(hi*10**12)/10**12)
            print('paired sign certificate',ok)
    assert bound('1.06',F('.00075'),F(1))[1]>0 and bound('1.085',F('.00075'),F(1))[2]<0
    assert bound('1.06',F('.0009'),F(1,2))[1]>0 and bound('1.085',F('.0009'),F(1,2))[2]<0

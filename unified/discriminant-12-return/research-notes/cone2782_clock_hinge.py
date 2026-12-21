"""Finite first-order Fermi radar-clock B with prior finite optical W.
Use slab B_s caps from 2781, with outward rounding, and inherited 2777 W.
"""
from fractions import Fraction as F
from cone2781_fermi_sign import spatial
from cone2772_spacetime_tube import rows
from cone2713_pair_tail import upp
EW=F('.000093512736') # G2777 per-screen -> W reconstruction error (rounded up)
rates={'1.06':F('.398773'),'1.085':F('.538608')}
def bound(t,L,k):
    er=spatial(2*L)
    eb=rates[t]*(k*L+L*L/(1-L*L))+F(7,4)*er
    ea=2*EW+eb
    wl,wu,pl,pu=map(F,rows[t])
    err=(ea+eb)*(wu+pu/2)+ea*eb
    slo=wl*wl-pu*pu/4-err;shi=wu*wu-pl*pl/4+err
    # report directed intervals in decimal rounding.
    return eb,slo,shi
if __name__=='__main__':
    from math import floor,ceil
    for L in map(F,('.001','.00075','.0005','.00035','.00025')):
        for kind,k in [('fixed',F(1)),('free',F(1,2))]:
            ok=True
            for t in rates:
                eb,lo,hi=bound(t,L,k);ok &= lo>0 if t=='1.06' else hi<0
                print(t,float(L),kind,'Berr up',upp(eb),'S enclosure',floor(lo*10**12)/10**12,ceil(hi*10**12)/10**12)
            print('paired sign certificate',ok)
    for L,k in [(F('.00035'),F(1)),(F('.0005'),F(1,2))]:
        assert bound('1.06',L,k)[1]>0 and bound('1.085',L,k)[2]<0

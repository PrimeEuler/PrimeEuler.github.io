"""Directed-input sign margins in frozen normalized curvature units.
Source values from G2738 and G2760, widened to rational decimal endpoints.
No new continuum solve and no SI conversion.
"""
from fractions import Fraction as F
from decimal import Decimal
# Wlo, Whi, Plo, Phi; deliberately widen old directed binary64 bounds
rows=[
 ('1.06','0.01829818268','0.02204542522','0.03128913096','0.03128913098'),
 ('1.085','0.01611800885','0.02510079460','0.05251660965','0.05251660966')]
epsW=epsB=F('0.0001')
epsA=2*epsW+epsB
for t,*b in rows:
    wl,wu,pl,pu=map(F,b)
    Slo=wl*wl-pu*pu/4
    Shi=wu*wu-pl*pl/4
    cap=wu+pu/2
    error=(epsA+epsB)*cap+epsA*epsB
    assert Slo>error or Shi< -error
    result=(Slo-error,Shi+error)
    print(t,'S interval',float(Slo),float(Shi),'A/B norm max',float(cap),'absolute error cap',float(error),'measured S interval',*[float(x) for x in result])
print('signs separated under epsW,epsB <= 1e-4 (Frobenius); stacked optical STF2 error <= 2e-4 suffices for epsW')

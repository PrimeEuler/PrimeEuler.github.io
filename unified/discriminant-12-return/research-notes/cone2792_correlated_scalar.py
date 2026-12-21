"""Use exact S=2W:B-||B||^2 perturbation; do not count shared B error twice."""
from fractions import Fraction as F
from math import floor,ceil
from cone2790_axial_optics import optical,sqrt_up
from cone2787_weighted_magnetic import rows,clock
from cone2713_pair_tail import upp
# G2781 B reference anchor boxes + continuum residual. Widen each magnitude deliberately.
Bmax={}
for t,b,e in [('1.06',('0.02266116755','0.00392919206','0.01873197550'),'0.001789670507'),
              ('1.085',('0.02477505394','0.00430560672','0.02046944723'),'0.004831540310')]:
    Bmax[t]=sqrt_up(sum(F(z)**2 for z in b))+F(e)
def sign(t,H,L,k):
    ew,_=optical(t,H);eb=clock(t,L,k)
    wl,wu,pl,pu=map(F,rows[t])
    bm=Bmax.get(t,wu+pu/2)
    # Delta S = 2 dW:B + P:dB + 2 dW:dB - ||dB||^2 exactly.
    # upper may omit negative quadratic; lower requires its full magnitude.
    err=2*ew*bm+pu*eb+2*ew*eb
    return wl*wl-pu*pu/4-err-eb*eb,wu*wu-pl*pl/4+err
if __name__=='__main__':
    print('directed B norms', {t:upp(v) for t,v in Bmax.items()})
    for H in map(F,('0.000007','0.000009','0.00001','0.000012','0.000014','0.000016','0.00002')):
        for t in ('1.06','1.085'):
            lo,hi=sign(t,H,F('.0003'),F(1,2))
            print(t,'H',float(H),'L',.0003,'S interval',floor(lo*10**12)/10**12,ceil(hi*10**12)/10**12,flush=True)
    for H in map(F,('0.000001','0.0000015','0.000002')):
        for t in ('1.064','1.08'):
            lo,hi=sign(t,H,F('.00004'),F(1,2))
            print('closer',t,'H',float(H),'L',.00004,'S interval',floor(lo*10**12)/10**12,ceil(hi*10**12)/10**12,flush=True)

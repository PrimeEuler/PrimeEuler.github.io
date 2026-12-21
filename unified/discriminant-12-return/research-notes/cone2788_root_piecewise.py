"""Refine positive source/Green integral majorants in G2759, no new evolution.
Use directed widened J96 center anchor values from G2760/G2762.
"""
from fractions import Fraction as F
from cone2759_real_phase_tail import value_cap
from math import floor,ceil
# anchor norm low/high, ref tail up, P norm low/high, rounded outward from prior point logs.
rows={
 '1.0655':('0.01996177263081','0.01996177278516','0.00006539643800','0.03590372684250','0.03590372684251'),
 '1.066':('0.01995059972053','0.01995059987411','0.00006583558454','0.03632725535212','0.03632725535213'),
 '1.0775':('0.02009237911501','0.02009237924818','0.00007587951325','0.04614629720155','0.04614629720157'),
 '1.079':('0.02016906622144','0.02016906635164','0.00007718168238','0.04742704805333','0.04742704805334'),
 '1.0791':('0.02017465937461','0.02017465950461','0.00007726842929','0.04751234778195','0.04751234778196')}
def bounds(t,J,n):
    wl,wu,er,pl,pu=map(F,rows[t]);e=er+F(float(value_cap(F(t),J,n)))
    assert wl>e
    return e,pl/(2*(wu+e)),pu/(2*(wl-e))
if __name__=='__main__':
    for t in rows:
        for n in (8,16,32):
            e,lo,hi=bounds(t,256,n)
            print(t,'J',256,'segments',n,'eW',ceil(e*10**12)/10**12,'D interval',floor(lo*10**10)/10**10,ceil(hi*10**10)/10**10,flush=True)
    for t in ('1.066','1.0775','1.079','1.0791'):
        e,lo,hi=bounds(t,384,32)
        print(t,'J',384,'segments',32,'eW',ceil(e*10**12)/10**12,'D interval',floor(lo*10**10)/10**10,ceil(hi*10**10)/10**10,flush=True)
    assert bounds('1.0655',256,32)[2]<1 and bounds('1.0791',256,32)[1]>1

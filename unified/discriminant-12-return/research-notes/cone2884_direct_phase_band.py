"""Exact arithmetic for the direct odd-jet global injectivity band.
The analytic good-coordinate comparison and remainder proof are in the ledger.
"""
from fractions import Fraction as F
c=F(4,10**8)
eta=F(1,2)
be,bk=F(40317,500),F(7073,50)
r_e,r_k=F(44183,500),F(68533,250)
RE=1197504+2*85536
RK=4961088+2*270864+85536
assert (RE,RK)==(1368576,5588352)
def P(w):
    return F(5059,250)*w+7776*w*w,F(45109,1000)*w+24624*w*w
assert c*eta<F(1,10**5)
pe,pk=P(F(1,10**5))
assert 42*pe<1
assert 42/(1-42*pe)<43
assert (289+42*pk)/(1-42*pe)<293
assert F(3,125)-pe-(F(9,25)+pe)/16>F(3,2500)
assert F(1,2)**2/2<F(9,25)**2  # static operator norm <.5 on amplitude
# For direction coordinate >=-5/7, static odd gain >=4 eta/(49 sqrt2)
assert (F(4,49)**2)/2 > F(8,147)**2
# At w<=c eta, eta<=1/2, B remains >eta ||E||/19.
assert F(8,147)-be*c-85536*c*c/2>F(1,19)
assert 2*F(5,7)**2>1  # at most one coordinate bad at both endpoints
assert F(24,25)<1  # bad coordinate difference <=sqrt24/5 good chord
assert 2<F(3,2)**2
assert 19*16*F(3,2)==456
def contraction(eta,w):
    return 456/eta*(w*(293*r_e+r_k)+w*w*(293*RE+RK))
def data_factor(eta,w):
    return 456/eta*(66/w+22+43*w*r_e+43*w*w*RE)
K=contraction(eta,c*eta)
assert K<F(1,2)
print('direct phase global halfwidth coefficient',float(c))
print('amplitude comparison constants: e<=43 eps+293 md; disparity eps>.0012m')
print('R quadratic remainder E,k',RE,RK)
print('maximum contraction',float(K),'retained factor >',float(1-K))
for eta in [F(1,100),F(1,20),F(1,10),F(1,4),F(1,2)]:
    w=c*eta
    print('eta',float(eta),'halfwidth',float(w),'contraction',float(contraction(eta,w)),
          'md/eps bound at edge (comparable amplitudes)',float(data_factor(eta,w)/(1-contraction(eta,w))))
print('improvement over G2876',c/F(5,10**12))

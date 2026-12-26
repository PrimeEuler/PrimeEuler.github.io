"""Closed-form global bi-Lipschitz perturbation certificate.
All constants checked with exact fractions; bounds derived in ledger G2874."""
from fractions import Fraction as F
from math import sqrt
# G2872 and G2869
delta=F(1,40000);gamma=delta/4
# G2858/G2859
assert F(3,4)**2>2*F(1,2)**2
assert F(17,500)**2>2*F(3,125)**2
assert F(375,17)<23
# G2873, rotation transport
L0e,L0k=F(401,200),F(2869,1000)
g=F(3,125)
assert 1/g<42
assert 2+(L0k+2*L0e)/g<F(289)
# exact remainder calculation
# |a|<=48, |b|<=72, |Da|<=60, |Db|<=144, |u|<=18, |Du|<=6
re=48*18**2//2+72*18
rk=60*18**2//2+48*18*6+144*18+72*6
assert (re,rk)==(9072,17928)
assert 6*re<55000 and 6*rk<108000
L1e,L1k=F(37363,1000),F(72083,1000)
def constants(eta):
    Kd=F(92)/(eta*gamma);Ke=42+289*Kd
    A=L1e*Ke+L1k*Kd;B=55000*Ke+108000*Kd
    return Kd,Ke,A,B
# uniform |omega|<=3 eta 10^-12 retains >1/2 static pair-distance.
# eta A, eta B increase with eta; eta<=1/2 bounds both.
eta=F(1,2);Kd,Ke,A,B=constants(eta)
c=F(3,10**12)
upper=c*eta*A+c*c*eta*eta*B
assert upper<F(1,2)
print('gamma',gamma,'scaled direction inverse coefficient eta*Kd',eta*Kd)
print('worst relative perturbation <=',float(upper),'retained static distance >',float(1-upper))
for eta in [F(1,100),F(1,20),F(1,10),F(1,4),F(1,2)]:
    Kd,Ke,A,B=constants(eta)
    w=c*eta
    print('eta',eta,'A',float(A),'B',float(B),'certified symmetric frequency halfwidth',float(w),'retained distance >',float(1-A*w-B*w*w))
# Separate known-direction amplitude gain using exact first-moment/rem bounds
# ||deltaT(k,E)|| <= (L1e |w|+55000 w²)||E||F
# ||E||F = sqrt2 ||a|| <= 3/2 ||a||.
for w in [F(1,10000),F(1,5000),F(1,4000)]:
    gain=F(17,500)-F(3,2)*(L1e*w+55000*w*w)
    print('known direction w',float(w),'gain >',float(gain));assert gain>0

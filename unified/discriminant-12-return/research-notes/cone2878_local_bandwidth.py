"""Explicit all-direction local angular Jacobian margin with unknown
complex amplitudes, using the G2877 Plucker differential certificate."""
from fractions import Fraction as F
# dP_unit Plucker tangent gain >1/20. Unweighted M sigma_min>3/4.
# static directional residual after eliminating complex amplitudes:
# (3/4)*(1/20)*eta*(17/375) = 17/10000 eta.
g=F(17,500);margin=F(3,4)*F(1,20)*F(17,375)
assert margin==F(17,10000)
L0e,L0k=F(401,200),F(2869,1000)
L1e,L1k=F(5059,250),F(45109,1000)
RE,RK=7776,24624
# E Frobenius <=1.5 on unit amplitudes, derivative parallel transport <=2||E||F.
D0=F(3,2)*(L0k+2*L0e)
def pert(w):
    M=F(3,2)*(L1e*w+RE*w*w)
    D=F(3,2)*((L1k+2*L1e)*w+(RK+2*RE)*w*w)
    assert M<g # known-direction rank
    return D+(M/g)*D0
c=F(8,10**8)
eta=F(1,2)
# pert(c eta)/eta is increasing in eta since positive linear/quadratic.
upper=pert(c*eta)/eta
assert upper<margin/2
print('static all-direction local residual gain >',margin,'times eta')
print('unit amplitude derivative norm bound',float(D0))
print('local halfwidth coefficient times eta',float(c),'retained local gain >',float(margin-upper),'times eta')
for eta in [F(1,20),F(1,4),F(1,2)]:
    print('eta',eta,'local frequency halfwidth',float(c*eta),'retained local gain',float((margin-upper)*eta))

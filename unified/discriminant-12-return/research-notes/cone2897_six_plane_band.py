"""Phase-independent quantitative sufficient bandwidth with all three axes roll paired.
Two groups of three planes each normalized /sqrt3 (no further scaling).
Base group handles static transport; marker residuals for two groups use sqrt2<3/2.
"""
from fractions import Fraction as F
from cone2887_coherent_derivative import bounds
from cone2890_frequency_design import node_family,design
# Single frequency.
w=F(25,10**9)
pe=F(5059,250)*w+7776*w*w;pk=F(45109,1000)*w+24624*w*w
assert 42/(1-42*pe)<43 and (289+42*pk)/(1-42*pe)<293
assert F(3,125)-pe-(F(9,25)+pe)/16>F(3,2500)
f=F(3,2)
assert F(8,147)-f*(F(40317,500)*w+85536*w*w)>F(1,19)
K=456*f*(w*(293*F(44183,500)+F(68533,250))+w*w*(293*1368576+5588352))
assert K<F(1,2)
print('six-plane phase-independent single-frequency halfwidth',float(w),'max contraction',float(K))
def check(p,I,W):
    Te,Tk,Be,Bk,Je,Jk,Re,Rk=bounds(p,W);Q=I*W**p
    pe=Q*Te;pk=Q*Tk;A=1-42*pe
    if A<=0:return False,None
    K=456*f*Q*(293*Re+Rk)
    return (42/A<43 and (289+42*pk)/A<293 and F(3,125)-pe-(F(9,25)+pe)/16>F(3,2500)
            and F(8,147)-f*Q*Be>F(1,19) and K<F(1,2)),K
for p in (2,3,4,6,8):
    for ratio in (None,F(1,2)):
        r=node_family(p,ratio);_,I,S,Sj=design(r)
        lo,hi=0,10**10
        while hi-lo>1:
            m=(lo+hi)//2
            if check(p,I,F(m,10**9))[0]:lo=m
            else:hi=m
        W=F(lo*95//100,10**9)
        ok,K=check(p,I,W);assert ok
        print('p',p,'ratio',ratio,'certified W exact',W,'W',float(W),'lowest',float(W*min(r)),'K',float(K))

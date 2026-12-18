"""Tighter all-band conserved-reference remainder from a quadratic kernel.
Exact rational shell summation; t upper endpoint used for s <= t-1.
"""
from cone2714_shell_remainder import shell,F,upp
def cap(t,J=128,tlo=None):
    if tlo is None:tlo=t
    s=t-1;pairs,den,miss=shell(J)
    BS=4*s*miss;BR=12*s*miss
    for b,p in enumerate(pairs):
        if not p:continue
        k2=F(b*b,4);o2=3*k2;g2=2+F(3,2)*k2;w2=1+k2
        S=min(4*s,o2*s**3/3,g2*s**3/3,o2*g2*s**5/120)
        R=min(12*s,o2**2*s**5/40,
              4*(s+s*s/2+w2*s**3/3),
              o2**2/24*(s**5/5+s**6/30+w2*s**7/105))
        BS+=F(p,den)*S;BR+=F(p,den)*R
    return F(3,2)/tlo**2*(6*BS+F(49,20)*BR)
if __name__=='__main__':
    for J in (64,128):
        for t in map(F,('1.02','1.04','1.06')):
            print('J',J,'t',float(t),'quadratic-screen remainder cap',upp(cap(t,J)),flush=True)

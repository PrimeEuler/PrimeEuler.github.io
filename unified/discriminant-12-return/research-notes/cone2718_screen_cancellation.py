"""Exact screened R2+R3 conservation cancellation and all-band remainder.
No dynamic Fourier FFT. Shell masses from cone2714.
"""
from cone2714_shell_remainder import shell,F,upp
def cap(t,J=128):
    s=t-1;pairs,den,miss=shell(J)
    # Uniform: S kernel difference <=2, |delta S|<=2, |delta r|<=4.
    BS=4*s*miss;BR=4*s*miss
    for b,p in enumerate(pairs):
        if not p:continue
        k2=F(b*b,4);o2=3*k2;w2=1+F(3,2)*k2
        S=min(4*s,o2*s**3/3,2*s*s+w2*s**3/3,o2*(s**4/12+w2*s**5/120))
        R=min(4*s,o2*o2*s**5/120)
        BS+=F(p,den)*S;BR+=F(p,den)*R
    # 3 sqrt(6)<7.35. S factor 18||T_U||<=6.
    return F(3,2)/t**2*(6*BS+F(735,100)*BR)
if __name__=='__main__':
    for J in (64,128):
        for t in map(F,('1.02','1.04','1.06')):
            print('J',J,'t',float(t),'cancellation all-band physical W remainder cap',upp(cap(t,J)),flush=True)

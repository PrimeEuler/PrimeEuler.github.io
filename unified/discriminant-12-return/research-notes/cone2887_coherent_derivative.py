"""Frequency derivative bounds for centered full response and odd contrasts.
All arithmetic is exact rational. p>=1, 0<=frequency<=W.
Proof uses product differentiation and integral representation of J.
"""
from fractions import Fraction as F
def T(p,W):
    assert p>=1 and W>=0
    W=F(W)
    A=48+72*W;Ak=60+144*W;B=72;Bk=144
    Ie=A*6**p+p*B*6**(p-1)
    Ik=Ak*6**p+A*p*6**p+p*Bk*6**(p-1)+p*(p-1)*B*6**(p-1)+6*W*Ie
    return 6*Ie,6*Ik
def bounds(p,W):
    Te,Tk=T(p,W);T1e,T1k=T(p+1,W)
    Be,Bk=11*Te,11*Tk
    Je,Jk=66*T1e/(p+1),66*T1k/(p+1)
    Re,Rk=Je+2*Be,Jk+2*Bk+Be
    return Te,Tk,Be,Bk,Je,Jk,Re,Rk
if __name__=='__main__':
    # At W=0, p=2 derivative/2 must recover G2883's Taylor bounds.
    Te,Tk,Be,Bk,Je,Jk,Re,Rk=bounds(2,0)
    assert (Be/2,Bk/2,Je/2,Jk/2,Re/2,Rk/2)==(85536,270864,1197504,4961088,1368576,5588352)
    for p in range(1,9):
        v=bounds(p,F(1,10))
        print('p',p,'W=.1','T E,k',v[:2],'B E,k',v[2:4],'J E,k',v[4:6],'R E,k',v[6:])

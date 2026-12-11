from fractions import Fraction as F
from math import isqrt

def pairs(N):
    return [(a,N//a) for a in range(1,isqrt(N)+1) if N%a==0]

def stations(N,h):
    return [(h*a,h*b) for a,b in pairs(N)]

for n in range(1,101):
    old=stations(n,F(1)); new=stations(4*n,F(1,2))
    assert set(old)<=set(new)
    for a,b in new:
        T=(a+b)/2; X=(b-a)/2
        assert T*T-X*X==n
    # original unit-step omitted link: L=4n-1, a=1/2, b=2n
    L=4*n-1; j=F(L,4); w=F(L+1,4)
    assert w==n
    assert (j+F(1,2))**2-j*j==n
    assert (L+2)%2==L%2
    assert (j+F(1,2))-(j-F(1,2))==1
    # reconstruct squared ladder weights and diagonal Casimir defects
    for i in range(L+1):
        m=-j+F(i,2)
        up=(j-m)*(j+m+1) if i+2<=L else 0
        dn=(j+m)*(j-m+1) if i>=2 else 0
        defect=j*(j+1)-m*m-(up+dn)/2
        assert defect== (w/2 if i in (1,L-1) else 0)
    assert (j+1)-(j+F(1,2))==F(1,2)
print('PASS: 100 product shells; 20200 Casimir diagonal checks')
for a,b in stations(28,F(1,2)):
    T=(a+b)/2; X=(b-a)/2
    print('n=7',a,b,'T',T,'X',X,'tide',X*X/7)

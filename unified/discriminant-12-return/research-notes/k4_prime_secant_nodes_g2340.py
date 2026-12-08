from fractions import Fraction as F
from math import isqrt
for n in range(2,1001):
    ds=[k for k in range(1,n+1) if n%k==0]
    for k in ds:
        a=n//k; T=F(a+k,2); X=F(a-k,2)
        assert T*T-X*X==n
        assert F(n+1,2)-T==F((a-1)*(k-1),2)
        assert X==F(n-k*k,2*k)
        assert n+1-(a+k)==(a-1)*(k-1)
    assert [k for k in range(1,n+1) if k*(n+1-k)==n]==[1,n]
    assert sum(k*(n+1-k)>n for k in range(1,n+1))==n-2
    assert (len(ds)==2)==all(n%k for k in range(2,isqrt(n)+1))
    if n in [5,7,11,12,25,35,49,77,121]:
        print(n,[(k,n//k,k+n//k) for k in ds])
print('PASS: 999 shells')

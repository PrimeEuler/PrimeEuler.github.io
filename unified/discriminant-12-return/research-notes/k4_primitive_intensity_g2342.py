from fractions import Fraction as F
from math import isqrt
N=1024
D=[[] for _ in range(N+1)]
for d in range(1,N+1):
    for n in range(d,N+1,d): D[n].append(d)
def chi(n): return {1:1,5:-1,7:-1,11:1}.get(n%12,0)
# All ordered factor stations. Weight equals reciprocal outer intensity of row label.
for signed in (False,True):
    w=[F(0)]+[F(chi(n) if signed else 1,n) for n in range(1,N+1)]
    A=[F(0)]+[sum(w[d] for d in D[n]) for n in range(1,N+1)]
    inv=[F(0)]*(N+1); inv[1]=F(1)
    mu=[0]*(N+1); mu[1]=1
    for n in range(2,N+1):
        mu[n]=-sum(mu[d] for d in D[n][:-1])
        inv[n]=-sum(A[d]*inv[n//d] for d in D[n][1:])
    # Logarithmic prime-power generator of the divisor response, with the principal part removed.
    for n in range(1,N+1):
        assert sum(mu[d]*A[n//d] for d in D[n])==w[n]
        assert sum(A[d]*inv[n//d] for d in D[n])==(n==1)
        # Formal log with prime-power coefficients, verify using local Euler polynomial expansion.
        ps=[p for p in D[n] if p>1 and len(D[p])==2]
        expected=F(1)
        for p in ps:
            e=0; t=n
            while t%p==0: e+=1; t//=p
            expected*=sum(w[p]**j for j in range(e+1))
        assert A[n]==expected
    print('signed',signed,'checks',N,'A35',A[35],'A121',A[121])
# Normalized half-angle spinor tensor product: matched channels vs mixed channels.
for a in range(2,40):
    for b in range(2,40):
        pp=F(a*b,(a+1)*(b+1)); mm=F(1,(a+1)*(b+1))
        assert mm/pp==F(1,a*b)
        assert mm/(pp+mm)==F(1,a*b+1)
        assert pp+mm+F(a+b,(a+1)*(b+1))==1
print('tensor checks',38**2,'PASS')

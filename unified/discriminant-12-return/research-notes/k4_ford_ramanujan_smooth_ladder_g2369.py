from fractions import Fraction as F
from math import gcd, isqrt, pi
import numpy as np
from scipy.integrate import solve_ivp
# Ford stages and exact Ramanujan sums.
N=128
mu=[0]*(N+1); mu[1]=1
for n in range(2,N+1): mu[n]=-sum(mu[d] for d in range(1,n) if n%d==0)
err=0.; count=0
for q in range(2,N+1):
    a=np.array([a for a in range(1,q) if gcd(a,q)==1]); R=F(1,2*q*q)
    assert R/F(1,2)==F(1,q)**2
    for k in range(0,65):
        c=sum(d*mu[q//d] for d in range(1,q+1) if q%d==0 and k%d==0)
        z=np.exp(-2j*pi*k*a/q).sum(); err=max(err,abs(z-c)); assert abs(z-c)<1e-9
        if len(a)==q-1: assert c==(q-1 if k%q==0 else -1)
        count+=1
print('Ford Fourier checks',count,'max residual',err)
# Denominator tangency compatibility exactly coprimality; construct a/b,c/d with determinant 1.
count=0
for n in range(2,1001):
    ds=[d for d in range(1,n+1) if n%d==0]; cop=[d for d in ds if gcd(d,n//d)==1]
    primes=[d for d in ds if d>1 and all(d%j for j in range(2,isqrt(d)+1))]
    assert len(cop)==2**len(primes)
    for b in cop:
        d=n//b
        a=pow(d,-1,b) if b>1 else 1
        c=(a*d-1)//b
        assert a*d-b*c==1 and gcd(a,b)==gcd(c,d)==1
        assert (F(a,b)-F(c,d))**2==4*F(1,2*b*b)*F(1,2*d*d)
        count+=1
print('coprime factor stations',count)
for q in [5,7,11,12,13,23]:
    a=[a for a in range(1,q) if gcd(a,q)==1]
    print('stage',q,'count',len(a),'weighted DC',F(len(a),q),'weighted k1',F(mu[q],q))
# Exact smooth-wave Floquet at common square phase-sum frequency; contrast weak prediction.
b=.05; O=np.sqrt(1+b)+np.sqrt(1-b)
for B in [2,8,32]:
    for r in [1,3,5,7,11,23]:
        def rhs(t,y):
            f=np.tanh(B*np.sin(t))/np.tanh(B)
            return (np.array([[0,r],[-r*(1+b*f),0]])@y.reshape(2,2)).ravel()/O
        def run(tol):
            sol=solve_ivp(rhs,[0,2*pi],np.eye(2).ravel(),method='DOP853',rtol=tol,atol=tol*.01,max_step=2*pi/(80*r)); M=sol.y[:,-1].reshape(2,2)
            assert sol.success and abs(np.linalg.det(M)-1)<1e-8
            return np.trace(M)/2
        a=run(2e-10); c=run(2e-12); assert abs(a-c)<1e-8
        g=O/(2*pi)*np.arccosh(max(1,abs(c)))
        print('smooth',B,r,'D',format(c,'.12g'),'mu',format(g,'.10g'))
print('PASS')

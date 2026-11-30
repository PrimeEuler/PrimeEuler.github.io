import numpy as np
from scipy.special import hyp2f1, gammaln
from scipy.integrate import quad
from scipy.special import eval_genlaguerre
from math import sqrt, exp

def R(n,l,r):
    return 2/n**2*exp((gammaln(n-l)-gammaln(n+l+1))/2)*(2*r/n)**l*np.exp(-r/n)*eval_genlaguerre(n-l-1,2*l+1,2*r/n)

def integ(n,b,k):
    p=n-2; z=2/(n*b)
    pref=exp(gammaln(k+1)+gammaln(p+4)-gammaln(4)-gammaln(p+1)-(k+1)*np.log(b))
    if abs(1-z)<1e-10: return pref*hyp2f1(-p,k+1,4,z)
    return pref*(1-z)**p*hyp2f1(-p,3-k,4,z/(z-1))

def dip(n):
    pref=4/n**3/sqrt((n-1)*n*(n+1))
    d1=2*pref*integ(n,1+1/n,4)
    d2=(2/9)/sqrt(120)*(4/9)*pref*integ(n,1/3+1/n,6)
    return d1,d2

for n in range(2,12):
    d1,d2=dip(n)
    assert abs(d1-quad(lambda r:R(1,0,r)*R(n,1,r)*r**3,0,np.inf)[0])<1e-9
    assert abs(d2-quad(lambda r:R(3,2,r)*R(n,1,r)*r**3,0,np.inf)[0])<1e-9
T=81*sqrt(30)/256
for N in [2,3,4,5,8,16,32,64,128,256,512,1024]:
    a=np.array([dip(n) for n in range(2,N+1)])
    total=np.sum(a[:,0]*a[:,1]); print(N,total,total/T,np.sum(a[:,0]**2)/3, np.sum(a[:,1]**2)*4/15)
print('target',T,'angular',2/(3*sqrt(5)), 'z2',T*2/(3*sqrt(5)))
import sympy as s
from sympy.physics.hydrogen import R_nl
from fractions import Fraction as F
r=s.symbols('r',positive=True)
def exact_product(n):
    return s.simplify(s.sqrt(30)*s.integrate(R_nl(1,0,r)*R_nl(n,1,r)*r**3,(r,0,s.oo))*s.integrate(R_nl(3,2,r)*R_nl(n,1,r)*r**3,(r,0,s.oo)))
def prod(n):
    return F(82944*n**9,(n-3)**2*(n+1)**4*(n+3)**6)*F((n-1)*(n-3),(n+1)*(n+3))**(n-2)
for n in range(2,8):
    v=exact_product(n);print('exact',n,v)
    if n>=4: assert F(int(v.p),int(v.q))==prod(n)
    assert abs(float(v)/sqrt(30)-np.prod(dip(n)))<1e-9
v=[exact_product(n) for n in (2,3)]
partial=sum((F(int(x.p),int(x.q)) for x in v),F(0))+sum((prod(n) for n in range(4,257)),F(0))
assert partial<F(17,2)
assert F(82944)*F(257,254)**2<86000
upper=F(17,2)+F(86000,2*256**2)
target=F(2430,256)
assert upper<target
print('scaled exact partial',float(partial),'scaled certified upper',upper,float(upper),'target',target,float(target))
print('continuum radial contribution lower bound',float(target-upper)/sqrt(30))

import sympy as s
import mpmath as mp
r=s.symbols('r', positive=True)
P=r**3/3+r**2/2
L=lambda p: -s.diff(p,r,2)/2+(1-1/r)*s.diff(p,r)+3*p/r**2
assert s.expand(L(P)-r*r)==0
avg=lambda p:s.integrate(4*r*r*s.exp(-2*r)*p,(r,0,s.oo))
assert s.Rational(2,15)*avg(r*r*P)==5
assert s.Rational(2,15)*avg(r**4)==3
assert s.Rational(2,3)*avg(r*r)==2
for n in range(3,13):
    R= s.Rational(2,n*n)*s.sqrt(s.factorial(n-3)/s.factorial(n+2))*s.exp(-r/n)*(2*r/n)**2*s.assoc_laguerre(n-3,5,2*r/n)
    I=s.integrate(s.expand(2*r**4*R*s.exp(-r)),(r,0,s.oo))
    closed=64*s.Integer(n)**4/s.Integer(n+1)**8*s.sqrt((n-2)*(n-1)*n*(n+1)*(n+2))*s.Rational(n-1,n+1)**(n-4)
    assert s.simplify(I-closed)==0
print('PASS inhomogeneous equation, three exact full moments, ten exact radial integrals')
mp.mp.dps=40
M=10000
sums=[mp.mpf(0) for _ in range(3)]
for n in range(3,M+1):
    t=mp.mpf(n); d=(1-1/t**2)/2
    w=mp.mpf(2)/15*4096*t**8/(t+1)**16*(t-2)*(t-1)*t*(t+1)*(t+2)*((t-1)/(t+1))**(2*n-8)
    for i,p in enumerate([0,1,-1]):sums[i]+=w*d**p
for p,total,B,factor in zip([0,1,-1],[3,2,5],sums,[1,mp.mpf('0.5'),mp.mpf(9)/4]):
    err=mp.mpf(8192)/15*factor/(2*M*M)
    print('r=',p,'bound partial=',mp.nstr(B,17),'continuum upper=',mp.nstr(total-B,17),'tail bound=',mp.nstr(err,8),'continuum fraction interval=',mp.nstr((total-B-err)/total,13),mp.nstr((total-B)/total,13))

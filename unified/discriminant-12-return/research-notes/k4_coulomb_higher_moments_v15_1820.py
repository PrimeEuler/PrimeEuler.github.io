import sympy as s
import mpmath as m
r=s.symbols('r',positive=True)
L=lambda p:s.expand(-s.diff(p,r,2)/2+(1-1/r)*s.diff(p,r)+3*p/r**2)
avg=lambda p:s.integrate(4*r*r*s.exp(-2*r)*p,(r,0,s.oo))*s.Rational(2,15)
p=r*r; q=L(p); t=L(q)
M=[avg(p*p),avg(p*q),avg(q*q),avg(q*t),avg(t*t)]
print('radial iterates',p,q,t,'moments',M)
m.mp.dps=35
S=lambda k:m.mpf(8192)/15*(1+4*k*k)/(1+k*k)**7*m.exp(-4*m.atan(k)/k)/(-m.expm1(-2*m.pi/k)) if k else m.mpf(8192)/15*m.exp(-4)
for j in range(5):
 C=m.quad(lambda k:S(k)*k*((1+k*k)/2)**j,[0,.1,1,4,16,m.inf])
 B=m.fsum(m.mpf(8192)/15*n**8*m.mpf((n*n-1)*(n*n-4)*n)/(n+1)**16*(m.mpf(n-1)/(n+1))**(2*n-8)*((1-m.mpf(1)/n**2)/2)**j for n in range(3,10001))
 err=m.mpf(8192)/30/10000**2/2**j
 exact=m.mpf(str(M[j].p))/int(M[j].q)
 assert 0<exact-B-C<err
 print(j,'full',M[j],'continuum',m.nstr(C,20),'fraction',m.nstr(C/exact,12),'tail',m.nstr(exact-B-C,12))
# Imaginary-frequency susceptibility: subtract two finite odd terms.
# remainder = 2/y^4 integral d^5/(d^2+y^2) dmu; asymptotic y^-11/2.
# S(d) ~ A d^-11/2, A=2^(17/2)/(15*pi)
A=2**(m.mpf(17)/2)/(15*m.pi)
# correction coefficient 2 A * integral t^-1/2/(1+t^2) dt = sqrt(2)*pi*A
coef=m.sqrt(2)*m.pi*A
print('imaginary frequency remainder coefficient',m.nstr(coef,20))
for y in [100,10000,1000000]:
 y=m.mpf(y)
 C=m.quad(lambda t: 2*y**(m.mpf(3)/2)*S(m.sqrt(2*y*t-1))*(y*t)**5/(y*y*(1+t*t)),[1/(2*y),1/y, .01,1,100,m.inf]) if False else m.quad(lambda k:2*y**(m.mpf(3)/2)*S(k)*k*((1+k*k)/2)**5/(((1+k*k)/2)**2+y*y),[0,1,10,m.sqrt(y),10*m.sqrt(y),m.inf])
 print('scaled continuum remainder',int(y),m.nstr(C,15))

import mpmath as m
m.mp.dps=40

def density(k):
    if not k: return m.mpf(8192)/15*m.exp(-4)
    return m.mpf(8192)/15*(1+4*k*k)/(1+k*k)**7*m.exp(-4*m.atan(k)/k)/(-m.expm1(-2*m.pi/k))

def radial(k):
    return m.quad(lambda r:2*m.sqrt(2/(m.pi*k))*r**3*m.exp(-r)*m.coulombf(2,-1/k,k*r),[0,1,4,12,30,60,120,m.inf])
for k in map(m.mpf,['0.2','0.5','1','2']):
    v=2*radial(k)**2/15
    assert abs(v/density(k)-1)<m.mpf('1e-28')
    print('radial check',k,m.nstr(v,18))
for p,total in [(0,3),(1,2),(-1,5)]:
    C=m.quad(lambda k:density(k)*k*((1+k*k)/2)**p,[0,.1,1,4,16,m.inf])
    B=m.fsum(m.mpf(8192)/15*n**8*m.mpf((n-2)*(n-1)*n*(n+1)*(n+2))/(n+1)**16*(m.mpf(n-1)/(n+1))**(2*n-8)*((1-m.mpf(1)/n**2)/2)**p for n in range(3,10001))
    tail=m.mpf(8192)/30/10000**2*({0:1,1:m.mpf('.5'),-1:m.mpf(9)/4}[p])
    assert 0<total-B-C<tail
    print('moment',p,'continuum',m.nstr(C,25),'fraction',m.nstr(C/total,18),'missing bound tail',m.nstr(total-B-C,12))
print('threshold',m.nstr(density(0),25))

import mpmath as m
m.mp.dps=40

def dip(k):
    eta=-1/k; a=2-1j*eta
    C=2*m.exp(-m.pi*eta/2)*abs(m.gamma(2+1j*eta))/6
    def lap(b,j):
        z=2j*k/(b+1j*k)
        return m.re(m.factorial(j)/(b+1j*k)**(j+1)*(1-z)**(-a)*m.hyp2f1(a,3-j,4,z/(z-1)))
    f=m.sqrt(2/m.pi)*C*k*k
    return 2*f*lap(1,4), (m.mpf(8)/81/m.sqrt(120))*f*lap(m.mpf(1)/3,6)

def integr(k,i):
    d,e=dip(k)
    return [d*e,d*d/3,e*e*4/15][i]
for k in map(m.mpf,['0.1','0.5','1','3']):
    d,e=dip(k)
    print('k',k,'D,E',m.nstr(d,18),m.nstr(e,18))
    for j,b,pref,expected in [(4,1,2,d),(6,m.mpf(1)/3,m.mpf(8)/81/m.sqrt(120),e)]:
        val=m.quad(lambda r: m.sqrt(2/m.pi)*m.coulombf(1,-1/k,k*r)*pref*r**(j-2)*m.exp(-b*r),[0,1,5,15,40,100,250])
        print('direct error',m.nstr(abs(val-expected),8))
for i in range(3):
    v=m.quad(lambda k:integr(k,i),[0,.01,.1,.3,1,3,10,30,m.inf]);print('integral',i,m.nstr(v,30))
    if i==0:
        target=81*m.sqrt(30)/256
        print('fraction',m.nstr(v/target,25),'bound inferred',m.nstr(target-v,25))
# Independent bound sum, using the exact term from v15.1667, not continuum subtraction.
def term(n):
    return 82944*n**9/((n-3)**2*(n+1)**4*(n+3)**6)*m.exp((n-2)*(m.log1p(-2/(n+1))+m.log1p(-6/(n+3))))/m.sqrt(30)
# nsum uses high precision extrapolation, not interval certification.
bound=(m.mpf(524288)/15625-m.mpf(3645)/128)/m.sqrt(30)+m.nsum(term,[4,m.inf])
cont=m.quad(lambda k:integr(k,0),[0,.01,.1,.3,1,3,10,30,m.inf])
print('independent bound',m.nstr(bound,30),'closure residual',m.nstr(bound+cont-81*m.sqrt(30)/256,15))

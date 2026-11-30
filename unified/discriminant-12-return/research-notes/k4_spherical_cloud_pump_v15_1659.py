import numpy as np
from scipy.special import spherical_jn, lpmv
from scipy.optimize import brentq
from scipy.integrate import quad
from math import factorial, pi
# reduced radial u=x j_l(x); complementary derivative
for l in (0,1,2,3):
    u=lambda x:x*spherical_jn(l,x)
    du=lambda x:spherical_jn(l,x)+x*spherical_jn(l,x,True)
    def roots(f):
        xx=np.linspace(.001,40,10000); return [brentq(f,a,b) for a,b in zip(xx[:-1],xx[1:]) if f(a)*f(b)<0]
    nodes=roots(u); peaks=roots(du)
    for n in range(3):
        a,b=nodes[n:n+2]; p=next(p for p in peaks if a<p<b)
        print('radial',l,n+1,a,b,p,(p-a)/(b-a))
# Classical double-phase orbital direction vs quantum polar marginal in z=cos(theta)
for l,m in [(1,0),(1,1),(2,0),(2,1),(2,2),(3,0),(3,2)]:
    s=np.sqrt(1-m*m/(l*(l+1)))
    norm=(2*l+1)/2*factorial(l-abs(m))/factorial(l+abs(m))
    q=lambda z:norm*lpmv(abs(m),l,z)**2
    # integrate classical density via z=s*sin(theta) substitution; avoid endpoint singularity
    tv=.5*(quad(lambda theta:abs(1/pi-q(s*np.sin(theta))*s*np.cos(theta)),-pi/2,pi/2,epsabs=1e-11,limit=300)[0]+quad(q,-1,-s)[0]+quad(q,s,1)[0])
    print('cloud',l,m,s,s*s/2,quad(lambda z:z*z*q(z),-1,1)[0],tv)
# autonomous conservative oscillator and longitudinal phase: Q=cos chi, P=-sin chi.
# phase rate proportional to Q^2 (antinodes), over half-period chi=pi*t.
# normalize integrated phase to pi. sigma=cos(pi*t+sin(2*pi*t)/2).
# compare node gate P^2 and uniform using weak moments.
from scipy.integrate import solve_ivp
for mode in ['antinode','node','uniform']:
    sign={'antinode':1,'node':-1,'uniform':0}[mode]
    def rhs(t,y):
        sig=np.cos(pi*t+sign*np.sin(2*pi*t)/2)
        return [t*t*sig,t*(1-t)*(1-2*t)*sig/12,(1-t)**2*sig*y[0]]
    J,h=solve_ivp(rhs,(0,1),np.zeros(3),rtol=2e-12,atol=2e-14).y[1:,-1]; b=.003; h0=1/180
    zz=[0,1,.5,h/(h+h0),np.clip((b-h)/(h0-h),0,1)]
    def val(z):return 2*np.sqrt(z*(1-z))*J*min(1,b/(z*h0+(1-z)*h))
    z=max(zz,key=val);print('pump',mode,J,h,z,val(z),val(z)/.004684587174002347)

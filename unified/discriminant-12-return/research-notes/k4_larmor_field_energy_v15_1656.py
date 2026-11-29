import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
import sympy as s
c=.4281716740068322;k=.6621036032049725; gamma=1.76085963e11; d=.1; T=.01; R=d/2; mu0=4*np.pi*1e-7; V=4*np.pi*R**3/3
C=V*R**2/(5*mu0); B0=.01
p=lambda t:t*(1-t)
sig=lambda t:k*(1-2*t)*(1+2*p(t))/(12*p(t)**2)
t=s.symbols('t'); pp=t*(1-t); ds=s.lambdify(t,s.diff(k*(1-2*t)*(1+2*pp)/(12*pp**2),t),'numpy')
phi=lambda t:np.arccos(sig(t))
rate=lambda t:-ds(t)/np.sqrt(1-sig(t)**2)
print('C',C,'bias energy',V*B0**2/(2*mu0),'phase area',phi(c)/gamma,'total',np.pi/gamma,'center gradient',4*k/(gamma*d*T))
for M in [32,64,128,256,512]:
    dmax=brentq(lambda r:r-phi(r)/M-c,c,.5)
    def gap(r):
        l=r-phi(r)/M
        return np.sin(phi(r))/M-(c-l)-quad(sig,c,r,epsabs=1e-14)[0]
    r=brentq(gap,c,dmax,xtol=1e-15); l=r-phi(r)/M
    G=M/(gamma*d*T); peak=C*G**2
    action=C/(gamma*d)**2/T*(2*M*phi(r)+2*quad(lambda t:rate(t)**2,r,.5,epsabs=1e-12)[0])
    print(M,'duration',T*(r-l),'G',G,'Bdiff',G*d,'peak',peak,'integrated',action,'lower',C*np.pi**2/(gamma*d)**2/T)
# exact spatial coefficient via sphere radial moment
r,Rx=s.symbols('r R',positive=True); assert s.simplify(s.integrate(4*s.pi*r**4*2/3,(r,0,Rx))-8*s.pi*Rx**5/15)==0

import numpy as np
from fractions import Fraction as F
from math import pi,sqrt,log
from scipy.integrate import quad
# Square selector from oriented upper/lower quadrature; compare weak closed-path work.
a=sqrt(2)+sqrt(3); L=log((a+1)/(a-1)); D=log((a+1)/a)/L
q=lambda u:(a+1)*np.exp(-L*u)-a
w=lambda u:q(u)**2
c=quad(lambda u:w(u)*np.cos(2*pi*u),0,1,epsabs=1e-13)[0]-1j*quad(lambda u:w(u)*np.sin(2*pi*u),0,1,epsabs=1e-13)[0]
print('expanding node fraction',D,'midpoint q',q(.5),'equal-duty work fraction',1-w(.5),'sinusoidal work fraction',pi*abs(c))
# Work normalized by b A² per pump period. Square up at u=0, down at D.
assert abs(q(D))<1e-14
for N in [4,8,16,32,64,128,256,1024]:
    u=np.arange(N+1)/N
    i=np.argmin(abs(q(u)))
    # ramp over one cell at start/nearest node, piecewise linear pump; exact work quadrature
    up= N*quad(w,0,1/N,epsabs=1e-13)[0]
    down=N*quad(w,i/N,(i+1)/N,epsabs=1e-13)[0]
    print('ramp',N,'node',i/N,'work',up-down)
# Exact archived null station products; closed centered-work telescopes when k affine in W_G.
for n in [2,3,4,5,10,32,128,1024]:
    T=F(n+1,2); m=[F(2*i-n,2) for i in range(n+1)]
    G=[T*T-x*x for x in m]; R=[g-F(1,4) for g in G]
    for x,g,r in zip(m,G,R):
        wp=T*T-(x+F(1,2))**2; wm=T*T-(x-F(1,2))**2
        assert (wp+wm)/2==r and wm-wp==2*x
    path=list(range(n+1))+list(range(n-1,-1,-1))
    work=sum((R[i]+R[j])*(G[j]-G[i])/4 for i,j in zip(path,path[1:]))
    assert work==0
    print('mesh',n,'shift',float(F(1,2)/T),'work',work)
# Fejer bounded odd-harmonic approximants to square wave: degrees M odd.
for M in [1,3,7,15,31,63,127]:
    k=np.arange(1,M+1,2); coeff=4/pi*(1-k/(M+1))/k
    phase=np.linspace(0,2*pi,16385); f=coeff@np.sin(k[:,None]*phase)
    assert max(abs(f))<=1+1e-12
    # derivative peak attained at 0 by triangle inequality; first harmonic normalized by actual range
    print('Fejer',M,'max',max(abs(f)),'slew',sum(k*coeff),'c1',coeff[0]/2,'range_matched_c1',coeff[0]/(2*max(abs(f))))
print('PASS')

import numpy as np
from math import pi,sqrt,asin
# One high-stiffness pulse, launched at a displacement extremum.
# Units m=1, kL=.8, initial x=1,p=0.
L=.8
for H in [1.2,1.6,2.4,4.0,8.0]:
    G=1.25
    t=asin(sqrt((G-1)*L/(H-L)))/sqrt(H)
    x= np.cos(sqrt(H)*t); p=-sqrt(H)*np.sin(sqrt(H)*t)
    on=(H-L)/2; off=-(H-L)*x*x/2
    E=(p*p+L*x*x)/2
    assert abs(E/(L/2)-G)<1e-12
    assert abs(E-L/2-on-off)<1e-12
    # Ideal recovery fraction of turn-off work required for given efficiency.
    # No holding or switching losses included.
    print(f'{H:g} {t:.9f} {on:.9f} {-off:.9f} {on+off:.9f} {(on+off)/on:.9f}')
# Pulse timing on prescribed cosine: maximum net work for a single pulse
# of fixed angular duration ell occurs with midpoint at pi/4.
for ell in [.1,.25,.5,1.,pi/2]:
    theta=np.linspace(0,pi,100001)
    w=np.cos(theta)**2-np.cos(theta+ell)**2
    assert abs(w.max()-np.sin(ell))<1e-9
    print('prescribed',ell,w.max(),(pi/4-ell/2))
print('PASS')

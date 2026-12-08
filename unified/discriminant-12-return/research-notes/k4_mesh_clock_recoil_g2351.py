import numpy as np
from scipy.integrate import solve_ivp, quad
from fractions import Fraction as F
from math import pi
# Spatial period 2u for each alternating branch clock.
for vG,vE in [(F(1),F(1)),(F(1,2),F(1)),(F(2),F(1))]:
    uE,uG=F(1,2),F(1,4)
    ratio=(vG/uG)/(vE/uE)
    print('clock',vG,vE,ratio)
# Prescribed receiver x=cos(t), k=1+b sign(sin(2t+phi)).
# Four signed jumps per receiver period; work divided by b.
for phi in [0,pi/4,pi/2,pi,3*pi/2]:
    ts=[(j*pi-phi)/2 for j in range(-4,9)]
    W=sum((-1)**j*np.cos(t)**2 for j,t in zip(range(-4,9),ts) if -1e-12<=t<2*pi-1e-12)
    assert abs(W-2*np.cos(phi))<1e-12
    print('phase',phi,'work/b',W)
# finite autonomous smooth pump, rotor phase phi, stiffness 1+b*tanh(B sin phi)
b=.2; B=8.; I=4.
def f(phi):return np.tanh(B*np.sin(phi))
def df(phi):return B*np.cos(phi)/np.cosh(B*np.sin(phi))**2
def rhs(t,y):
    x,p,phi,P=y
    return [p,-(1+b*f(phi))*x,P/I,-.5*b*df(phi)*x*x]
for phase in [0,pi/2,pi]:
    y0=[.1,0.,phase,2*I]
    s=solve_ivp(rhs,[0,200],y0,rtol=2e-11,atol=2e-13,max_step=.025,dense_output=True)
    assert s.success
    x,p,phi,P=s.sol(np.linspace(0,200,20001)); E=(p*p+(1+b*f(phi))*x*x)/2; R=P*P/(2*I); H=E+R
    err=max(abs(H-H[0])); assert err<1e-7
    assert max(E)<=H[0]+1e-7
    print('rotor',phase,'E0',E[0],'Emax',max(E),'Eend',E[-1],'omega_min',min(P/I),'omega_max',max(P/I),'drift',err)
print('PASS')

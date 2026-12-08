import numpy as np
from scipy.optimize import minimize_scalar
from math import pi
# omega0=1. Square wave +/-1, period pi for fundamental pump Omega=2.
def discr(r,b,O=2.):
    a=r*np.sqrt(1+b); c=r*np.sqrt(1-b)
    A=a*pi/O; C=c*pi/O
    return np.cos(A)*np.cos(C)-.5*(a/c+c/a)*np.sin(A)*np.sin(C)
def growth(r,b,O=2.):
    return np.arccosh(max(1.,abs(discr(r,b,O))))*O/(2*pi)
def center(b):return np.sqrt(1+b)+np.sqrt(1-b)
# At phase-sum center, A+C=r*pi. Odd r: D=-1-(Q-1)*sin(A)^2.
for b in [.01,.05,.1,.2]:
    O=center(b); Q=1/np.sqrt(1-b*b)
    for r in range(1,202,2):
        A=r*np.sqrt(1+b)*pi/O
        assert abs(discr(r,b,O)-(-1-(Q-1)*np.sin(A)**2))<1e-12
        assert growth(r,b,O)<=O/(2*pi)*np.arctanh(b)+1e-10
    print('b',b,'center',O,'weak',b/pi)
    for r in [1,3,5,7,11,23,47,95]:
        print(r,*(f'{v:.10g}' for v in [growth(r,b),growth(r,b,O),growth(r,b,O)/(b/pi)]))
# Exact equal-duration square wave centered envelope: cos(r*pi*delta/2), delta=(sqrt(1+b)-sqrt(1-b))/(sqrt(1+b)+sqrt(1-b)).
# Finite slew: matched peak tanh(B sin phi), Fourier coefficients and weak rate ratio.
for B in [2,8,32]:
    t=np.arange(65536)*2*pi/65536; f=np.tanh(B*np.sin(t))/np.tanh(B); c=np.fft.rfft(f)/len(t)
    print('slew',B,[(r,round(r*abs(c[r])/abs(c[1]),8)) for r in [1,3,5,7,11,23,47,95]])
print('PASS')

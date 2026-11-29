import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
b=.003;h0=1/180

def coeff(c):
    k=4*c*c*(1-c)/(1-2*c*c)
    A=(2*c**4-6*c**3+9*c*c-4*c)/(12*c*c-6)
    def v(t):return t*(1-t)*(1-2*t)/12
    def sig(t):
        p=t*(1-t);return k*(1-2*t)*(1+2*p)/(12*p*p)
    J=2*(quad(v,0,c,epsabs=1e-14)[0]+quad(lambda t:v(t)*sig(t),c,.5,epsabs=1e-14)[0])
    h=2*(quad(lambda t:A*t*t+t**4/6-t**3/3,0,c,epsabs=1e-14)[0]+quad(lambda t:k*v(t)*sig(t),c,.5,epsabs=1e-14)[0])
    z=(b-h)/(h0-h)
    return k,J,h,z

def f(c):
    k,J,h,z=coeff(c);return k*J*(1-2*z)-z*(h0-h)
for c in [.01,.4,.428,.4282,.49,.499999]:print('selector',c,f(c))
c=brentq(f,.4,.49,xtol=1e-14);k,J,h,z=coeff(c);q=np.sqrt(z*(1-z));lam=z/(q*k)
print('root',c,'k J h z',k,J,h,z,'P',2*q*J,'lambda',lam,'residual',f(c))
print('endpoint residuals',-b, (1-2*((b-1/480)/(h0-1/480)))/192-((b-1/480)/(h0-1/480))*(h0-1/480))

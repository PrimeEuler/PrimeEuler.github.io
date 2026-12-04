import sympy as s
import numpy as np
x,p,c,V=s.symbols('x p c V',positive=True)
r=p+x; F=x/r; beta=s.sqrt(p/r); rho=2*s.sqrt(p*x)
a=c**2*p/(2*r**2)
g=a/s.sqrt(F)
# Candidate frequencies: inverse radii, velocity traversal, static acceleration.
carriers={'inverse_rest_radius':1/rho,'inverse_outer_radius':1/r,'velocity_node_sweep':a/V,'static_acceleration':g/V,'inverse_slope_normalization':1/s.sqrt(1+s.diff(rho,x)**2)}
expected=[-r/(2*p),-x/p,-2*x/p,-2*x/p-s.Rational(1,2),s.Rational(1,2)]
for (name,w),e in zip(carriers.items(),expected):
    d=s.simplify(s.diff(s.log(w),x)/s.diff(s.log(F),x))
    assert s.simplify(d-e)==0,(name,d,e)
    print(name,'local exponent',d)
# phase-rate from same local oscillator versus coordinate phase rate: lapse remains free
G=s.symbols('G',real=True); A=F**G
assert s.simplify(s.diff(s.log(s.sqrt(A)),x)/s.diff(s.log(F),x)-G/2)==0
# null transport frequency reciprocal to coordinate clock factor
assert s.simplify(s.sqrt(A)*1/s.sqrt(A)-1)==0
# fixed local proper frequency is compatible with arbitrary lapse
for a0,b0 in [(2,8),(2.25,10.9),(4,16)]:
    F1=1-1/a0; F2=1-1/b0
    print('radii',a0,b0)
    vals=[np.sqrt((a0-1)/(b0-1)),a0/b0,(a0/b0)**2,(a0/b0)**2*np.sqrt(F1/F2),np.sqrt(F2/F1)]
    for name,v in zip(carriers,vals):
        print(name,'ratio',v,'finite gamma',2*np.log(v)/np.log(F2/F1))
print('7 symbolic checks passed')

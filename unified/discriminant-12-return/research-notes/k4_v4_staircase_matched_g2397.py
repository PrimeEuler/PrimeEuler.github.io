import numpy as np
from fractions import Fraction as F
from math import sqrt,acos,atan2,pi
q=[11,7,5,1,5,7,11]; X=np.array([-5,-3,-2,0,2,3,5]); w=np.array([1/v for v in q]); w/=w.sum()
assert sum(F(1,v) for v in q)==F(719,385)
L=.8; E0=.4; W=.1
# Hypotheses: metric-linear displacement; index-linear displacement; angle-linear clock surrogate.
def run(z,weights):
    z=np.array(z); weights=np.array(weights); dk=2*W/np.dot(weights,z*z); k=L; x=1.; p=0.; t=0.; work=0.
    for a,v in zip(z,weights):
        f=sqrt(k); R=np.hypot(x,p/f); phase=atan2(-p/f,x); dt=max(0.,(acos(np.clip(a/R,-1,1))-phase)/f)
        x,p=x*np.cos(f*dt)+p/f*np.sin(f*dt),p*np.cos(f*dt)-f*x*np.sin(f*dt)
        assert abs(x-a)<1e-10
        t+=dt; work+=dk*v*x*x/2; k+=dk*v
    t+=(pi/2-atan2(-p/sqrt(k),x))/sqrt(k)
    assert abs((p*p+k*x*x)/2-E0-W)<1e-12
    assert abs(work-W)<1e-12
    return k,t,max(dk*weights),np.dot(weights,z*z)
for a in [.25,.5,.75]:
    for name,z in [('metric',1-(1-a)*(X+5)/10),('index',np.linspace(1,a,7)),('angle',np.cos(np.linspace(0,acos(a),7)))]:
        for kind,weights in [('V4',w),('uniform',np.ones(7)/7)]:
            print(a,name,kind,*['%.9f'%v for v in run(z,weights)])
print('single',run([1],[1]))
# exact variance difference for metric-linear triggers centered at c.
var_v=sum(F(1,v)*int(x)**2 for x,v in zip(X,q))/sum(F(1,v) for v in q)
var_u=F(sum(int(x)**2 for x in X),7)
assert var_v<var_u
print('variance',var_v,var_u,float(var_v),float(var_u))
print('PASS')
from scipy.optimize import brentq
# Centered PWM during a nominal effective-stiffness quarter, sample at low k.
def pwm(H,d,N):
    ke=L+d*(H-L); T=pi/(2*sqrt(ke)); dt=T/N
    x,p=1.,0.; up=down=0.
    def advance(k,t,x,p):
        f=sqrt(k); c=np.cos(f*t); s=np.sin(f*t)
        return c*x+s*p/f,c*p-f*s*x
    for _ in range(N):
        x,p=advance(L,(1-d)*dt/2,x,p); up+=(H-L)*x*x/2
        x,p=advance(H,d*dt,x,p); down+=(H-L)*x*x/2
        x,p=advance(L,(1-d)*dt/2,x,p)
    net=(p*p+L*x*x)/2-E0
    assert abs(net-up+down)<1e-11
    return net,up,down,T
for d in [.25,.5,.75,1.]:
    for N in [1,8,64]:
        if d==1. and N!=1: continue # merge contiguous high-state cells
        H=brentq(lambda H:pwm(H,d,N)[0]-W,L,4,xtol=1e-13)
        net,up,down,T=pwm(H,d,N); assert abs(net-W)<1e-12
        print('PWM',d,N,*['%.9f'%v for v in (H,T,up,down,net)])
print('PWM PASS')

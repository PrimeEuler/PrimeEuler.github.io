import numpy as np
from math import pi,sqrt,atan2
# m=1, initial displacement 1, initial momentum 0, k=.8.
# Trigger equal stiffness increments at prescribed displacement fractions.
def staircase(N,last):
    x,p,k,t,W=1.,0.,.8,0.,0.
    events=[]
    for target in np.linspace(1,last,N):
        w=sqrt(k); R=np.hypot(x,p/w); phase=atan2(-p/w,x)
        end=np.arccos(np.clip(target/R,-1,1)); dt=max(0.,(end-phase)/w)
        x,p=x*np.cos(w*dt)+p/w*np.sin(w*dt),p*np.cos(w*dt)-w*x*np.sin(w*dt)
        t+=dt; dk=.4/N; W+=.5*dk*x*x; k+=dk
        events.append((t,x,k,W))
    # Hold peak stiffness until first zero, reset there.
    t+=(pi/2-atan2(-p/sqrt(k),x))/sqrt(k)
    E=.5*(p*p+k*x*x)
    assert abs(E-.4-W)<1e-12
    assert abs(W-.2*np.mean(np.linspace(1,last,N)**2))<1e-12
    return W,E/.4,t,events
for N in [2,4,8,16,64]:
    for last in [.25,.5,.75,1.]:
        W,G,t,_=staircase(N,last);print(N,last,f'{W:.9f}',f'{G:.9f}',f'{t:.9f}')
print('PASS')

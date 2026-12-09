import numpy as np
from fractions import Fraction as F
from scipy.integrate import quad
from math import pi
# Midpoint-held signs on actual positive residue coordinate, period 12.
r=[1,5,7,11]; a=[1,1,-1,-1]; b=[1,-1,-1,1]
def edges(x,s,L):
 return [(F(x[i]+(x[(i+1)%len(x)]+(L if i==len(x)-1 else 0)),2)%L,s[(i+1)%len(x)]-s[i]) for i in range(len(x)) if s[i]!=s[(i+1)%len(x)]]
ea=edges(r,a,12); eb=edges(r,b,12)
assert sorted(((x-3)%12,d) for x,d in ea)==sorted(eb)
print('positive residue edges',ea,eb)
x=[-5,-3,-2,0,2,3,5]; roots=[1+2*abs(t) for t in x]
sa=[1 if n%4==1 else -1 for n in roots]; sb=[1 if n%12 in (1,11) else -1 for n in roots]
print('reflected edges',edges(x,sa,12),edges(x,sb,12))
assert len(edges(x,sa,12))==2 and len(edges(x,sb,12))==4
# Work for prescribed cos(t), symmetric linear ramp half-width h.
for h in [pi/64,pi/32,pi/16,pi/8,pi/4]:
 w=sum(s*quad(lambda t:np.cos(t)**2,c-h,c+h,epsabs=1e-12)[0]/(2*h) for c,s in [(0,1),(pi/2,-1),(pi,1),(3*pi/2,-1)])
 ratio=w/2; exact=np.sin(2*h)/(2*h); assert abs(ratio-exact)<1e-12
 print('ramp',h,ratio)
# PWM of a smooth target f=cos(2t), duty = (1+f)/2 at cell midpoint.
# Work / (b k0 A^2) = integral f sin(2t)/2 for x=cos(t), target sin(2t) instead.
for N in [16,32,64,128,256,512]:
 dt=2*pi/N; w=0
 for i in range(N):
  l=i*dt; m=l+dt/2; d=(1+np.sin(2*m))/2; lo=m-d*dt/2; hi=m+d*dt/2
  # baseline -1 integrates to zero over period; high pulse adds 2
  w+=(np.cos(2*lo)-np.cos(2*hi))/2
 assert abs(w-pi/2)<8*pi*dt
 print('PWM',N,w,w/(pi/2))
print('PASS')

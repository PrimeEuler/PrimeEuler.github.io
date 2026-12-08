import numpy as np
from fractions import Fraction as F
from math import pi
x=np.array([-5,-3,-2,0,2,3,5]); r=1+2*abs(x); T=1+abs(x)
assert np.all(T*T-x*x==r)
# period 12, zero extension on missing integer sites, no identification of time
for name,weights in [('chi12',np.array([1,-1,-1,1,-1,-1,1])),('inverse',1/r),('signed_inverse',np.array([1,-1,-1,1,-1,-1,1])/r)]:
 c=np.array([sum(weights*np.exp(-2j*pi*k*x/12))/7 for k in range(12)])
 assert max(abs(c.imag))<1e-14
 print(name,'magnitudes',np.round(abs(c[:7]),9),'even power',sum(abs(c[::2])**2)/sum(abs(c)**2))
# oriented extension: exact odd parity, but phase relative to receiver free
for name,w in [('height',np.sqrt(r)),('signed_inverse',np.array([1,-1,-1,1,-1,-1,1])/r)]:
 a=np.zeros(24); a[x+6]=w; a[12:]=-a[:12]
 c=np.fft.fft(a)/24
 assert max(abs(c[::2]))<1e-14
 print(name,'oriented odd c1',abs(c[1]),'c3',abs(c[3]))
# candidate two-branch traversal with same stiffness values, reflected sign of receiver irrelevant
k=[F(1,int(d)) for d in r]; y2=[F(int(d)) for d in r]
work=sum((y2[i]+y2[i+1])*(k[i+1]-k[i])/4 for i in range(6))
assert work==0
# exact signed-branch work with different stiffness on each branch, continuous endpoint connectors
# positive branch k=+1/r, negative branch k=-1/r, same y^2; each symmetric traversal cancels, connectors cancel.
path=list(zip(y2,k))+list(zip(y2[::-1],[-v for v in k[::-1]]))
W=sum((a[0]+b[0])*(b[1]-a[1])/4 for a,b in zip(path,path[1:]+path[:1]))
assert W==0
print('closed work',W,'PASS')

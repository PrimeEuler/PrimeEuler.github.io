import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
from scipy.integrate import quad
from math import pi,sin,cos,sqrt
# scalar pump sign: K=1+eps cos(2t+theta), q=cos(t+phi)
eps=.05
for th in np.linspace(-pi,pi,17):
 for ph in [0,.3,.8]:
  avg=quad(lambda t:-eps*sin(2*t+th)*cos(t+ph)**2,0,pi)[0]/pi
  assert abs(avg+eps/4*sin(th-2*ph))<1e-13
print('PASS 51 pump sign averages')
def floquet(G,nu,n):
 T=2*pi/nu
 M=solve_ivp(lambda t,y:(G(t)@y.reshape(n,n)).ravel(),[0,T],np.eye(n).ravel(),rtol=2e-11,atol=2e-12).y[:,-1].reshape(n,n)
 assert abs(np.linalg.det(M)-1)<1e-8
 return max(np.log(abs(eigvals(M))))/T
for e in [.01,.025,.05,.1]:
 rate=floquet(lambda t:np.array([[0,1],[-1-e*cos(2*t),0]]),2,2)
 print('scalar',e,rate,'leading',e/4)
# coupled A,P,Adot,Pdot, E=.5(Adot²+Pdot²+k² A²+K P²)
k=1.06;o=.55;g=.65
ss=k*k+o*o+g*g; hi=(ss+sqrt(ss*ss-4*k*k*o*o))/2;lo=k*k*o*o/hi
for w in [sqrt(lo),sqrt(hi)]:
 # d omega² / d K from dispersion (k²-x)(K-x)-g²x
 x=w*w; deriv=(k*k-x)/(ss-2*x)
 pred=eps*o*o*deriv/(4*w)
 def G(t):
  K=o*o*(1+eps*cos(2*w*t));return np.array([[0,0,1,0],[0,0,0,1],[-k*k,0,0,g],[0,-K,-g,0]])
 rate=floquet(G,2*w,4)
 print('coupled omega',w,'pump',2*w,'participation',deriv,'rate',rate,'leading',pred)
 assert abs(rate-pred)<.0002
print('PASS coupled mode Floquet checks')

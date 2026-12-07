import numpy as np
from scipy.integrate import quad
from math import log,sqrt
for a in [2, sqrt(3), (sqrt(2+sqrt(3))+1)/(sqrt(2+sqrt(3))-1),10]:
 h=(a+1)/(a-1); L=log(h)
 T=1.; X=T
 for sign in [-1,1,-1,1]:
  end=h*T
  X+=sign*a*(end-T); T=end
  assert abs(X/T-sign)<1e-12
 assert abs(T/h**4-1)<1e-12
 m=a*a-2*a/L
 mt=2*a*a-1-a*(a*a-1)*L
 assert abs(quad(lambda q:q*q/(a+q),-1,1)[0]/L-m)<1e-11
 assert abs(quad(lambda q:q*q/(a+q)**2,-1,1)[0]*(a*a-1)/2-mt)<1e-11
 print(f'a={a:.12g} half={h:.12g} full={h*h:.12g} log_X2={m:.12g} time_X2={mt:.12g}')
for n in [3,10,100,1000,1000000]:
 m=np.arange(n+1)-n/2; R=(n+1)/2
 q=m/R
 expected=n*(n+2)/(3*(n+1)**2)
 assert abs(np.mean(q*q)-expected)<1e-14
 # remove extremal m stations, n-1 remaining
 expected2=(n-2)*n/(3*(n+1)**2)
 assert abs(np.mean(q[1:-1]**2)-expected2)<1e-14
 print(n,expected,expected2)
print('PASS')

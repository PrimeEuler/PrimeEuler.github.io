import numpy as np
from scipy.integrate import quad
from math import sqrt,log,pi
r=np.array([1.,5.,7.,11.]); lam=2+sqrt(3); L=log(lam); d=.5*np.log(r); omega=2*pi/L
H=np.array([[1,1,1,1],[1,-1,1,-1],[1,1,-1,-1],[1,-1,-1,1]])
assert np.array_equal(H@H.T,4*np.eye(4))
for k in range(-5,6):
 u=r*lam**k; w=np.full(4,lam**(-k)); T=(u+w)/2; X=(u-w)/2
 assert np.allclose(u*w,r,rtol=1e-14)
 assert np.allclose(X/T,np.tanh(d+k*L),atol=1e-14)
 assert np.allclose(np.sqrt(r)/T,1/np.cosh(d+k*L),atol=1e-14)
 assert np.allclose(np.arctan2(np.sqrt(r),X),2*np.arctan(np.exp(-d-k*L)))
print('offsets',d,'omega',omega)
def f(s):return H@np.sum(1/np.cosh(s+d[:,None]+L*np.arange(-40,41)),axis=1)/4
for k in range(5):
 S=H@np.exp(1j*k*omega*d)/4
 c=pi/L/np.cosh(pi*k*omega/2)*S
 num=np.array([quad(lambda s:f(s)[j]*np.cos(k*omega*s),0,L,epsabs=1e-13)[0]-1j*quad(lambda s:f(s)[j]*np.sin(k*omega*s),0,L,epsabs=1e-13)[0] for j in range(4)])/L
 assert np.max(np.abs(c-num))<1e-13
 assert abs(np.sum(abs(S)**2)-1)<1e-14
 print(k,'selector',abs(S),'coefficient',abs(c))
print('PASS')

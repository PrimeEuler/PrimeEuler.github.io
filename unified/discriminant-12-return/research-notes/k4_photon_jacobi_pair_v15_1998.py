import sympy as S
import numpy as np
from scipy.integrate import solve_ivp
x,m,L,r=S.symbols('x m L r',positive=True)
f=1-2*m/r-r*r/L**2
w=r/S.sqrt(f)
D=lambda a:f*S.diff(a,r)
kr=-D(D(w))/w; kt=(1-D(w)**2)/w**2
assert S.simplify((w*w*kr).subs(r,3*m)+1)==0
assert S.simplify((w*w*kt).subs(r,3*m)-1)==0
assert S.simplify(S.cosh(x)**2-S.sinh(x)**2-1)==0
assert S.trigsimp(S.cos(x)**2+S.sin(x)**2-1)==0
area=S.sinh(x)*S.sin(x)
print('point bundle area series:',S.series(area,x,0,12))
assert S.expand(S.series(area,x,0,8).removeO()-x*x+x**6/90)==0
area2=S.cosh(x)*S.cos(x)
print('parallel area series:',S.series(area2,x,0,10))
assert S.expand(S.series(area2,x,0,6).removeO()-1+x**4/6)==0
th=S.tanh(x)-S.tan(x); sh=(S.tanh(x)+S.tan(x))/2
assert S.trigsimp(S.diff(th,x)+th**2/2+2*sh**2)==0
err=0; det_err=0; n=0
for sign in [-1,1]:
 for end in [.1,.25,.5,1.,1.4,2.,np.pi,2*np.pi]:
  def rhs(t,y):
   return (np.array([[0.,1.],[-sign,0.]])@y.reshape(2,2)).ravel()
  sol=solve_ivp(rhs,(0,end),np.eye(2).ravel(),rtol=2e-12,atol=2e-14,method='DOP853'); assert sol.success
  A=sol.y[:,-1].reshape(2,2)
  E=np.array([[np.cosh(end),np.sinh(end)],[np.sinh(end),np.cosh(end)]]) if sign==-1 else np.array([[np.cos(end),np.sin(end)],[-np.sin(end),np.cos(end)]])
  err=max(err,np.max(abs(A-E)));det_err=max(det_err,abs(np.linalg.det(A)-1));n+=1
assert err<1e-8 and det_err<1e-8
print('16 integrations max abs error',err,'max determinant error',det_err)
F=1/3-9/70**2; W=3/np.sqrt(F)
print('selected N,w/m, omega*m/c:',np.sqrt(F),W,1/W)
for v in [.25,.5,1.,np.pi/2]:print('xi, parallel separations, point separations, point normalized area:',v,np.cosh(v),np.cos(v),np.sinh(v),np.sin(v),np.sinh(v)*np.sin(v)/v**2)
print('orbit radial multiplier',np.exp(2*np.pi),'angular return',np.cos(2*np.pi))

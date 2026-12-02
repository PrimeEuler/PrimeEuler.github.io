import sympy as s
from scipy.integrate import quad
import math
x,y,d,t,m=s.symbols('x y d t m', real=True)
C=1-t*t
expr=(d-t*y)**2-x*x-y*y-m*m
assert s.simplify(expr-(d*d/C-m*m-x*x-C*(y+d*t/C)**2))==0
# d here is plane intercept divided by cos(theta)
D,J,M=s.symbols('D J M', positive=True)
assert s.expand((J+M)**2-M*M)==J*J+2*J*M
# canonical hyperboloid realization: T=M+I, X=sqrt(I*(I+2M))*cos(2phi), Y=...sin(2phi)
I,phi=s.symbols('I phi', positive=True)
T=M+I; X=s.sqrt(I*(I+2*M))*s.cos(2*phi); Y=s.sqrt(I*(I+2*M))*s.sin(2*phi)
assert s.trigsimp(T*T-X*X-Y*Y)==M*M
assert s.simplify(s.diff(X,I)*s.diff(Y,phi)-s.diff(X,phi)*s.diff(Y,I))==2*T
# integrate descended measure over projected cut disk via ellipse coordinates
count=0
for mu in [0,.25,.5,1]:
 for th in [0,.15,.35,.6]:
  c=math.cos(2*th); b=math.sqrt(.5*(.5+2*mu)); a=b/math.sqrt(c); dd=math.sqrt(c)*(.5+mu)
  t=math.tan(th); D=dd/math.cos(th); yc=-D*t/(1-t*t); by=b/math.sqrt(1-t*t)
  # projected area measure 1/(2T); integrate using y slices; T on shell, not plane inside disk
  def strip(v):
   yy=yc+by*v; xmax=b*math.sqrt(max(0,1-v*v)); k=math.hypot(mu,yy)
   if k==0: return math.inf
   return by*math.asinh(xmax/k)
  # null singularity integrable; split at y=0
  v0=-yc/by; pts=[v0] if -1<v0<1 else None
  area=quad(strip,-1,1,points=pts,epsabs=1e-9,limit=300)[0]
  assert abs(area/math.pi-.5)<2e-7,(mu,th,area)
  count+=1
print('PASS completed square, hyperboloid action identity, canonical Jacobian')
print('PASS',count,'projected symplectic area integrals (double cover action=area/pi)')
for mu in [0,.25,.5,1]:
 print('mu',mu,'fixed action .5 minor',math.sqrt(.5*(.5+2*mu)))

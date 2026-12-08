import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.optimize import minimize_scalar
from math import pi, sqrt, log
L=log(2+sqrt(3)); a=sqrt(2)+sqrt(3)
r=np.array([1,5,7,11]); d=.5*np.log(r); w=np.array([1,-1,-1,1]); m=np.arange(1,7)
c=pi/L/np.cosh(pi*pi*m/L)*(w@np.exp(2j*pi*d[:,None]*m/L)/4)
# u is normalized pump period; all profiles have range [-1,1].
def q(u):return (a+1)*np.exp(-L/2*(u%1))-a
def qp(u):
 x=q(u);return 2*x*np.sqrt(max(0,1-x*x))
def pellraw(u):return 2*np.real(np.sum(c*np.exp(2j*pi*m*u)))
grid=np.linspace(0,1,1001); vals=np.array([pellraw(u) for u in grid]); lo=minimize_scalar(pellraw,bounds=(max(0,grid[vals.argmin()]-.01),min(1,grid[vals.argmin()]+.01)),method='bounded').fun; hi=-minimize_scalar(lambda u:-pellraw(u),bounds=(max(0,grid[vals.argmax()]-.01),min(1,grid[vals.argmax()]+.01)),method='bounded').fun
pell=lambda u:(2*pellraw(u)-hi-lo)/(hi-lo)
# linear X triangular waveform; signed Y semicircle, repeated every pump period.
tri=lambda u:1-4*min(u%1,1-u%1)
profiles={'sine':lambda u:np.cos(2*pi*u),'linear_X':tri,'winding_XY':qp,'V4_Pell':pell}
for sharp in [2,8,32]:profiles['tanh_'+str(sharp)]=lambda u,b=sharp:np.tanh(b*np.cos(2*pi*u))/np.tanh(b)
# exact constant stiffness segment matrix
def segment(k,t):
 v=sqrt(k);return np.array([[np.cos(v*t),np.sin(v*t)/v],[-v*np.sin(v*t),np.cos(v*t)]])
def square(P,b):return segment(1-b,P/2)@segment(1+b,P/2)
def mono(f,P,b,tol=2e-10):
 def rhs(t,y):return (np.array([[0.,1.],[-(1+b*f(t/P)),0.]])@y.reshape(2,2)).ravel()
 M=solve_ivp(rhs,[0,P],np.eye(2).ravel(),rtol=tol,atol=tol*.01,max_step=P/300).y[:,-1].reshape(2,2)
 assert abs(np.linalg.det(M)-1)<2e-8
 return M
def rate(M,P):return np.arccosh(max(1,abs(np.trace(M)/2)))/P
b=.2
for name,f in profiles.items():
 C=quad(lambda u:f(u)*np.cos(2*pi*u),0,1,epsabs=1e-11,points=[.25,.5,.75])[0]-1j*quad(lambda u:f(u)*np.sin(2*pi*u),0,1,epsabs=1e-11,points=[.25,.5,.75])[0]
 g=rate(mono(f,pi,b),pi)
 opt=minimize_scalar(lambda P:-rate(mono(f,P,b),P),bounds=(.94*pi,1.06*pi),method='bounded',options={'xatol':1e-7})
 g2=rate(mono(f,opt.x,b,2e-12),opt.x)
 assert abs(g2+opt.fun)<1e-7
 print(name, 'c1',abs(C),'weak_mu',b*abs(C)/2,'fixed_mu',g,'peak_mu',g2,'period',opt.x)
# exact square benchmark, quarter-cycle high/low duration, not equal time
P=pi; opt=minimize_scalar(lambda P:-rate(square(P,b),P),bounds=(.94*pi,1.06*pi),method='bounded')
Pq=pi/2*(1/sqrt(1+b)+1/sqrt(1-b)); Mq=segment(1-b,pi/(2*sqrt(1-b)))@segment(1+b,pi/(2*sqrt(1+b)))
assert np.allclose(Mq,np.diag([-sqrt((1+b)/(1-b)),-sqrt((1-b)/(1+b))]))
print('square c1',2/pi,'fixed_mu',rate(square(pi,b),pi),'peak_mu',-opt.fun,'period',opt.x,'quarter_gain',max(abs(np.linalg.eigvals(Mq))),'quarter_period',Pq,'quarter_mu',rate(Mq,Pq))
# piecewise-linear sampled winding, including endpoints, matched original range not renormalized
for N in [8,16,32,64,128,256]:
 u=np.linspace(0,1,N+1); y=np.array([qp(x) for x in u]); f=lambda t:np.interp(t%1,u,y)
 C=quad(lambda t:f(t)*np.cos(2*pi*t),0,1,points=u[1:-1],limit=N+5)[0]-1j*quad(lambda t:f(t)*np.sin(2*pi*t),0,1,points=u[1:-1],limit=N+5)[0]
 print('mesh',N,'max_slope_per_period',N*max(abs(np.diff(y))),'c1',abs(C),'mu',rate(mono(f,pi,b),pi))
print('PASS')

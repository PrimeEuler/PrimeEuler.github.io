import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
from math import sqrt,log,pi
L=log(2+sqrt(3)); O=2*pi/L; a=sqrt(2)+sqrt(3)
r=np.array([1.,5.,7.,11.]); w=np.array([1.,-1.,-1.,1.]); d=.5*np.log(r)
k=np.arange(1,9); c=pi/L/np.cosh(pi*pi*k/L)*(w@np.exp(1j*O*d[:,None]*k)/4)
# Original full winding q,p half period L/2; quadratic pump period L/2.
# Compare at common full period L. Fourier representation with exact mean removed.
N=65536;s=np.arange(N)*L/N; q=(a+1)*np.exp(-np.mod(s,L/2))-a
f=q*np.sqrt(np.maximum(0,1-q*q)); fc=np.fft.rfft(f)/N
print('omega',O,'qp mean',fc[0].real,'c2',abs(fc[2]),'pell c1',abs(c[0]))
# Direct q,p waveform, zero mean; exact mean via quadrature
from scipy.integrate import quad
mu=quad(lambda t: ((a+1)*np.exp(-t)-a)*sqrt(max(0,1-((a+1)*np.exp(-t)-a)**2)),0,L/2,epsabs=1e-13)[0]/(L/2)
def winding(t):
 x=(a+1)*np.exp(-(t%(L/2)))-a
 return x*sqrt(max(0,1-x*x))-mu
def pell(t):return 2*np.real(np.sum(c*np.exp(1j*k*O*t)))
def mono(fun,nu,e,tol=2e-10):
 def rhs(t,y):
  M=y.reshape(2,2); return (np.array([[0,1],[-nu*nu*(1+e*fun(t)),0]])@M).ravel()
 M=solve_ivp(rhs,(0,L),np.eye(2).ravel(),rtol=tol,atol=tol*.01,max_step=L/150).y[:,-1].reshape(2,2)
 tr=np.trace(M)/2
 rate=np.arccosh(max(1,abs(tr)))/L
 assert abs(np.linalg.det(M)-1)<2e-8
 return rate,tr
for name,fun,n0,amp in [('pell',pell,O/2,abs(c[0])),('winding',winding,O,abs(fc[2]))]:
 for e in [.02,.1,.2]:
  g,tr=mono(fun,n0,e); pred=e*n0*amp/2
  # peak search within natural bandwidth
  width=max(5*pred,1e-7)
  res=minimize_scalar(lambda nu:-mono(fun,nu,e)[0],bounds=(n0-width/2,n0+width/2),method='bounded',options={'xatol':1e-10})
  g2,_=mono(fun,res.x,e,2e-12)
  print(name,e,'center',g,'pred',pred,'peak',g2,'nu',res.x,'ratio',g2/pred)
 # common Fourier coefficient normalization
 g,_=mono(lambda t:fun(t)/amp,n0,.02)
 print(name,'matched coefficient',g,'normalized',g/n0)
# off resonance and unpumped controls
for fun in [pell,winding]:
 for nu in [O*.37,O*.71]:
  print('control',nu,mono(fun,nu,.1))
print('PASS')

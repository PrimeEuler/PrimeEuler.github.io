"""Initial Weyl time derivative: frozen v15.1347 linearized mode equations.
Synthetic conserved stress controls, not a Maxwell field evolution.
"""
import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
from math import sqrt
from hashlib import sha256
from pathlib import Path
k,r,T=s.symbols('k r T', real=True, nonzero=True)
Pdd=9*(3*T-r)/(2*k*k)
C0=(Pdd/3- s.Rational(9,2)*r+s.Rational(9,2)*T)/(1+k*k)
Cd=-2*C0+(-2*Pdd/3-9*T)/(1+k*k)
assert s.simplify(Cd+4*C0+9*r/(1+k*k))==0
# Vector and tensor conformal derivatives at t=1, exact time-jet factors.
Vdd,Fd=s.symbols('Vdd Fd')
assert s.expand(4*(2*Vdd-7*Vdd)/s.sqrt(3)+18*(-Fd-4*Fd)+5*(4*Vdd/s.sqrt(3)+18*Fd))==0
assert 3-7==-4
stf=lambda a:a-np.eye(3)*np.trace(a)/3
rng=np.random.default_rng(2659)
worst0=worstd=worstconv=0.
# T(xi) has constant longitudinal and vector stresses, changing transverse trace
# to satisfy r''_xi=-k^2*Tnn; F'=-i*k*T@n, r'=-i*k*Fn.
# This manufactured source satisfies conformal conservation and Maxwell trace,
# but need not have an underlying Maxwell field.
for j in range(80):
 q=rng.normal(size=3); q=q/np.linalg.norm(q)*rng.uniform(.3,6); k2=q@q; k=np.sqrt(k2); n=q/k; nn=np.outer(n,n); Q=np.eye(3)-nn
 T0=rng.normal(size=(3,3)); T0=(T0+T0.T)/2; r0=np.trace(T0); Tnn=n@T0@n; Tnp=Q@T0@n; Ttt=Q@T0@Q-Q*np.trace(Q@T0)/2
 # Use real scalar P, real vector v divided by i and TT matrix h.
 def src(t):
  xi=sqrt(3)*np.log(t); r=r0-k2*Tnn*xi**2/2; Fn=-k*Tnn*xi; Fp=-k*Tnp*xi
  return r,Fn,Fp
 def rhs(t,y):
  P,Pd=y[:2]; v,vd=y[2:5],y[5:8]; h,hd=y[8:17],y[17:26]; r,Fn,Fp=src(t)
  return np.r_[Pd,-3*Pd/t-(2+k2)*P/t**2+9*(3*Tnn-r)/(2*k2*t**4),vd,-3*vd/t-(4+3*k2)*v/(2*t**2)-18*Tnp/(k*t**4),hd,-3*hd/t-(3*k2+2)*h/t**2+18*Ttt.ravel()/t**4]
 def W(t,y):
  P,Pd=y[:2]; v,vd=y[2:5],y[5:8]; h,hd=y[8:17],y[17:26]; dy=rhs(t,y); Pdd=dy[1]; Vdd=dy[5:8]; Hdd=dy[17:26]; r,Fn,Fp=src(t)
  # Fn and Fp are imaginary Fourier momentum coefficients divided by i.
  jb=sqrt(3)*k*Fn/t; jbd=(-3*k2*Tnn-sqrt(3)*k*Fn)/t**2
  phi=((t*t*Pdd+2*t*Pd)/3-3*r/t**2-3*jbd/(2*k2))/(1+k2)
  psi=((k2*P-t*Pd)/3-3*r/(2*t**2)+3*jb/(2*k2*t))/(1+k2)
  Fpd=-sqrt(3)*k*Tnp/t
  Bvd=(4*(vd+t*Vdd)/sqrt(3)+18*(Fpd/t**2-2*Fp/t**3))/(4+3*k2)
  Bprime=t/sqrt(3)*Bvd # imaginary coefficient divided by i
  hprime2=(t*t*Hdd+t*hd).reshape(3,3)/3
  return 1.5/t**2*stf(-np.outer(q,q)*(phi+psi)-hprime2/2+(np.outer(q,Bprime)+np.outer(Bprime,q))/2)
 G=4.5*stf(r0*np.outer(q,q)/(1+k2)); w0=G-4.5*stf(T0); wd=-6*w0+3*G
 y0=np.zeros(26); worst0=max(worst0,np.max(abs(W(1,y0)-w0)))
 def central(d):
  ys=[solve_ivp(rhs,(1,1+sg*d),y0,rtol=2e-13,atol=2e-15,method='DOP853').y[:,-1] for sg in [1,-1]]
  return (W(1+d,ys[0])-W(1-d,ys[1]))/(2*d)
 a=central(1e-3); b=central(5e-4); c=(4*b-a)/3
 worstd=max(worstd,np.max(abs(c-wd))); worstconv=max(worstconv,np.max(abs(b-wd)))
assert worst0<1e-10 and worstd<1e-6
print('80 conserved synthetic modes, 320 ODE solves; W0 error',worst0,'central difference error',worstconv,'Richardson derivative error',worstd)
# Independently integrate exact central Maxwell polynomial from v15.2533 and use W0, Wdot.
W0=.02637326683729633
A=np.sqrt(6)*81/16/(2*W0)
print('quadratic coefficient',A,'cubic coefficient',-2*A)
for dt in [.001,.01,.02,.04,.06]:
 t=1+dt; xi=sqrt(3)*np.log(t); B=-3*xi/4+93*xi**3/40-3747*xi**5/1600+11733*xi**7/11200-741*xi**9/2800+2201*xi**11/61600-739*xi**13/320320+31*xi**15/320320-xi**17/544544
 em=3*B*B/t**4*np.array([1,1,-2]); solid=dt**4*9/80*np.array([-8,1,7]); w=W0*(1-3*dt)
 print('dt',dt,'quadratic',A*dt**2,'cubic',A*dt**2*(1-2*dt),'exact EM + quartic solid / linear W',np.linalg.norm(em+solid)/(2*w),'linear W',w)
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())

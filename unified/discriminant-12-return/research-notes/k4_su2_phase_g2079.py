import sympy as s
import numpy as np
from scipy.integrate import solve_ivp
z=s.symbols('z', real=True)
I=s.eye(2); sx=s.Matrix([[0,1],[1,0]]); sy=s.Matrix([[0,-s.I],[s.I,0]]); sz=s.diag(1,-1)
u=s.Matrix([s.cos(z),s.sin(z)]); P=u*u.T
simp=lambda M:M.applyfunc(s.trigsimp) if isinstance(M,s.MatrixBase) else s.trigsimp(M)
checks=[simp(P*P-P)==s.zeros(2),simp(s.trace(P)-1)==0,simp(2*P-I-s.sin(2*z)*sx-s.cos(2*z)*sz)==s.zeros(2),simp((u.T*u.diff(z))[0])==0,simp(P.diff(z)+s.I*(sy*P-P*sy))==s.zeros(2),simp(sy*u-s.I*u.diff(z))==s.zeros(2,1)]
# orthogonal phase generators: expectation, variance, gap squared
for h in [sx,sy,sz]:
    checks.append(simp(h*h-I)==s.zeros(2))
assert all(checks),checks
print('symbolic',len(checks))
# fixed geometry, different constant spectral gaps; projective state identical
F=1-1/3.35; u0=np.array([np.sqrt(F),np.sqrt(1-F)],complex); P0=np.outer(u0,u0.conj()); sy0=np.array([[0,-1j],[1j,0]])
for g in [.5,1,2]:
    rate=F**(g/2); H=rate*(2*P0-np.eye(2)); t=np.linspace(0,10,501)
    sol=solve_ivp(lambda t,y:-1j*H@y,[0,10],u0,t_eval=t,rtol=1e-12,atol=1e-14,method='DOP853')
    assert sol.success
    ov=u0.conj()@sol.y; err=np.max(np.abs(sol.y-u0[:,None]*np.exp(-1j*rate*t))); prob=np.max(np.abs(abs(sol.y[0])**2-F))
    assert max(err,prob)<1e-9
    print('fixed gamma',g,'rate',rate,'gap',2*rate,'state error',err,'population error',prob)
# changing radius, exact tracking with arbitrary longitudinal phase rate
for g in [.5,1,2]:
    def geom(t):
        R=2+.2*t; F=1-1/R; zz=np.arcsin(1/np.sqrt(R)); zp=-.1/(R*np.sqrt(R-1)); u=np.array([np.cos(zz),np.sin(zz)],complex); return F,zp,u
    def rhs(t,y):
        F,zp,u=geom(t); P=np.outer(u,u.conj()); H=zp*sy0+F**(g/2)*(2*P-np.eye(2)); return np.r_[-1j*H@y[:2],F**(g/2)]
    t=np.linspace(0,10,501); u=geom(0)[2]; sol=solve_ivp(rhs,[0,10],np.r_[u,0j],t_eval=t,rtol=1e-12,atol=1e-14,method='DOP853'); assert sol.success
    expected=np.stack([geom(ti)[2] for ti in t],axis=1)*np.exp(-1j*sol.y[2].real)
    err=np.max(np.abs(sol.y[:2]-expected)); assert err<1e-9
    print('moving gamma',g,'phase',sol.y[2,-1].real,'tracking error',err)

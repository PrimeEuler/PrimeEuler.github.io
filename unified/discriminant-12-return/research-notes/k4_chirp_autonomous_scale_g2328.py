import numpy as np
from scipy.integrate import solve_ivp
from math import pi,log,sqrt
L=log(2+sqrt(3)); O=2*pi/L
# Fixed natural frequency=1, prescribed pump phase; compare against exact free rotation
# in energy-normalized canonical coordinates (z,p), omega0=1.
def sweep(m,b,a=.5,c=2.,tol=2e-10):
    ts=m*O/2; lo=a*ts; hi=c*ts
    def rhs(t,y):
        M=y.reshape(2,2)
        return (np.array([[0.,1.],[-(1+b*np.cos(m*O*np.log(t/ts))),0.]])@M).ravel()
    M=solve_ivp(rhs,(lo,hi),np.eye(2).ravel(),rtol=tol,atol=tol*.01,max_step=.035).y[:,-1].reshape(2,2)
    sv=np.linalg.svd(M,compute_uv=False)
    assert abs(np.linalg.det(M)-1)<1e-8
    return np.log(sv[0]),np.linalg.det(M)
for m in [1,2,10,40]:
    for b in [0.,.02,.1,.2]:
        g,d=sweep(m,b); g2,_=sweep(m,b,tol=2e-12)
        assert abs(g-g2)<1e-7
        # narrow-band rotating wave sweep integral, NOT exact scattering gain
        A=pi*b*b*m*O/64
        print('sweep',m,b,'log_smax',format(g2,'.10g'),'adiabatic_area',format(A,'.10g'),'det',format(d,'.12g'))
# Autonomous clock extension: H=P + H_osc(s); P_s=-partial_s H_osc
# Test conservation of extended energy, not positive-energy source.
def autonomous(b=.2):
    nu=O/2
    def rhs(t,y):
        s,P,z,p=y
        return [1., .5*nu**2*b*O*np.sin(O*s)*z*z,p,-nu**2*(1+b*np.cos(O*s))*z]
    y=solve_ivp(rhs,(0,12*L),[0.,5.,.1,0.],rtol=2e-11,atol=2e-13,max_step=L/100,dense_output=True).sol(np.linspace(0,12*L,2001))
    s,P,z,p=y; E=.5*p*p+.5*nu**2*(1+b*np.cos(O*s))*z*z
    err=np.max(abs(P+E-(P[0]+E[0])))
    assert err<1e-8
    print('clock extension', 'osc E initial/final',E[0],E[-1],'P initial/final',P[0],P[-1],'total error',err)
autonomous()
# Scale-covariant reciprocal Hamiltonian H=Pr²/(2M)+[J rotor and oscillator actions]/R
# H=(Pr²/2)+ (P²/(2I)+nu*(Jc+Jz)+g*sqrt(Jc*Jz)cos psi)/R
# balanced reduction Hinternal=const, radial energy decoupled. Internal time d tau=dT/R.
# choose balanced canonical variables psi, J with {psi,J}=-1; P=P0-J.
I=2.; nu=1.; g=.15; P0=2*I*nu; J0=.015

def internal(J,psi):return (P0-J)**2/(2*I)+2*nu*J+g*J*np.cos(psi)
def rhs(t,y):
    R,Pr,J,psi,clock=y; K=internal(J,psi)
    return [Pr,K/R**2,-g*J*np.sin(psi)/R,-(J/I+g*np.cos(psi))/R,1/R]
for Pr0 in [0.,1.,3.]:
    ini=[1.,Pr0,J0,-pi/2,0.]
    sol=solve_ivp(rhs,(0,1000),ini,rtol=2e-11,atol=2e-13,max_step=2.,dense_output=True)
    R,Pr,J,psi,clock=sol.sol(np.geomspace(.001,1000,1000)); K=internal(J,psi); E=Pr**2/2+K/R
    assert np.max(abs(K-internal(J0,-pi/2)))<1e-8
    assert np.max(abs(E-(Pr0**2/2+internal(J0,-pi/2))))<1e-8
    vinf=sqrt(Pr0**2+2*internal(J0,-pi/2))
    print('reciprocal',Pr0,'Rend',R[-1],'Prend',Pr[-1],'vinf',vinf,'clockend',clock[-1],'Jmax',max(J),'Kerr',max(abs(K-K[0])),'Eerr',max(abs(E-E[0])))
print('PASS')
# Exact radial quadrature: use internal clock tau as independent variable.
# R_tau=R Pr, Pr_tau=K/R. Pr_tau=(vinf²-Pr²)/2.
# Pr=vinf*tanh(vinf*tau/2+atanh(Pr0/vinf)), R=R0*(cosh(arg)/cosh(arg0))².
K0=internal(J0,-pi/2); Jpeak=I*g+sqrt((I*g)**2+J0**2)
# initial psi=-pi/2 gives Jdot positive; turning point psi=-pi.
def irhs(t,y):
 J,psi=y;return [-g*J*np.sin(psi),-(J/I+g*np.cos(psi))]
sol=solve_ivp(irhs,(0,60),[J0,-pi/2],rtol=1e-12,atol=1e-14,max_step=.02,dense_output=True)
from scipy.optimize import brentq
tp=brentq(lambda t:sol.sol(t)[1]+pi,0,60)
assert abs(sol.sol(tp)[0]-Jpeak)<1e-10
for Pr0 in [0.,1.,3.]:
 v=sqrt(Pr0**2+2*K0); a0=np.arctanh(Pr0/v); a=a0+v*tp/2
 logR=2*(np.log(np.cosh(a))-np.log(np.cosh(a0)))
 print('peak',Pr0,'internal time',tp,'Jpeak',Jpeak,'logR',logR,'R',np.exp(logR))

"""Corrected second Weyl jet of frozen linearized K4, synthetic modes and continuum center.
No evolved full metric. Source coefficient formula from gate 2651.
"""
import numpy as np
import sympy as s
import mpmath as mp
from scipy.integrate import solve_ivp
from pathlib import Path
from hashlib import sha256
stf=lambda A:A-np.eye(3)*np.trace(A)/3
rng=np.random.default_rng(2663); worst=0.; raw=0.
for j in range(80):
 q=rng.normal(size=3);q=q/np.linalg.norm(q)*rng.uniform(.4,6);k2=q@q;k=np.sqrt(k2);n=q/k;nn=np.outer(n,n);Q=np.eye(3)-nn;T0=rng.normal(size=(3,3));T0=(T0+T0.T)/2;r0=np.trace(T0);Tnn=n@T0@n;Tnp=Q@T0@n;Ttt=Q@T0@Q-Q*np.trace(Q@T0)/2
 def src(t):
  xi=np.sqrt(3)*np.log(t);return r0-k2*Tnn*xi**2/2,-k*Tnn*xi,-k*Tnp*xi
 def rhs(t,y):
  P,Pd=y[:2];v,vd=y[2:5],y[5:8];h,hd=y[8:17],y[17:26];r,Fn,Fp=src(t)
  return np.r_[Pd,-3*Pd/t-(2+k2)*P/t**2+9*(3*Tnn-r)/(2*k2*t**4),vd,-3*vd/t-(4+3*k2)*v/(2*t**2)-18*Tnp/(k*t**4),hd,-3*hd/t-(3*k2+2)*h/t**2+18*Ttt.ravel()/t**4]
 def W(t,y):
  P,Pd=y[:2];v,vd=y[2:5],y[5:8];h,hd=y[8:17],y[17:26];dy=rhs(t,y);Pdd=dy[1];Vdd=dy[5:8];Hdd=dy[17:26];r,Fn,Fp=src(t);jb=np.sqrt(3)*k*Fn/t;jbd=(-3*k2*Tnn-np.sqrt(3)*k*Fn)/t**2
  phi=((t*t*Pdd+2*t*Pd)/3-3*r/t**2-3*jbd/(2*k2))/(1+k2);psi=((k2*P-t*Pd)/3-3*r/(2*t**2)+3*jb/(2*k2*t))/(1+k2)
  Fpd=-np.sqrt(3)*k*Tnp/t;Bvd=(4*(vd+t*Vdd)/np.sqrt(3)+18*(Fpd/t**2-2*Fp/t**3))/(4+3*k2);bp=t/np.sqrt(3)*Bvd;hp=(t*t*Hdd+t*hd).reshape(3,3)/3
  return 1.5/t**2*stf(-np.outer(q,q)*(phi+psi)-hp/2+k2*h.reshape(3,3)/2+(np.outer(q,bp)+np.outer(bp,q))/2)
 G=4.5*stf(r0*np.outer(q,q)/(1+k2));w0=G-4.5*stf(T0);rdd=-3*k2*Tnn;Tdd=rdd*Q/2;Gdd=4.5*stf(rdd*np.outer(q,q)/(1+k2));v=np.outer(n,Tnp)+np.outer(Tnp,n)
 w2=38*w0-12*G+Gdd-4.5*stf(Tdd)+1.5*stf(-nn*(-9*Tnn+45*k2*r0+3*r0)/(1+k2)+6*v+3*(2+6*k2)*Ttt)
 y0=np.zeros(26)
 def second(d):
  a,b=[W(1+sg*d,solve_ivp(rhs,(1,1+sg*d),y0,rtol=2e-13,atol=2e-15,method='DOP853').y[:,-1]) for sg in [1,-1]];return (a+b-2*W(1,y0))/d**2
 a=second(.002);b=second(.001);c=(4*b-a)/3;worst=max(worst,np.max(abs(c-w2)));raw=max(raw,np.max(abs(b-w2)))
print('80 synthetic modes, 320 solves, raw and Richardson errors',raw,worst);assert worst<1e-5
# Independent Gauss-Legendre evaluation of 1D continuum coefficients.
# F and D supported [-1,1], scaled physical support s0; even Fourier integrals.
from scipy.special import roots_legendre
nodes,weights=roots_legendre(640)
def coeff(poly,scale,J):
    q=np.arange(-J,J+1)/2
    return scale/(4*np.pi)*(np.cos(scale*q[:,None]*nodes)@(weights*poly(nodes)))
def continuum(J):
    F=lambda x:(1-x*x)**6; D=lambda x:36*x*x*(1-x*x)**4
    f,g,d,e=coeff(F,1,J),coeff(F,2,J),coeff(D,1,J),coeff(D,2,J)/4
    q=np.arange(-J,J+1)/2; y=q[:,None];z=q[None,:];G=np.zeros(3);Gdd=np.zeros(3);extra=np.zeros(3);stress=np.zeros(3)
    for i,x in enumerate(q):
        ex=.01*f[i]*e[:,None]*f[None,:];ey=.01*d[i]*g[:,None]*f[None,:];r=(ex+ey)/2
        T=[r-ex,r-ey,r];xy=-.0025*x*y*f[i]*g[:,None]*f[None,:];k2=x*x+y*y+z*z;safe=np.where(k2>0,k2,1.);k=np.sqrt(safe);n=[x/k,y/k,z/k];Tn=[T[0]*n[0]+xy*n[1],xy*n[0]+T[1]*n[1],T[2]*n[2]];tn=sum(a*b for a,b in zip(n,Tn));rdd=-3*k2*tn
        for a in range(3):
            ni=n[a];q2=ni*ni*k2;v=2*ni*(Tn[a]-ni*tn);tt=T[a]-2*ni*Tn[a]+ni*ni*tn-(1-ni*ni)*(r-tn)/2
            G[a]+=np.sum(r*q2/(1+k2));Gdd[a]+=np.sum(rdd*q2/(1+k2));stress[a]+=np.sum(T[a]);extra[a]+=np.sum(-ni*ni*(-9*tn+45*k2*r+3*r)/(1+k2)+6*v+3*(2+6*k2)*tt)
    # at k=0 n=0 and TT formula T-r/2 I has the correct STF homogeneous piece.
    st=lambda a:a-a.mean();W0=4.5*st(G);Tdd=np.array([27,27,-27])/16
    W2=26*W0+4.5*st(Gdd-Tdd)+1.5*st(extra)
    return W0,W2,stress
for J in [32,64,128,256]:
    w,w2,t=continuum(J); print('J',J,'W0',w,'W2',w2,'initial local T partial',t,flush=True)
    par=np.dot(w,w2)/np.dot(w,w);perp=w2-par*w
    print('parallel',par,'perp',perp,'relative perp norm',np.linalg.norm(perp)/np.linalg.norm(w),'norm second coefficient',par/2,flush=True)
# Maxwell exact expansion to order 4, solid leading.
x=s.symbols('x');xi=s.sqrt(3)*(x-x*x/2+x**3/3);B=-3*xi/4+93*xi**3/40
print('EM coefficient',s.series(3*B**2/(1+x)**4,x,0,5))
print('SHA',sha256(Path(__file__).read_bytes()).hexdigest())
wn=np.linalg.norm(w); c=81*np.sqrt(6)/(32*wn); numerator4=(-5967/320+np.dot([1,1,-2],9/80*np.array([-8,1,7]))/6)/(81/16)
D4=numerator4-6-par/2
print('A',c,'numerator quartic relative',numerator4,'D quartic relative',D4,'quartic coefficient',c*D4)
for dt in [.01,.02,.024,.04,.06]:
    wt=w*(1-3*dt)+w2*dt**2/2
    print('dt',dt,'W2 estimate',wt,'norm',np.linalg.norm(wt),'D cubic',c*dt**2*(1-2*dt),'D quartic',c*dt**2*(1-2*dt+D4*dt**2))

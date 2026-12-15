"""Initial density and leading solid anisotropy, frozen linearized K4 constraints."""
import numpy as np
import sympy as s
from pathlib import Path
from hashlib import sha256
import sys
p=Path(__file__).with_name('cone2651_initial_Weyl_constraint.py')
if not p.exists(): p=Path(__file__).with_name('cone2651.py')
assert sha256(p.read_bytes()).hexdigest()=='ca0fc09a5ab9c7a65229a4f660dde01f7731d4fd5f37dcf42cffa9523f4ab068'
exec(p.read_text().split("if __name__=='__main__':")[0])
# STF solid strain U = -h -2 diag(sh) + 2 Hess(P) - sym grad(v), scalar trace removed.
# Each mode sector force for U'' is -18 T_STF sector. At center T0=Tdot0=0.
# U'''' = -18 STF(Tddot) +18 STF[3 k² T + r qq - 3/2 sym(q (Tq)^T)] summed.
X,Y,Z=s.symbols('X Y Z',real=True); xyz=[X,Y,Z]; zero={X:0,Y:0,Z:0}
chi=(1-X**2)**3*(1-Y**2/4)**3*(1-Z**2)**3
E=s.Matrix([s.diff(chi,Y),-s.diff(chi,X),0])/10
Bdot=-s.Matrix([s.diff(E[2],Y)-s.diff(E[1],Z),s.diff(E[0],Z)-s.diff(E[2],X),s.diff(E[1],X)-s.diff(E[0],Y)])
rho=(E.dot(E))/2; T=rho*s.eye(3)-E*E.T
STF=lambda A:A-s.trace(A)*s.eye(3)/3
at0=lambda a:a.subs(zero)
lap=lambda a:sum(s.diff(a,x,2) for x in xyz)
Tdd=6*(Bdot.dot(Bdot)*s.eye(3)/2-Bdot*Bdot.T).subs(zero)
L=s.Matrix(3,3,lambda i,j:at0(-3*lap(T[i,j])-s.diff(rho,xyz[i],xyz[j])+s.Rational(3,2)*sum(s.diff(T[j,k],xyz[i],xyz[k])+s.diff(T[i,k],xyz[j],xyz[k]) for k in range(3))))
U4=18*STF(L-Tdd); solid4=U4/24
print('Bdot conformal',Bdot.subs(zero).T,'T cosmic ddot',Tdd,'weighted source',L,'U4',U4,'solid t^4 coeff',solid4,flush=True)
assert s.trace(solid4)==0
# random spectral checks of the reduction and initial force
rng=np.random.default_rng(2655); err=0.; err2=0.
for _ in range(300):
 q=rng.normal(size=3); k2=q@q; n=q/np.sqrt(k2); A=rng.normal(size=(3,3)); T=(A+A.T)/2; r=np.trace(T); nn=np.outer(n,n); P=np.eye(3)-nn; tn=n@T@n; v=P@T@n; tt=P@T@P-P*np.trace(P@T)/2
 st=lambda a:a-np.eye(3)*np.trace(a)/3
 sc=(3*tn-r)/2*st(nn); ve=np.outer(n,v)+np.outer(v,n)
 err=max(err,np.max(abs(sc+ve+tt-st(T))))
 lhs=k2*(sc+1.5*ve+3*tt); rhs=st(3*k2*T+r*np.outer(q,q)-1.5*(np.outer(q,T@q)+np.outer(T@q,q)))
 err2=max(err2,np.max(abs(lhs-rhs)))
assert max(err,err2)<1e-12
print('300 random sector tests',err,err2,flush=True)
# Initial density S = sum nonzero r_q/(1+k²), Fourier coefficients and tail from preceding gate.
for J in [32,64,128,256]:
 f=coeff(F,1,J); g=coeff(F,2,J); d=coeff(D,1,J); e=coeff(D,2,J)/4
 tails=[tail(F,1,J,6),tail(F,2,J,6),tail(D,1,J,4),tail(D,2,J,4)/4]
 totals=[np.sum(abs(a))+b for a,b in zip([f,g,d,e],tails)]
 def bound(ids):
  i,j,k=ids; return tails[i]*totals[j]*totals[k]+tails[j]*totals[i]*totals[k]+tails[k]*totals[i]*totals[j]
 b=.005*(bound((0,3,0))+bound((2,1,0)))/(1+(J+1)**2/4)
 q=(np.arange(-J,J+1)/2)**2; yz=q[:,None]+q[None,:]; S=0.
 for i in range(len(q)):
  rho=.005*(f[i]*e[:,None]+d[i]*g[:,None])*f[None,:]; S+=np.sum(rho/(1+q[i]+yz))
 S-=.005*(f[J]*e[J]+d[J]*g[J])*f[J]
 print('J',J,'S',S,'tail estimate',b,'delta rho',-9*S,'delta Ric spatial',-6*S,'delta K iso',-3*S,'delta scalar',-18*S,flush=True)
# Leading source comparison in archived units.
for dt in [.001,.01,.02,.04,.06]:
 a=np.array(solid4,dtype=float)*dt**4; em=np.diag([1,1,-2])*81/16*dt**2 # B^2 a^-4 /3 = (81/16) dt²
 print('dt',dt,'solid leading diag',np.diag(a),'solid/Maxwell leading norm',np.linalg.norm(a)/np.linalg.norm(em),flush=True)
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())

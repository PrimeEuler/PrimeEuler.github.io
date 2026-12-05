import sympy as s
import numpy as np
r=s.sqrt(3); L=2+r; B=s.Matrix([[2,r],[r,2]])
X=s.Matrix([[0,1],[1,0]]); I=s.eye(2)
assert B==2*I+r*X and B.det()==1
assert s.simplify(B*B-(7*I+4*r*X))==s.zeros(2)
w,v=s.symbols('w v',positive=True)
R=lambda w:s.Matrix([[0,1/w],[-w,0]])
assert R(v)*R(w)==s.diag(-w/v,-v/w)
assert s.simplify((L-1/L)**2/4)==3
F=B/L
assert s.simplify(F.det()-1/L**2)==0
# normalized filter vs deterministic unitary dilation
N=np.array(B,float); lam=float(L); A=N/lam
vals,U=np.linalg.eigh(A); C=U@np.diag(np.sqrt(np.maximum(0,1-vals**2)))@U.T
W=np.block([[A,-C],[C,A]])
assert np.max(abs(W.T@W-np.eye(4)))<1e-12
err=0.; ep=0.
for phi in np.linspace(0,2*np.pi,721):
 z=np.array([np.exp(1j*phi),1])/np.sqrt(2); t=np.cos(phi)
 y=A@z; prob=np.vdot(y,y).real; y/=np.sqrt(prob)
 tt=2*np.real(np.conj(y[0])*y[1]); pred=(7*t+4*np.sqrt(3))/(7+4*np.sqrt(3)*t)
 err=max(err,abs(tt-pred),abs(abs(y[0])**2-.5)); ep=max(ep,abs(prob-(7+4*np.sqrt(3)*t)/lam**2))
assert max(err,ep)<1e-11
print('five symbolic assertions; dilation residual',np.max(abs(W.T@W-np.eye(4))))
print('721 phase controls; contrast residual',err,'success probability residual',ep)
for t in [-1,0,.5,1]:
 print('t',t,'next',(7*t+4*np.sqrt(3))/(7+4*np.sqrt(3)*t),'success',(7+4*np.sqrt(3)*t)/lam**2)
print('vacuum excitation',3,'quarter frequency ratio',lam,'opposite fixed state success',lam**-4)

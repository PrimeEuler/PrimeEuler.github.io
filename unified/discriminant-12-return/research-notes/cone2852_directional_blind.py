"""Exact directional determinant reduction, static blind directions,
finite-frequency lifting, three orthogonal detector-plane sample.
"""
import numpy as np
import sympy as s
from cone2849_directional_rank import u,v,d,k,H,det,high
from cone2848_oblique_transfer import basis,projected,oblique
from cone2843_frame_frequency import ds,noise,projector
from scipy.optimize import minimize
# reduce rational determinant to polynomial in kx,ky. Fit an exact polynomial
# ansatz then verify the symbolic identity (not a numeric approximation).
X,Y=s.symbols('X Y')
num=s.factor(det/(k[2]*(1+k[0])))
mons=[(i,j) for j in (0,2,4) for i in range(5-j)]
cs=s.symbols('c:'+str(len(mons)))
pol=sum(c*X**i*Y**j for c,(i,j) in zip(cs,mons))
eqs=s.Poly(s.cancel((pol.subs({X:k[0],Y:k[1]})-num)*d**4),u,v).coeffs()
sol=s.solve(eqs,cs,dict=True)[0]
pol=s.factor(pol.subs(sol))
assert s.factor(det-k[2]*(1+k[0])*pol.subs({X:k[0],Y:k[1]}))==0
print('reduced determinant = kz*(1+kx)*',pol)
# kx=0 exact meridian
assert s.expand(pol.subs(X,0))==1-12*Y*Y+6*Y**4
yy=s.sqrt(1-s.sqrt(30)/6);th=np.arcsin(float(yy))
print('additional static meridional blind angles deg',np.rad2deg(th),180-np.rad2deg(th))
for theta,phi in [(th,np.pi/2),(np.pi-th,np.pi/2),(np.pi/2,np.pi),(np.pi/2,0)]:
    for om in (0.,.0001,.002,.02,.1,.4):
        sv=np.linalg.svd(projected(theta,phi,om),compute_uv=False)
        print('blind theta phi omega',np.rad2deg(theta),np.rad2deg(phi),om,'sv',sv)
        if phi==np.pi and abs(theta-np.pi/2)<1e-14:assert sv[0]<1e-11
        if om==0.:assert sv[1]<1e-11
# exact co-propagating exterior case k=(-1,0,0):
# first segment K=2h constant; phase is t_f+2h*l, X_z=0.
# pure plus E_zX=0; pure cross O(D) -> projected zero at all frequencies.
# Three cyclic orthogonal proper rotations; compare equal total readout budget
# using /sqrt(3) normalization only (not a hardware model).
R0=np.eye(3);R1=np.roll(R0,1,axis=0);R2=np.roll(R0,2,axis=0)
Rs=[R0,R1,R2]
Pj=projector(3);map0=Pj@(np.column_stack([ds**4,ds**5])/noise[:,None])*(2*.5**3/3)
def fast_high(k,E):
    x,y,z=k;xx,xy,yy,xz,yz=E[0,0],E[0,1],E[1,1],E[0,2],E[1,2]
    return np.array([-xx*z-4*xy*y*z+xz*x+xz*y*y+xz-2*yy*x*z-2*yy*z+2*yz*x*y+2*yz*y,
                    -xx*y*z+xy*x*z+xy*z+xz*x*y+xz*y-yz*x*x-2*yz*x-yz])
def triple(theta,phi):
    k,Es=basis(theta,phi)
    C=np.vstack([map0@np.column_stack([fast_high(R.T@k,R.T@E@R) for E in Es]) for R in Rs])/np.sqrt(3)
    return np.linalg.svd(C,compute_uv=False)
lo=(np.inf,None);hi=(0,None)
for th0 in np.linspace(0,np.pi,91):
    for ph in np.linspace(0,2*np.pi,180,endpoint=False):
        sv=triple(th0,ph)
        if sv[-1]<lo[0]:lo=(sv[-1],(th0,ph,sv[0]))
        if sv[-1]>hi[0]:hi=(sv[-1],(th0,ph,sv[0]))
print('three-plane normalized grid minimum',lo[0],'theta phi deg',np.rad2deg(lo[1][:2]),'max singular',lo[1][2])
print('three-plane normalized grid maximum',hi[0],'theta phi deg',np.rad2deg(hi[1][:2]))
p0=lo[1][:2];m=minimize(lambda a:triple(*a)[-1],p0,method='Nelder-Mead',options={'xatol':1e-11,'fatol':1e-13})
print('local refinement at sampled worst',m.fun,'theta phi deg',np.rad2deg(m.x))
assert lo[0]>.01 and m.fun>.01

"""Rotated vacuum pp-wave axial curvature quotient; normal covector readout.
Analytic coordinate-time acceleration and pole-free segment quadrature.
"""
import sympy as s
import numpy as np
from cone2838_ppwave_axial import geom,gn,gw,Eplus,Ecross
from cone2840_axial_tilt_null import integral
from cone2843_frame_frequency import ds,noise,projector
def basis(theta,phi):
    k=np.array([np.sin(theta)*np.cos(phi),np.sin(theta)*np.sin(phi),np.cos(theta)])
    p=np.array([np.cos(theta)*np.cos(phi),np.cos(theta)*np.sin(phi),-np.sin(theta)])
    q=np.array([-np.sin(phi),np.cos(phi),0.])
    return k,np.array([np.outer(p,p)-np.outer(q,q),np.outer(p,q)+np.outer(q,p)])
def oblique(D,w,k,E):
    # Bilinear (not Hermitian) products; permits holomorphic complex D.
    p=.5*(D*D-1);y=D;r=.5*(D*D+1);a=5-p
    P=np.array([p,y,0]);U=np.array([-1.,0.,0.])
    # integrate focal -> second mirror, then -> exit; dimensionless fraction l
    l=(gn+1)/2
    X=-l[:,None]*P;t=6+r*l;K=r+k@P # r*sigma
    f=-np.einsum('ij,jk,ik->i',X,E,X)
    # r² alpha_z = 2 K k_z X.E.P - K² (E.X)_z - iω/2 K² k_z F
    c=2*K*k[2]*(X@E@P)-K*K*(X@E[:,2])-.5j*w*K*K*k[2]*f
    ans=.5*gw@((1-l)*c*np.exp(-1j*w*(t-X@k)))
    X=-P+a*l[:,None]*U;t=6+r+a*l;sig=1-k@U
    f=-np.einsum('ij,jk,ik->i',X,E,X)
    c=-2*sig*k[2]*(X@E@U)-sig*sig*(X@E[:,2])-.5j*w*sig*sig*k[2]*f
    ans-=.5*a*a*(gw@(l*c*np.exp(-1j*w*(t-X@k))))
    return ans
def matrix(theta,phi,w,heights=ds):
    k,Es=basis(theta,phi)
    return np.array([[oblique(d,w,k,E) for E in Es] for d in heights])
def projected(theta,phi,w):
    return projector(3)@(matrix(theta,phi,w)/noise[:,None])
def symbolic():
    D,h,L,l=s.symbols('D h L l',real=True)
    kx,ky,kz,Exx,Exy,Eyy,Exz,Eyz=s.symbols('kx ky kz Exx Exy Eyy Exz Eyz')
    P=s.Matrix([h*(D**2-1),2*h*D,0]);U=s.Matrix([-1,0,0]);r=h*(D**2+1);a=L-P[0]
    k=s.Matrix([kx,ky,kz]);E=s.Matrix([[Exx,Exy,Exz],[Exy,Eyy,Eyz],[Exz,Eyz,-Exx-Eyy]])
    # Integrate static acceleration, multiplied by r² first segment.
    K=r+k.dot(P);X=-l*P
    first=(1-l)*(2*K*kz*X.dot(E*P)-K**2*(E*X)[2])
    X=-P+a*l*U;sig=1-k.dot(U)
    second=-a*a*l*(-2*sig*kz*X.dot(E*U)-sig**2*(E*X)[2])
    C=s.Poly(s.integrate(s.expand(first+second),(l,0,1)),D)
    print('static arbitrary directional polynomial degree',C.degree())
    for j in range(4,C.degree()+1):print('coefficient D^'+str(j),s.factor(C.coeff_monomial(D**j)))
    k0,Es=basis(.72,.43)
    for d in (-2.1,1.7):
        E0=Es[0]
        f=C.as_expr().subs(dict(zip([D,h,L,kx,ky,kz,Exx,Exy,Eyy,Exz,Eyz],[d,.5,5,*k0,E0[0,0],E0[0,1],E0[1,1],E0[0,2],E0[1,2]])))
        assert abs(complex(f)-oblique(d,0,k0,E0))<1e-10
    return C
if __name__=='__main__':
    C=symbolic()
    k,Es=basis(0.,0.)
    worst=0.
    for D in ds:
        for w in (0.,.002,.1,.4):
            for E0,E in zip((Eplus,Ecross),Es):
                worst=max(worst,abs(integral(D,w,E0)-oblique(D,w,k,E)))
    print('normal-incidence max absolute agreement',worst)
    assert worst<1e-10
    for th,phi in [(0,0),(30,0),(45,45),(60,90),(89,0),(89,90),(90,0),(90,45),(90,90),(120,45),(180,0)]:
        for w in (0.,.1):
            C=projected(np.deg2rad(th),np.deg2rad(phi),w)
            sv=np.linalg.svd(C,compute_uv=False)
            print('theta phi omega',th,phi,w,'whitened sv',sv)
            if th==90:assert sv[-1]<1e-11
    # analytic continuation finite at complex null-direction poles D=±i.
    k,Es=basis(.72,.43)
    for D in (1j,-1j,1j+1e-8,1j-1e-8):
        print('complex D',D,'retarded C',oblique(D,.1,k,Es[0]))

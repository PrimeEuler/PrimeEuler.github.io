"""Independent finite specular ray trace for selected perturbed parabolic faces.
Separate physical aperture/reachability remains outside this controlled trace.
"""
import numpy as np
from itertools import product
from math import sin,cos,tan,atan2
import sympy as S
from cone2812_mirror_response import M,f,g,D
rng=np.random.default_rng(2814)
def rot(a):return np.array([[cos(a),-sin(a)],[sin(a),cos(a)]])
def hit(o,u,p,scale,sgn,expected):
    # local frame, x=sgn*(y²/(4*scale)-scale), sgn=+1 A, -1 R.
    tr=np.array(p[:2]);T=rot(p[2]);h=scale+p[3]
    a=T.T@(o-tr);b=T.T@u
    co=[-sgn*b[1]*b[1]/(4*h),b[0]-sgn*a[1]*b[1]/(2*h),a[0]-sgn*(a[1]*a[1]/(4*h)-h)]
    if abs(co[0])<1e-19:roots=[-co[2]/co[1]]
    else:roots=np.roots(co)
    valid=[float(np.real(x)) for x in roots if abs(np.imag(x))<1e-10 and np.real(x)>0]
    assert valid
    l=min(valid,key=lambda x:abs(x-expected));q=o+l*u
    local=T.T@(q-tr);n=T@np.array([1,-sgn*local[1]/(2*h)])
    v=u-2*np.dot(u,n)/np.dot(n,n)*n
    assert abs(local[0]-sgn*(local[1]**2/(4*h)-h))<1e-9 and abs(np.linalg.norm(v)-1)<1e-12
    return q,v,l
def trace(f,g,D,p):
    z,al=p[-2:];P=np.array([f*(D*D-1),2*f*D]);Q=-g/f*P
    u=np.array([-cos(al),-sin(al)])
    xin=max(P[0],Q[0])+3.;xout=min(P[0],Q[0])-3.
    o=np.array([xin,2*f*D+z+xin*tan(al)])
    q,v,t1=hit(o,u,p[:4],f,1,xin-P[0])
    v0=-P/np.linalg.norm(P);w=np.array([-v0[1],v0[0]])
    qF=q-np.dot(v0,q)/np.dot(v0,v)*v
    miss=w@qF
    q2,v2,t2=hit(q,v,p[4:8],g,-1,np.linalg.norm(Q-P))
    assert v2[0]<0
    out=atan2(-v2[1],-v2[0])
    intercept=q2[1]-q2[0]*v2[1]/v2[0]
    t3=(xout-q2[0])/v2[0]
    return np.array([miss,out,intercept+2*g*D,t1+t2+t3-(xin-xout+2*(f+g))])
if __name__=='__main__':
    mat=S.lambdify((f,g,D),M,'numpy');worst=0.;worst0=0.;count=0
    for ff,gg,d in product((.25,.5),(.25,.5),(1.05,1.5,2.,-1.05,-1.5,-2.)):
        base=trace(ff,gg,d,np.zeros(10));worst0=max(worst0,np.max(abs(base)))
        for j in range(5):
            p=rng.normal(size=10);p/=np.linalg.norm(p)
            eps=1e-6;got=(trace(ff,gg,d,eps*p)-trace(ff,gg,d,-eps*p))/(2*eps)
            want=mat(ff,gg,d)@p;worst=max(worst,np.max(abs(got-want)));count+=1
    assert worst0<1e-11 and worst<2e-8
    print(count,'independent selected-branch nonlinear ray controls, max baseline discrepancy',worst0,'max centered derivative discrepancy',worst)
    # Common axial shift of both mirrors, exactly invisible downstream even nonlinearly.
    for d in (1.05,1.5,2.,-1.5):
        p=np.zeros(10);p[0]=p[4]=.003
        y=trace(.5,.5,d,p)
        assert np.max(abs(y[1:]))<1e-10
        # fixed perpendicular focal screen: line intersects at signed eta Δx.
        assert abs(y[0]-.003*2*d/(1+d*d))<1e-11
        print('common axial shift',d,'outputs',y.tolist())

"""Exact static directional rank using stereographic wave direction,
and frequency/multi-plane conditioning controls."""
import sympy as s
import numpy as np
from cone2848_oblique_transfer import basis,projected,matrix,oblique
from cone2843_frame_frequency import ds,noise,projector
u,v=s.symbols('u v',real=True);d=1+u*u+v*v
k=s.Matrix([2*u,2*v,1-u*u-v*v])/d
p=s.Matrix([1-u*u+v*v,-2*u*v,-2*u])/d
q=s.Matrix([-2*u*v,1+u*u-v*v,-2*v])/d
assert s.simplify(p.cross(q)-k)==s.zeros(3,1)
assert s.simplify(s.Matrix.hstack(p,q,k).T*s.Matrix.hstack(p,q,k))==s.eye(3)
def high(k,E):
    x,y,z=k;xx,xy,yy,xz,yz=E[0,0],E[0,1],E[1,1],E[0,2],E[1,2]
    # coefficients divided by 2h³/3
    return s.Matrix([-xx*z-4*xy*y*z+xz*x+xz*y*y+xz-2*yy*x*z-2*yy*z+2*yz*x*y+2*yz*y,
                    -xx*y*z+xy*x*z+xy*z+xz*x*y+xz*y-yz*x*x-2*yz*x-yz])
H=s.Matrix.hstack(high(k,p*p.T-q*q.T),high(k,p*q.T+q*p.T)).applyfunc(s.factor)
det=s.factor(H.det())
print('stereographic high coefficient matrix',H)
print('static normalized determinant',det)
# rank test exact and compare numerical projected map. Poles? stereographic south excluded.
for uv in [(0,0),(1,0),(0,1),(s.Rational(1,2),0),(0,s.Rational(1,2)),(s.Rational(1,2),s.Rational(1,2))]:
    mm=H.subs(dict(zip((u,v),uv)))
    print('stereographic direction',uv,'rank',mm.rank(),'det',s.factor(mm.det()))
# numerical angular map dense, find small singular regions and determinant sign changes.
if __name__=='__main__':
    P=projector(3)
    # exact static axial detector coefficient comparison at random stereographic coords
    V=np.column_stack([ds**4,ds**5]);map0=P@(V/noise[:,None])*(2*.5**3/3)
    rng=np.random.default_rng(2849);err=0.
    for _ in range(25):
        a,b=rng.uniform(-2,2,2);subs={u:a,v:b};kk=np.array(k.subs(subs),float).ravel()
        pp=np.array(p.subs(subs),float).ravel();qq=np.array(q.subs(subs),float).ravel()
        Es=[np.outer(pp,pp)-np.outer(qq,qq),np.outer(pp,qq)+np.outer(qq,pp)]
        num=P@(np.array([[oblique(D,0,kk,E) for E in Es] for D in ds])/noise[:,None])
        ex=map0@np.array(H.subs(subs),float);err=max(err,np.max(abs(ex-num)))
    print('static projected exact coefficient agreement',err);assert err<1e-11
    # sample full sphere using explicit coefficient formula, no quadrature at static.
    best=(0,None);mins=[]
    for th in np.linspace(0,np.pi,91):
        for ph in np.linspace(0,2*np.pi,181,endpoint=False):
            kk,Es=basis(th,ph)
            hh=np.array(s.Matrix.hstack(*[high(kk,E) for E in Es]),float)
            sv=np.linalg.svd(map0@hh,compute_uv=False)
            if sv[-1]>best[0]:best=(sv[-1],(np.rad2deg(th),np.rad2deg(ph),sv[0]))
    print('static sampled max minimum singular gain',best)

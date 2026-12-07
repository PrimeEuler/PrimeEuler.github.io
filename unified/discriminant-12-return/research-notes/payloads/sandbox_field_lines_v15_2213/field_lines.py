import numpy as np
from scipy.optimize import brentq

c=1.0; g=1.0
# trajectory at retarded time tr: xq = sqrt(1+tr^2), at t=0 charge at (1,0), v=0, proper accel 1 in +x
def E_field(x,y,tobs=0.0):
    # solve retarded s = tobs-tr >0, s = |r-rq(tr)|, tr=tobs-s
    def f(s):
        tr=tobs-s
        xq=np.sqrt(1+tr*tr)
        return s - np.hypot(x-xq, y)
    # scan for root
    ss=np.linspace(1e-9,50,20001)
    vals=[f(s) for s in ss]
    root=None
    for i in range(len(ss)-1):
        if vals[i]==0: root=ss[i]; break
        if vals[i]*vals[i+1]<0:
            root=brentq(f,ss[i],ss[i+1],xtol=1e-14); break
    if root is None: return None
    s=root; tr=tobs-s; xq=np.sqrt(1+tr*tr)
    beta=tr/np.sqrt(1+tr*tr)  # vx/c
    betadot=1.0/(1+tr*tr)**1.5
    Rvec=np.array([x-xq,y,0.0]); R=s; n=Rvec/R
    b=np.array([beta,0,0]); bd=np.array([betadot,0,0])
    kappa=1-n@b
    vel=(n-b)*(1-beta*beta)/(kappa**3*R*R)
    rad=np.cross(n, np.cross(n-b, bd))/(kappa**3*R)
    E=vel+rad
    return E[:2], dict(tr=tr, R=R, kappa=kappa, vel=vel[:2], rad=rad[:2])

def trace(theta, eps=0.02, ds=0.01, nsteps=1200):
    x0=1+eps*np.cos(theta); y0=eps*np.sin(theta)
    pts=[(x0,y0)]
    x,y=x0,y0
    for i in range(nsteps):
        r=E_field(x,y)
        if r is None: break
        E=r[0]; nrm=np.hypot(*E)
        if nrm==0: break
        ux,uy=E/nrm
        # RK2 midpoint
        xm=x+0.5*ds*ux; ym=y+0.5*ds*uy
        r2=E_field(xm,ym)
        if r2 is None: break
        E2=r2[0]; n2=np.hypot(*E2); ux,uy=E2/n2
        x+=ds*ux; y+=ds*uy
        pts.append((x,y))
        if np.hypot(x-1,y)>8: break
        if x<0.02: break
    return np.array(pts)

def conic_fit(pts):
    x,y=pts[:,0],pts[:,1]
    # fit Ax^2+Bxy+Cy^2+Dx+Ey=1 (general conic, algebraic)
    M=np.column_stack([x*x,x*y,y*y,x,y])
    # normalize scale of columns roughly
    try:
        coef,res,rank,sv=np.linalg.lstsq(M,np.ones_like(x),rcond=None)
    except Exception as e:
        return None
    pred=M@coef
    rms=np.sqrt(np.mean((pred-1)**2))
    A,B,C,D,Ee=coef
    disc=B*B-4*A*C
    return dict(coef=coef, rms=rms, disc=disc, A=A,B=B,C=C)

def parabola_x_fit(pts):
    # x = a y^2 + b y + c  (axis horizontal, our mesh form)
    x,y=pts[:,0],pts[:,1]
    M=np.column_stack([y*y,y,np.ones_like(y)])
    coef, *_ = np.linalg.lstsq(M,x,rcond=None)
    pred=M@coef; rms=np.sqrt(np.mean((pred-x)**2))
    return coef, rms
def parabola_y_fit(pts):
    x,y=pts[:,0],pts[:,1]
    M=np.column_stack([x*x,x,np.ones_like(x)])
    coef, *_ = np.linalg.lstsq(M,y,rcond=None)
    pred=M@coef; rms=np.sqrt(np.mean((pred-y)**2))
    return coef, rms
def circle_fit(pts):
    x,y=pts[:,0],pts[:,1]
    M=np.column_stack([2*x,2*y,np.ones_like(x)])
    rhs=x*x+y*y
    coef,*_=np.linalg.lstsq(M,rhs,rcond=None)
    cx,cy,c0=coef; R=np.sqrt(c0+cx*cx+cy*cy)
    pred=np.hypot(x-cx,y-cy)
    rms=np.sqrt(np.mean((pred-R)**2))
    return (cx,cy,R), rms

angles=[0,30,60,90,120,150,180,210,240,270,300,330]
print(f"{'ang':>5} {'npts':>5} {'conicRMS':>10} {'disc':>12} {'parXrms':>10} {'parYrms':>10} {'circRMS':>10} {'center/R':>28}")
results={}
for deg in angles:
    th=np.deg2rad(deg)
    pts=trace(th)
    results[deg]=pts
    if len(pts)<30:
        print(deg, "short", len(pts)); continue
    # use middle portion away from near-charge singularity? use all
    cf=conic_fit(pts); (px,rx)=parabola_x_fit(pts); (py,ry)=parabola_y_fit(pts); (circ,rc)=circle_fit(pts)
    print(f"{deg:5d} {len(pts):5d} {cf['rms']:10.2e} {cf['disc']:12.4e} {rx:10.2e} {ry:10.2e} {rc:10.2e}  ({circ[0]:.3f},{circ[1]:.3f}) R={circ[2]:.3f}")
    np.savez(f"line_{deg}.npz", pts=pts)

# straight-ahead check: theta=0 line should be y=0 exactly
pts=results[0]
print("\ntheta=0 max|y|:", np.max(np.abs(pts[:,1])))
pts=results[180]
print("theta=180 max|y|:", np.max(np.abs(pts[:,1])), "x range", pts[:,0].min(), pts[:,0].max())
# sample E at a few points for sanity: on axis ahead/behind, transverse
for (x,y) in [(2,0),(0.5,0),(1,1),(1,-2),(3,2)]:
    r=E_field(x,y)
    print(f"E at ({x},{y}) = {r[0]}, tr={r[1]['tr']:.4f} R={r[1]['R']:.4f} vel={r[1]['vel']} rad={r[1]['rad']}")

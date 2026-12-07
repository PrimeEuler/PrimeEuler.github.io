import numpy as np
from scipy.optimize import brentq

def E_field(x,y):
    def f(s):
        tr=-s
        xq=np.sqrt(1+tr*tr)
        return s - np.hypot(x-xq, y)
    ss=np.linspace(1e-9,50,20001)
    vals=[f(s) for s in ss]
    root=None
    for i in range(len(ss)-1):
        if vals[i]*vals[i+1]<0:
            root=brentq(f,ss[i],ss[i+1],xtol=1e-14); break
    if root is None: return None
    s=root; tr=-s; xq=np.sqrt(1+tr*tr)
    beta=tr/np.sqrt(1+tr*tr); betadot=1.0/(1+tr*tr)**1.5
    Rvec=np.array([x-xq,y,0.0]); R=s; n=Rvec/R
    b=np.array([beta,0,0]); bd=np.array([betadot,0,0])
    kappa=1-n@b
    E=(n-b)*(1-beta*beta)/(kappa**3*R*R) + np.cross(n, np.cross(n-b, bd))/(kappa**3*R)
    return E[:2]

print("Direct pointwise test: on the claimed circle for launch angle theta,")
print("E must be tangent to the circle, i.e. E . (P - C) = 0 with C=(0,cot theta).")
worst=0.0
for deg in [20,30,45,60,90,120,150]:
    th=np.deg2rad(deg); cot=1/np.tan(th); csc=1/np.sin(th)
    C=np.array([0.0,cot])
    devs=[]
    for phi in np.linspace(0.15,2*np.pi-0.15,25):
        P=C+csc*np.array([np.cos(phi),np.sin(phi)])
        if np.hypot(*(P-np.array([1.0,0.0])))<0.05: continue
        if P[0]<0.05: continue  # outside the right Rindler wedge: no retarded signal from the charge reaches x<0 at t=0
        E=E_field(P[0],P[1])
        dev=abs(E@(P-C))/(np.hypot(*E)*csc)
        devs.append(dev)
    devs=np.array(devs); worst=max(worst,devs.max())
    print(f"theta={deg:4d}  centre=(0,{cot:+.4f}) R={csc:.4f}  max |cos(E,radius)| over 25 pts = {devs.max():.3e}")
print(f"WORST over all lines: {worst:.3e}   (0 = E exactly tangent to the claimed circles)")
# control: same test against a mesh parabola through the charge with same launch tangent would NOT be exact;
# parabola x = 1 - (tan?) -- use vertex-at-charge parabola y^2 form rotated: skip, fit residuals in output.txt govern.

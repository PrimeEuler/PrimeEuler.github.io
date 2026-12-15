import numpy as np
import sympy as s
import mpmath as mp
from hashlib import sha256
from pathlib import Path
u,v=s.symbols('u v',positive=True)
T=(u+v)/2; X=(u-v)/2; R=s.sqrt(u*v); p=1/u; q=1/v
F=X**2/(R*T)
assert s.simplify(F-(q-p)**2/(2*s.sqrt(p*q)*(p+q)))==0
assert s.simplify(F.subs({u:v,v:u},simultaneous=True)-F)==0
assert s.simplify(F.subs({u:u/2,v:v/2},simultaneous=True)-F)==0
mp.mp.dps=100
worst=0.; cubicerr=[]; count=0; minlead=mp.inf
for D in range(2,65):
    T=D/2; m=np.arange(D)-(D-1)/2; x=m[:-1]+.5
    w=np.sqrt(T*T-x*x); Jp=np.diag(w,-1); S=np.diag(np.ones(D-1),-1)
    Q=np.diag(m*m); comm=lambda A,B:A@B-B@A
    target=np.diag(x*x/T,-1)
    worst=max(worst,np.max(abs(comm(Q,comm(Q,S))/(4*T)-target)))
    hc=(m**3-m/4)/(3*T*T); f=x*x/(T*w); gap=np.diff(hc)
    worst=max(worst,np.max(abs(gap-x*x/T**2)))
    nz=x!=0
    if np.any(nz): worst=max(worst,np.max(abs((f[nz]-gap[nz])/f[nz]-(1-w[nz]/T))))
    z=sorted(set(mp.mpf(int(round(2*a)))**2/D**2 for a in x))
    dd=[a/mp.sqrt(1-a) for a in z]
    for order in range(1,len(z)):
        dd=[(dd[k+1]-dd[k])/(z[k+order]-z[k]) for k in range(len(dd)-1)]
    if len(z)>1:
        assert dd[0]>0
        minlead=min(minlead,dd[0])
    count+=D-1
    if D in [3,4,8,16,32,64]:
        keep=(abs(x/T)<=.5)&nz
        print('D',D,'distinct squares',len(z),'minimum odd degree',2*len(z)-1,'max cubic relative error',max((1-w/T),default=0),'inner error',max((1-w[keep]/T),default=0))
assert worst<1e-10
print('edge controls',count,'max algebra error',worst,'min highest divided difference',mp.nstr(minlead,12))
# Actual two-spin-half axial exchange, triplet m=-1,0,1 and singlet.
sx=np.array([[0,1],[1,0]],complex)/2; sy=np.array([[0,-1j],[1j,0]])/2; sz=np.diag([.5,-.5]); I=np.eye(2)
A=[np.kron(a,I) for a in [sx,sy,sz]]; B=[np.kron(I,a) for a in [sx,sy,sz]]; Lz=A[2]+B[2]
P=np.array([[0,0,1,0],[0,1/np.sqrt(2),0,1/np.sqrt(2)],[0,1/np.sqrt(2),0,-1/np.sqrt(2)],[1,0,0,0]])
f=1/(6*np.sqrt(2)); rng=np.random.default_rng(2623); pairerr=0.; maxmix=0.
for _ in range(200):
    b,kp,kz=rng.uniform(-2,2,3)
    H=b*Lz+kp*(A[0]@B[0]+A[1]@B[1])+kz*A[2]@B[2]
    Ht=P.T@H@P; energies=np.array([-b+kz/4,kp/2-kz/4,b+kz/4,-kp/2-kz/4])
    pairerr=max(pairerr,np.max(abs(Ht-np.diag(energies))),np.max(abs(np.diff(np.diag(Ht)[:3])-[b+(kp-kz)/2,b-(kp-kz)/2])))
    Hmatch=f*Lz+kp*sum(a@b for a,b in zip(A,B)); d=P.T@Hmatch@P
    pairerr=max(pairerr,np.max(abs(np.diff(np.diag(d)[:3])-f)))
    maxmix=max(maxmix,np.max(abs(d[:3,3])))
assert max(pairerr,maxmix)<1e-12
print('paired controls',200,'gap error',pairerr,'singlet leakage',maxmix,'matching triplet gap',f)
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())

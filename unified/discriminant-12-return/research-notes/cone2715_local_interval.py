"""Directed interval local Weyl contribution and numerator of D.
Cauchy remainder from frozen exact polynomial hierarchy (G2671).
"""
import cone2671_local_solid as poly
from mpmath import iv
from fractions import Fraction as F
from cone2713_pair_tail import rational,upp
iv.dps=50
QQ=poly.QQ
def I(c):
    return iv.mpf(int(c.numerator))/int(c.denominator)
def eval_poly(c,x):
    v=iv.mpf(0)
    for a in reversed(c):v=v*x+I(a)
    return v
def data():
    R,x,y,z=poly.R,poly.x,poly.y,poly.z
    chi=(1-x*x)**3*(1-y*y/4)**3*(1-z*z)**3
    E0=[poly.diff(chi,1)/10,-poly.diff(chi,0)/10,R.zero]
    E=[poly.evolve(p) for p in E0];B=[-poly.evolve(p,1) for p in poly.curl(E0)]
    M=poly.stf([[-E[i]*E[j]-3*B[i]*B[j] for j in range(3)] for i in range(3)])
    mom=[];momL=[]
    while any(p for row in M for p in row):
        mom.append([poly.center(M[i][i]) for i in range(3)])
        momL.append([poly.center(-poly.lap(M[i][i])) for i in range(3)])
        M=poly.A(M)
    seq=[mom,momL,mom[1:]]
    C=[poly.coeffs(a,60) for a in seq];caps=[poly.cauchy_bound(a) for a in seq]
    return C,caps,poly.center(B[2])
def local(t,D):
    C,caps,b=D;s=iv.log(I(t))
    # |s|<=.06. Cauchy at radius 1, exact rational geometric remainder.
    r=F(3,50);e0=r**61/(1-r);ed=r**60*(61-60*r)/(1-r)**2
    def rem(cap,e):
        x=I(F(int(cap.numerator),int(cap.denominator))*e);return iv.mpf([-x.b,x.b])
    V=[[eval_poly(c,s)+rem(cap,e0) for c in group] for group,cap in zip(C,caps)]
    Vd=[eval_poly([c[j]*j for j in range(1,len(c))],s)+rem(caps[0],ed) for c in C[0]]
    bz=sum(I(c)*s**m for m,c in b.items())
    S=[bz*bz,bz*bz,-2*bz*bz] # Bz physical =sqrt3*bz
    T=I(t)
    Wloc=[I(F(3,2))/T**2*(-3*si/T**2+(-vd/3+vl-2*va/3)/T) for si,vd,vl,va in zip(S,Vd,V[1],V[2])]
    P=[v/T**3+9*si/T**4 for v,si in zip(V[0],S)]
    Pnorm=iv.sqrt(sum(v*v for v in P))
    return Wloc,Pnorm
if __name__=='__main__':
    D=data()
    print('Cauchy caps',list(map(float,D[1])),flush=True)
    for t in map(F,('1.02','1.04','1.06')):
        W,P=local(t,D)
        print('t',float(t),'Wloc',*[str(x) for x in W],'Pnorm',str(P),flush=True)

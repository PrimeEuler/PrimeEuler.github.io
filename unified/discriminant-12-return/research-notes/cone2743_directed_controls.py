"""Independent small-box controls of Euclidean shells and upper-only quadratures."""
import numpy as np
from fractions import Fraction as F
from math import isqrt
from mpmath import iv
from cone2716_reference_interval import fhe
from cone2713_pair_tail import rational
from cone2737_euclidean_shell import shell_euclidean,cap as valcap,sup_log,up,add,mul,ru
from cone2739_euclidean_derivative import cap as dercap
from cone2728_derivative_tail import field_mass,moments
def check_shell(J):
    H,*_=shell_euclidean(J);R=[iv.mpf(0) for _ in H]
    fs=[[abs(fhe(3,a,j))*(1+(j>0)) for j in range(J+1)] for a in (1,2)]
    for i in range(J+1):
        for j in range(J+1):
            for k in range(J+1):
                n=i*i+j*j+k*k;b=isqrt(n);b+=b*b<n
                mass=iv.sqrt(iv.mpf(i*i+j*j))*fs[0][i]*fs[1][j]*fs[0][k]/20
                R[b]+=mass
    assert all(F(float(h))>=rational(v._mpi_[1]) for h,v in zip(H,R))
    return max(float(F(float(h))-rational(v._mpi_[0])) for h,v in zip(H,R))
def rational_control(t,J):
    H,_,_,miss=shell_euclidean(J);H=list(map(lambda x:F(float(x)),H));miss=F(float(miss))
    s=sup_log(t);M,Mw,L,Lw=field_mass(J);missw=2*(M*Mw-L*Lw)
    BS=4*s*miss;BR=12*s*miss;DS=s*(20*miss+F(5,2)*missw);DR=4*miss+4*s*(12*miss+2*missw)
    for b,hb in enumerate(H):
        if not hb:continue
        for c,hc in enumerate(H):
            if not hc:continue
            mass=hb*hc;kmax=F((b+c)**2,4);kmean=F(b*b+c*c,4)
            o2=3*kmax;g2=2+F(3,2)*kmean;w2=1+kmax;Rcoef=kmean*o2/8
            C=F(float(add(2.,mul(1.25,up(np.sqrt(float(kmean)))))))
            A=12+b+c;B=4+2*w2;G=3*w2
            S=R=S2=R2=F(0)
            for a,b0,c0,d,e,f,g,h,i in moments(8):
                a,b0,c0,d,e,f,g,h,i=a*s,b0*s**3,c0*s**3,d*s**5,e*s**5,f*s**2,g*s**6,h*s**7,i*s**4
                sv=min(4*a,o2*b0,g2*c0,o2*g2*d/4)
                S+=sv;R+=min(12*a,3*Rcoef*e,4*(a+f+w2*c0),Rcoef*(e+g+w2*h))
                S2+=4*sv+min(2*C*a,C*o2*b0/2,2*g2*f,g2*o2*i/2)
                R2+=min(4*A*a,A*Rcoef*e,4*(2*a+B*f+G*c0),Rcoef*(2*e+B*g+G*h))
            BS+=mass*S;BR+=mass*R;DS+=mass*S2;DR+=mass*(R2+min(4,Rcoef*s**4))
    E=F(3,2)/t**2*(6*BS+F(49,20)*BR);Ed=F(3,2)/t**2*(6*DS+F(49,20)*DR)
    U=F(float(valcap(t,J)));Ud=F(float(dercap(t,J)))
    assert U>=E and Ud>=Ed
    return float(U-E),float(Ud-Ed)
def inversion_control():
    rng=np.random.default_rng(2743);err=0.
    for _ in range(100):
        a=rng.normal(size=3);X=rng.normal(size=3);E=rng.uniform(.01,.9)*np.linalg.norm(a)
        den=a@a-E*E;z=(a+E*X/np.linalg.norm(X))/den;w=z/(z@z)
        r=abs(np.linalg.norm(w-a)-E);v=abs(w@X/(w@w)-(a@X+E*np.linalg.norm(X))/den)
        err=max(err,r,v)
    assert err<1e-12
    return err
if __name__=='__main__':
    print('direct iv shell control J6 gap upper',check_shell(6),flush=True)
    for t in map(F,('1.06','1.10')):
        print('rational replay J6',float(t),'positive excess',rational_control(t,6),flush=True)
    print('100 inversion ball support controls max error',inversion_control(),flush=True)

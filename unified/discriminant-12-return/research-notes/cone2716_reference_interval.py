"""Enclose exact-initial conserved reference on inclusive J=64 box.
mpmath.iv for elementary functions, binary64 outward nextafter interval
arithmetic for array ops, conservative absolute summation bound.
No unvalidated scipy transforms. IEEE 754 binary64, round to nearest assumed.
"""
import numpy as np
from mpmath import iv
from math import factorial,prod
from fractions import Fraction as F
from cone2713_pair_tail import rational
from cone2715_local_interval import data,local
from cone2714_shell_remainder import cap
from cone2708_anchor_bounds import bound
iv.dps=40
def lower(x):return np.nextafter(x,-np.inf)
def upper(x):return np.nextafter(x,np.inf)
class I:
    __array_priority__=10000
    def __init__(self,l,h=None):
        self.l=np.asarray(l,dtype=np.float64);self.h=np.asarray(l if h is None else h,dtype=np.float64)
    def __add__(self,o):
        o=asI(o);return I(lower(self.l+o.l),upper(self.h+o.h))
    __radd__=__add__
    def __neg__(self):return I(-self.h,-self.l)
    def __sub__(self,o):return self+-asI(o)
    def __rsub__(self,o):return asI(o)+-self
    def __mul__(self,o):
        o=asI(o);v=np.array([self.l*o.l,self.l*o.h,self.h*o.l,self.h*o.h])
        return I(lower(v.min(axis=0)),upper(v.max(axis=0)))
    __rmul__=__mul__
    def __truediv__(self,o):
        o=asI(o);assert np.all((o.l>0)|(o.h<0))
        return self*I(lower(1/o.h),upper(1/o.l))
    def __rtruediv__(self,o):return asI(o)/self
    def __getitem__(self,k):return I(self.l[k],self.h[k])
    def sum(self,axis=None):
        if axis is None:n=self.l.size
        elif isinstance(axis,tuple):n=prod(self.l.shape[i] for i in axis)
        else:n=self.l.shape[axis]
        # each reduction <=n additions; gamma_n <=2*n*2^-53.
        # maxabs*n upper bound on sum of magnitudes. Add ample subnormal allowance.
        a=np.max(np.maximum(abs(self.l),abs(self.h)),axis=axis)
        err=upper((4*np.finfo(float).eps*n*n)*a+1e-290)
        return I(lower(self.l.sum(axis=axis)-err),upper(self.h.sum(axis=axis)+err))
def asI(x):return x if isinstance(x,I) else I(x)
def fromiv(x):
    lo,hi=map(rational,x._mpi_)
    return I(lower(float(lo)),upper(float(hi)))
def rationalI(n,d=1):return fromiv(iv.mpf(n)/d)
def pack(xs):
    return I(np.array([x.l for x in xs]),np.array([x.h for x in xs]))
def fhe(p,a,j):
    x=iv.mpf(a)*j/2
    if not j:return iv.mpf(a)*2**(p+1)*factorial(p)/(4*iv.pi*prod(range(1,2*p+2,2)))
    z=iv.sin(x)/x;w=iv.sin(x)/x**2-iv.cos(x)/x
    for n in range(1,p):z,w=w,(2*n+1)*w/x-z
    return iv.mpf(a)*2**(p+1)*factorial(p)*w/(4*iv.pi*x**p)
def init(J):
    fs=[]
    for a in (1,2):
        Fv=[];Dv=[]
        for j in range(J+1):
            w=1+(j>0)
            Fv.append(fromiv(w*fhe(6,a,j)))
            Dv.append(fromiv(w*iv.mpf(36)/a**2*(fhe(4,a,j)-fhe(5,a,j))))
        fs.extend([pack(Fv),pack(Dv)])
    return fs
def trigs(J,t):
    s=iv.log(iv.mpf(t.numerator)/t.denominator)
    # only values that occur as integer sum of three squares
    j=np.arange(J+1);idx=np.unique(j[:,None,None]**2+j[None,:,None]**2+j[None,None,:]**2)
    tables=[]
    for c in (0,1,F(3,2)):
        vals=[[],[],[]]
        for b in idx:
            L=iv.mpf(int(b))/4
            w=iv.sqrt(L if c==0 else 1+iv.mpf(c.numerator)/c.denominator*L)
            vals[0].append(fromiv(iv.cos(w*s)))
            vals[1].append(fromiv(s if c==0 and b==0 else iv.sin(w*s)/w))
            vals[2].append(fromiv(w**2))
        ts=[]
        for v in vals:
            p=pack(v);l=np.zeros(3*J*J+1);h=l.copy();l[idx]=p.l;h[idx]=p.h;ts.append(I(l,h))
        tables.append(ts)
    return fromiv(s),tables
def ref(J,t,fs):
    F1,D1,F2,D2=fs;s,T=trigs(J,t)
    ti=rationalI(t.denominator,t.numerator);t2=ti*ti
    y,z=np.meshgrid(np.arange(J+1)/2,np.arange(J+1)/2,indexing='ij')
    gyfz=F2[:,None]*F1[None,:];dyfz=D2[:,None]*F1[None,:]
    out=I(np.zeros(3))
    third=rationalI(1,3);c01=rationalI(1,100);c0025=rationalI(1,400)
    for i in range(J+1):
        x=np.full_like(y,i/2);q=np.array([x,y,z]);L=(q*q).sum(axis=0);Ls=np.where(L>0,L,1.)
        n2=q*q/Ls # use rigorous division separately below
        n2=I(q*q)/Ls;sn=n2-third;H=I(q*q)-I(L)*third
        j2=(4*L).astype(int)
        ex=c01*F1[i]*dyfz;ey=c01*D1[i]*gyfz;r0=(ex+ey)/2
        Sd=pack([2*third*r0-ex,2*third*r0-ey,2*third*r0])
        xy=-c0025*x*y*F1[i]*gyfz
        Sq=Sd*q+pack([xy*y,xy*x,I(np.zeros_like(y))])
        nn=(Sq*q).sum(axis=0)/Ls
        scalar=3*nn/2
        # vector diagonal =2 n_i(Sq_i/k - n_i nn)
        vec=2*(Sq*q/Ls-n2*nn)
        a=3*nn
        co,si,_=[v[j2] for v in T[0]]
        r=r0*co-a*(1-co);Jv=3*s*Sq+q*((r0+a)*si-a*s)
        def u(c,k):
            co,si,w2=[v[j2] for v in T[k]]
            g=-18/(2+c*I(L))
            return g*(t2-ti*(co-si)),g*(-2*t2+ti*(2*co+(w2-1)*si))
        ul,uld=u(1,1);_,uvd=u(rationalI(3,2),2)
        Uq=2*third*L*scalar*ul;Udq=2*third*L*scalar*uld
        R1=H*(3*t2*r-Uq/2)/(1+L)
        qJ=(Jv*q).sum(axis=0)
        st=2*(Jv*q-third*qJ)
        R2=(4*third*L*scalar*uld*sn+L*vec*uvd+6*t2*st)/(4+3*L)
        R3=-H*(Udq/2+3*t2*qJ)/((1+L)*(4+3*L))
        R=R1+R2+R3
        out=out+(R-third*R.sum(axis=0)).sum(axis=(1,2))
    return rationalI(3,2)*t2*out
if __name__=='__main__':
    J=64;fs=init(J);D=data()
    for t in map(F,('1.02','1.04','1.06')):
        Wl,P=local(t,D);W=ref(J,t,fs)+pack([fromiv(x) for x in Wl]);p=fromiv(P)
        # conservative conversion from interval box to norm.
        m=np.where((W.l>0)|(W.h<0),np.minimum(abs(W.l),abs(W.h)),0)
        M=np.maximum(abs(W.l),abs(W.h))
        nlo=lower(np.sqrt(lower(np.sum(lower(m*m)))-1e-16))
        nhi=upper(np.sqrt(upper(np.sum(upper(M*M)))+1e-16))
        e=upper(float(F(bound(J))+cap(t,128)))
        lo=lower(nlo-e);hi=upper(nhi+e)
        print('t',float(t),'W reference+local component enclosure',W.l.tolist(),W.h.tolist(),flush=True)
        print('Pnorm',p.l,p.h,'W anchor norm enclosure',nlo,nhi,'total analytic error',e,'W norm bounds',max(0,lo),hi,flush=True)
        if lo>0:print('CERTIFIED D enclosure',lower(p.l/(2*hi)),upper(p.h/(2*lo)),flush=True)
        else:print('no positive denominator certificate from all-band remainder',flush=True)

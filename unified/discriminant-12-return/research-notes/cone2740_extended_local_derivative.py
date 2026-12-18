"""Extension of G2730 local derivative to |s|<=.1, same rational coefficients."""
from fractions import Fraction as F
from mpmath import iv
from cone2715_local_interval import data,I as ivrat,eval_poly
from cone2722_continuous_weyl import TBox
from cone2738_extended_points import local_slab
from cone2716_reference_interval import fromiv
def local_derivative(T,D):
    C,caps,b=D;s=iv.log(T);r=F(1,10);n=61
    assert s.b<=ivrat(r).a and s.a>=0
    e0=r**n/(1-r)
    ed=r**(n-1)*(n-(n-1)*r)/(1-r)**2
    edd=r**(n-2)*(F(n*(n-1))/(1-r)+F(2*n-1)*r/(1-r)**2+r*(1+r)/(1-r)**3)
    es=r**(n-2)/(1-r)
    esd=r**(n-3)*(n-2-(n-3)*r)/(1-r)**2
    def rem(B,e):
        x=ivrat(F(int(B.numerator),int(B.denominator))*e)
        return iv.mpf([-x.b,x.b])
    V=[[eval_poly(c,s)+rem(B,e0) for c in group] for group,B in zip(C,caps)]
    Vd=[[eval_poly([c[j]*j for j in range(1,len(c))],s)+rem(B,ed) for c in group] for group,B in zip(C,caps)]
    Vdd=[eval_poly([c[j]*j*(j-1) for j in range(2,len(c))],s)+rem(caps[0],edd) for c in C[0]]
    bz=sum(ivrat(c)*s**m for m,c in b.items());bzd=sum(ivrat(c)*m*s**(m-1) for m,c in b.items())
    S=[bz**2,bz**2,-2*bz**2];Sd=[2*bz*bzd,2*bz*bzd,-4*bz*bzd]
    Y=[-vd/3+vl-2*va/3 for vd,vl,va in zip(Vd[0],V[1],V[2])]
    Yd=[-vdd/3+vld-2*vad/3 for vdd,vld,vad in zip(Vdd,Vd[1],Vd[2])]
    Wd=[ivrat(F(3,2))*(-3/T**4*(sd-4*si)+(yd-3*y)/T**3) for si,sd,y,yd in zip(S,Sd,Y,Yd)]
    assert all(c[0]==c[1]==0 for c in C[0]) and all(m>=1 for m in b)
    Vs=[eval_poly(c[2:],s)+rem(caps[0],es) for c in C[0]]
    Vsd=[eval_poly([c[j]*(j-2) for j in range(3,len(c))],s)+rem(caps[0],esd) for c in C[0]]
    zs=sum(ivrat(c)*s**(m-1) for m,c in b.items());zsd=sum(ivrat(c)*(m-1)*s**(m-2) for m,c in b.items() if m>=2)
    Ss=[zs**2,zs**2,-2*zs**2];Ssd=[2*zs*zsd,2*zs*zsd,-4*zs*zsd]
    Q=[v/T**3+9*si/T**4 for v,si in zip(Vs,Ss)]
    Qd=[(vd-3*v)/T**3+9*(ssd-4*ss)/T**4 for vd,v,ssd,ss in zip(Vsd,Vs,Ssd,Ss)]
    Qlog=sum(x*y for x,y in zip(Q,Qd))/sum(x**2 for x in Q)
    return Wd,Q,Qd,Qlog
if __name__=='__main__':
    D=data()
    for t in map(F,('1.06','1.07','1.08','1.09','1.10')):
        Wd,Q,Qd,Qlog=local_derivative(TBox(t,t).numerator,D)
        d=F(1,1000000)
        # At 1.10 the plus time still has log <.1 (causal local radius).
        A,_,_,QA=local_slab(TBox(t-d,t-d).numerator,D)
        B,_,_,QB=local_slab(TBox(t+d,t+d).numerator,D)
        err=max(abs(float(((y-x)*ivrat(t/(2*d))).mid)-float(z.mid)) for x,y,z in zip(A,B,Wd))
        errq=max(abs(float(((y-x)*ivrat(t/(2*d))).mid)-float(z.mid)) for x,y,z in zip(QA,QB,Qd))
        print('t',float(t),'Qlog',float(Qlog.mid),'Wloc_s',[float(x.mid) for x in Wd],'fd gaps',err,errq,flush=True)

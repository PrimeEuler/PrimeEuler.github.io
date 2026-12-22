"""Focal-only parity inversion and uniform-acceleration obstruction.
Distinguish fixed supported static observer acceleration from curvature.
"""
import sympy as S
from cone2816_tidal_relay import tidal,prop,f,g,D,L,basis,P,Q,r,R,u,v,J,n
from cone2812_mirror_response import M
F=S.Rational
q=S.symbols('q',positive=True)
AA,BB,CC,ax,bx,tilt,axg,ayg=S.symbols('A B C a b tilt Ux Uy',real=True)
K=tidal(f,f)
mf=(K[0,:]*S.Matrix([AA,BB,CC]))[0]+2*D*ax/(1+D**2)-(D**2-1)*bx/(1+D**2)+f*(1+D**2)*tilt
odd=S.factor(((mf-mf.subs(D,-D))*(1+D**2)/(4*D)).subs(D,S.sqrt(q)))
even=S.factor(((mf+mf.subs(D,-D))/(2*f*(1+D**2))).subs(D,S.sqrt(q)))
U=2*f**3*(4*CC-AA)/3;V=-2*f**2*L*CC
assert S.simplify(odd-(ax+(1+q)**2*(U*(q-1)+V)))==0
d32=odd.subs(q,3)-odd.subs(q,2);d52=odd.subs(q,5)-odd.subs(q,2)
assert S.simplify((7*d52-27*d32)/324-U)==0
assert S.simplify((135*d32-23*d52)/324-V)==0
assert S.simplify(even.subs(q,5)-even.subs(q,2)-17*f*f*BB)==0
print('three signed magnitudes sqrt(2),sqrt(3),sqrt(5) exact focal inversion PASS; input relative angle included')
print('odd normalized focal',odd)
print('even normalized focal',even)
# Independent static linear potential slopes (zero curvature at first order).
def uniform(ff,gg,dd,ll,Fvec):
    sub={f:ff,g:gg,D:dd}
    pp=P.subs(sub,simultaneous=True);qq=Q.subs(sub,simultaneous=True)
    vv=v.subs(sub,simultaneous=True);rr=r.subs(sub,simultaneous=True);RR=R.subs(sub,simultaneous=True)
    def drive(o,k,l):
        c=-2*(J*k).dot(Fvec)
        return c*l,c*l*l/2,-2*Fvec.dot(o*l+k*l*l/2)
    l1=ll-pp[0];l2=rr+RR;l3=qq[0]+ll
    k1,s1,t1=drive(S.Matrix([ll,pp[1]]),u,l1)
    py=-s1;om=-py/rr-k1
    kf,sf,tf=drive(pp,vv,rr);miss=py+rr*om+sf
    k2,s2,t2=drive(pp,vv,l2);qy=py+l2*om+s2;b=qy/RR-om-k2
    k3,s3,t3=drive(qq,u,l3);beta=b+k3
    return S.Matrix([miss,beta,qy-l3*b-s3+ll*beta,t1+t2+t3]).applyfunc(S.factor)
def G(ff,gg,dd,ll):
    return S.Matrix.hstack(uniform(ff,gg,dd,ll,S.Matrix([1,0])),uniform(ff,gg,dd,ll,S.Matrix([0,1])))
GG=G(f,f,D,L)
assert GG[3,:]==S.zeros(1,2)
# Focal curvature direction 4A+C (i.e. A=4 C) is indistinguishable
# from uniform axial potential gradient: m_T = 2 L * m_gradX.
assert S.factor(4*K[0,0]+K[0,2]-2*L*GG[0,0])==0
print('exact focal-only obstruction: column (4A+C) = 2L column uniform X gradient')
print('equal-scale timing identically cancels both gradients; coordinate inversion symmetry')
for ff,gg in ((F(1,2),F(1,2)),(F(1,4),F(1,4)),(F(1,2),F(1,4))):
    ds=[x for d in (F(3,2),F(2),F(5,2),F(3)) for x in (d,-d)]
    for ch in ((0,),(1,2),(3,),(1,2,3),(0,1,2,3)):
        NN=[];TT=[]
        for d in ds:
            NN.append(M.subs({f:ff,g:gg,D:d}).extract(ch,range(10)).row_join(S.Matrix([int(j==3) for j in ch])).row_join(G(ff,gg,d,F(5)).extract(ch,range(2))))
            TT.append(tidal(ff,gg,d,F(5)).extract(ch,range(3)))
        N=S.Matrix.vstack(*NN);T=S.Matrix.vstack(*TT);rn=N.rank();rt=N.row_join(T).rank()-rn
        print('f,g',ff,gg,'channels',ch,'rank nuisance+uniform gradient',rn,'tidal increment',rt,flush=True)
        if ff==gg and ch==(0,):assert rt==2
        if ff==gg and ch==(3,):assert rt==3

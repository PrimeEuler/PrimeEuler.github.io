"""Exact first-order stationary weak-vacuum tidal optical comparator, c=1.
g00=-(1+2 phi), gij=(1-2 phi)deltaij, phi=1/2 r^THr,
Hzz=-Hxx-Hyy, Hxz=Hyz=0. Fixed coordinate faces/planes, focus clock.
Only selected branches; fixed launch coordinates and direction.
"""
import sympy as S
from cone2812_mirror_response import M,f,g,D,P,Q,u,v,J,n,r,R,chi,eta
L=S.symbols('L',real=True)
basis=(S.Matrix([[1,0],[0,0]]),S.Matrix([[0,1],[1,0]]),S.Matrix([[0,0],[0,1]]))
fac=S.factor
def prop(o,k,l,H):
    """Along nominal segment, curvature angular kick, transverse shift, delay."""
    c0=fac(-2*(J*k).dot(H*o));c1=fac(-2*(J*k).dot(H*k))
    kick=fac(c0*l+c1*l*l/2)
    drift=fac(c0*l*l/2+c1*l**3/6)
    delay=fac(-(o.dot(H*o)*l+o.dot(H*k)*l*l+k.dot(H*k)*l**3/3))
    return kick,drift,delay
assert fac((J*v).dot(S.Matrix([D,1]))-1)==0
def column(H,ff=f,gg=g,dd=D,ll=L):
    sub={f:ff,g:gg,D:dd}
    pp=P.subs(sub,simultaneous=True);qq=Q.subs(sub,simultaneous=True)
    vv=v.subs(sub,simultaneous=True);rr=r.subs(sub,simultaneous=True);RR=R.subs(sub,simultaneous=True)
    l1=ll-pp[0];l2=rr+RR;l3=qq[0]+ll
    start=S.Matrix([ll,pp[1]])
    k1,s1,t1=prop(start,u,l1,H)
    py=-s1
    om=fac(-py/rr-k1)
    kf,sf,tf=prop(pp,vv,rr,H)
    miss=fac(py+rr*om+sf)
    k2,s2,t2=prop(pp,vv,l2,H)
    qy=fac(py+l2*om+s2)
    b=fac(qy/RR-om-k2)
    k3,s3,t3=prop(qq,u,l3,H)
    beta=fac(b+k3)
    dy=fac(qy-l3*b-s3)
    I=fac(dy+ll*beta)
    delay=fac(t1+t2+t3)
    return S.Matrix([miss,beta,I,delay])
def tidal(ff=f,gg=g,dd=D,ll=L):
    return S.Matrix.hstack(*(column(H,ff,gg,dd,ll) for H in basis))
if __name__=='__main__':
    # Since constrained shifts are tangent, geometric distance is stationary.
    assert fac((u-v).dot(S.Matrix([D,1])))==0
    print('exact fixed-face Fermat variation vanishes',flush=True)
    K=tidal(f,f)
    print('equal f=g=h:',flush=True)
    for i,nm in enumerate(('focus','angle','intercept','delay')):
        print(nm,[str(fac(e)) for e in K[i,:]],flush=True)
    # parity: mirror reflection y->-y, signed local focal normal also reverses
    for i,sgn in enumerate((-1,-1,-1,1)):
        for j in range(3):
            assert fac(K[i,j].subs(D,-D)-sgn*(-1 if j==1 else 1)*K[i,j])==0
    print('signed-height parity PASS',flush=True)
    # Exact closed timing formula.
    pp=f*(D**2-1);py=2*f*D
    want=S.Matrix([[-2*L**3/3-4*f*pp**2/3,-2*py*(L**2-pp**2+2*r*pp/3),-2*py**2*(L-pp+r/3)]])
    assert (K[3,:]-want).applyfunc(fac)==S.zeros(1,3)
    print('closed timing identity PASS',flush=True)

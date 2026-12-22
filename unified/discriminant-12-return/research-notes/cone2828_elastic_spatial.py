"""All first-order relay readouts for supported faces and cubic sag.
Focal screen held independently at central origin. Launch/output frame axis
follows material X tangent; output position relative to material fiducial.
"""
import sympy as S
from cone2826_elastic_disk import A,B,C,U,V,X,Y,x,wfree,xi2d,dd,bb,jj,Rd
from cone2821_proper_radial_support import proper,h,D,L,p,y,r,T0
from cone2812_mirror_response import M,f,g,J
from cone2816_tidal_relay import tidal
from cone2818_focal_tidal import G
from cone2827_elastic_timing import T
fac=S.factor
P=S.Matrix([p,y]);Q=-P;S0=S.Matrix([L,y]);E=-S0
u=S.Matrix([-1,0]);v=-P/r
tan=S.Matrix([D,1]);eta=2*D/(1+D**2)
def at(w,x0):return w.subs(dict(zip(x,x0)),simultaneous=True)
def flat_shape(w, mounts=True):
    # Arbitrary smooth 2D deformation: impact tangent and local frame changes.
    Jw=w.jacobian(x);dp=at(w,P);dq=at(w,Q)
    if mounts:
        ds=at(w,S0);de=at(w,E)
        alpha=at(Jw,S0)[1,0];ae=at(Jw,E)[1,0]
    else:ds=de=S.zeros(2,1);alpha=ae=S.S.Zero
    py=fac(ds[1]+(p-L)*alpha)
    dpd=at(Jw,P)*tan;dqd=at(Jw,Q)*tan
    pn=fac(dp[0]-D*dp[1]);qn=fac(dq[0]-D*dq[1])
    dp_hit=S.Matrix([D*py+pn,py])
    psi=fac(-(py-dp[1])/(2*r)+(D*dpd[1]-dpd[0])/(1+D**2))
    om=fac(2*psi-alpha)
    miss=fac((J*v).dot(dp_hit)+r*om)
    qy=fac(miss+r*om-eta*qn)
    psi2=fac((qy-dq[1])/(2*r)+(D*dqd[1]-dqd[0])/(1+D**2))
    beta=fac(2*psi2-om)
    out_y=fac(qy+(-L-Q[0])*beta-de[1])
    delay=fac((u-v).dot(dp-dq)+u.dot(de-ds))
    return S.Matrix([miss,beta-ae,out_y,delay]).applyfunc(fac)
# Controls: common rotation/translation of all material mounts (central
# screen stays fixed), external position, angle and delay all unchanged.
a0,b0,th=S.symbols('a0 b0 th',real=True)
F=flat_shape(S.Matrix([a0-th*Y,b0+th*X]))
assert F[1:,:].applyfunc(fac)==S.zeros(3,1)
# Check arbitrary linear deformation against G2812 for rigid mirrors fixed mounts.
flatM=M.subs(g,f)
N=flatM.copy();N[2,:]=N[2,:]-L*N[1,:]
controls=flat_shape(S.Matrix([a0-th*Y,b0+th*X]),False)
assert (controls-N*S.Matrix([a0,b0,th,0,a0,b0,th,0,0,0])).applyfunc(fac)==S.zeros(4,1)
print('general shape Jacobian rigid co-motion and G2812 controls PASS',flush=True)
K=tidal(h,h).row_join(G(h,h,D,L))
K[2,:]=K[2,:]-L*K[1,:]
curv=K*S.Matrix([A,B,C,U,V])
base=(curv+flat_shape(xi2d)).applyfunc(fac)
# proper clock correction to timing, not angle/position/focal channels
base[3]=proper
# Verify using endpoint-time transformation independently
assert S.simplify((curv+flat_shape(xi2d))[3]-proper+T0*(A*L**2+2*B*L*y+C*y*y)/2+T0*(U*L+V*y))==0
elastic=flat_shape(wfree)
assert S.simplify(base[3]+elastic[3]-T)==0
print('spatial model timing agrees with G2827',flush=True)
a1,a2,a3,a4=S.symbols('a1 a2 a3 a4',real=True)
shape=S.Matrix([a1*X**3+a2*X*Y**2+a3*X**2*Y,a4*X**3])
sag=flat_shape(shape,False).jacobian([a1,a2,a3,a4]).applyfunc(fac)
# Degree-linear in independent elasticity products.
K0=base.jacobian([A,B,C,U,V]).applyfunc(fac)
Ed=elastic.diff(dd).jacobian([A,B,C]).applyfunc(fac)
Et=elastic.diff(bb).jacobian([A,B,C]).applyfunc(fac)
Eg=elastic.diff(jj).jacobian([U,V]).applyfunc(fac)
assert Ed[:,0]==-Ed[:,2] and Et[:,0]==Et[:,2] and Et[:,1]==S.zeros(4,1)
En=Ed.extract(range(4),[0,1]).row_join(Et[:,0]).row_join(Eg)
# unknown gradient and common clock bias; ten flat alignment variables.
clock=S.Matrix([0,0,0,1])
N0=N.row_join(clock)
def mats(ds,channels,kind,ff=S.Rational(1,2),ll=5,RR=8):
    na=[];ta=[]
    # known material: lambda/mu=1, m/mu=10 gives d=5/8,b=5/24,j=5/4
    kknown=K0.copy()
    kknown[:,:3]=kknown[:,:3]+S.Rational(5,8)*Ed+S.Rational(5,24)*Et
    kknown[:,3:]=kknown[:,3:]+S.Rational(5,4)*Eg
    for di in ds:
        sub={h:ff,L:ll,Rd:RR,D:di}
        if kind=='known':
            NN=N0.row_join(kknown[:,3:]);TT=kknown[:,:3]
        else:
            NN=N0.row_join(K0[:,3:])
            if 'elastic' in kind:NN=NN.row_join(En)
            if 'sag' in kind:NN=NN.row_join(sag)
            TT=K0[:,:3]
        na.append(NN.subs(sub).extract(channels,range(NN.cols)))
        ta.append(TT.subs(sub).extract(channels,range(3)))
    return S.Matrix.vstack(*na),S.Matrix.vstack(*ta)
if __name__=='__main__':
    ds=[x for d in (S.Rational(3,2),S.Rational(2),S.Rational(5,2),S.Rational(3),S.Rational(7,2)) for x in (d,-d)]
    # R=8 > all launch/reflector radii (for h=1/2 and L=5, D=3.5, r=6.625 but P_x=5.625>L invalid)
    # Use four heights first, all admissible L>|p| and disk interior.
    ds=ds[:8]
    for kind in ('known','elastic','sag','elastic+sag'):
        for channels in ((0,),(1,2),(3,),(0,3),(1,2,3),(0,1,2,3)):
            Nn,Tn=mats(ds,channels,kind)
            rn=Nn.rank();inc=Nn.row_join(Tn).rank()-rn
            print(kind,channels,'nuisance rank',rn,'tidal increment',inc,flush=True)
            if inc<3 and channels==(0,1,2,3):
                # report which curvature combination invisible in nuisance quotient
                Q=Nn.T.nullspace()
                left=S.Matrix.hstack(*Q).T if Q else S.zeros(0,Nn.rows)
                print('unobservable curvature vectors',[list(z) for z in (left*Tn).nullspace()],flush=True)

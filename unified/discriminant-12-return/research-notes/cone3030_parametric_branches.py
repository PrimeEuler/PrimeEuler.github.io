"""Uniform local IFT via fixed-point contraction with frequency as a parameter.
Use a fixed dyadic congruence to test Schur tangent Hessian, not raw determinants."""
import cone3025_quad_crossing as C
from cone2988_stationary_krawczyk import I,S,matmul,mv
from fractions import Fraction as F
import mpmath as mp
import ast,re
from pathlib import Path
mp.mp.dps=65
txt=Path('cone3025_quad_crossing_results.txt').read_text()
cen=ast.literal_eval(re.search(r'center integer numerators / 2\^160 (\[.*\])',txt)[1])
joint_err=ast.literal_eval(re.search(r'exact root error numerators / 2\^160 (\[.*\])',txt)[1])
def midpoint(A):return mp.matrix([[x.mid() for x in r] for r in A])
def point(f):return I.raw(int(mp.nint(f*S)))
def tr(A):return list(map(list,zip(*A)))
def rho(A):return max(sum(F(x.absup(),S) for x in r) for r in A)
def cong(A):
    # eigensolver only proposes congruence; exact row sums of I-P^T H P prove PD
    m=midpoint(A);m=(m+m.T)/2
    d,Q=mp.eigsy(m)
    if min(d)<=0:return False,F(100)
    P=[[point(Q[i,j]/mp.sqrt(d[j])) for j in range(len(A))] for i in range(len(A))]
    B=matmul(tr(P),matmul(A,P))
    r=rho([[I(int(i==j))-z for j,z in enumerate(row)] for i,row in enumerate(B)])
    return r<1,r
def evalb(q,omega,face):
    n=len(q)-1;coords=q[:n]
    a=coords+[I(1),omega] if face else coords+[omega]
    F0,J,H,normal,slope,tail=C.branch(a,q[-1],list(range(n)))
    return F0,[r[:n]+[r[5]] for r in J],[r[4] for r in J],H,normal,slope
def test(face):
    idx=([0,1,2,7] if face else [3,4,5,6,7]);x=[cen[i] for i in idx];w=cen[8]
    C.EXEC='./cone3024_quad_interval'
    F0,J,Jw,H,normal,slope=evalb([I.raw(a) for a in x],I.raw(w),face)
    R0=mp.inverse(midpoint(J));R=[[point(R0[i,j]) for j in range(len(x))] for i in range(len(x))]
    v=mv(R,Jw);delta=mv(R,F0)
    print('face',face,'coordinate frequency derivative',*[-float(a.mid()) for a in v],flush=True)
    # choose radii according to frequency sensitivity, not arbitrary isotropic scaling.
    for bits in (32,36,40,44,48,52):
        wr=S>>bits
        rad=[max(S>>60, int(F(4)*max(z.absup(),S//1000)*wr/S)) for z in v]
        # incorporate center error into each radius (negligible in successful trials)
        rad=[max(r,4*d.absup()) for r,d in zip(rad,delta)]
        q=[I.raw(a-r,a+r) for a,r in zip(x,rad)]
        try:
            C.EXEC='./cone3022_retarded_interval'
            _,Jb,Jwb,Hb,nb,sb=evalb(q,I.raw(w-wr,w+wr),face)
            M=matmul(R,Jb);E=[[I(int(i==j))-z for j,z in enumerate(row)] for i,row in enumerate(M)]
            con=max(sum(F(E[i][j].absup()*rad[j],S*rad[i]) for j in range(len(x))) for i in range(len(x)))
            # mean value along omega at fixed coordinate center; R Jw inclusion on full box
            vv=mv(R,Jwb);disp=max(F(d.absup()*S+z.absup()*wr,S*r) for d,z,r in zip(delta,vv,rad))
            pd,pe=cong(Hb)
            ok=con+disp<1 and pd and (not face or nb.b<0)
            print('face',face,'frequency radius bits',bits,'coord radius',*[float(F(r,S)) for r in rad],'con',float(con),'disp',float(disp),'congruence residual',float(pe),'face normal',nb.show(),'slope',sb.show(),'pass',ok,flush=True)
            if ok:
                assert wr>joint_err[8] and all(r>joint_err[i] for r,i in zip(rad,idx))
                return bits,rad,sb
        except AssertionError:print('face',face,'bits',bits,'corner/inversion fail',flush=True)
    raise RuntimeError('no certified branch')
if __name__=='__main__':
    a=test(True);b=test(False);bits=max(a[0],b[0]);diff=a[2]-b[2];assert diff.a>0
    print('common frequency halfwidth',float(F(1,2**bits)),'slope difference',diff.show(),'>0; both local branches unique in their boxes throughout slab',flush=True)

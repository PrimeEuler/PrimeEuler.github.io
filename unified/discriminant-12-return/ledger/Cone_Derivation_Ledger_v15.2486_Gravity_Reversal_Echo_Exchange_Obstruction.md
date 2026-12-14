# Gravity v15.2486 — Reversal echo and isotropic restoring-force obstruction (2563–2566)

Initial/prewrite HEAD 757c518900b480679c8e99c11e82467e443f4454 (Audit Round 780 v15.2485, verified v15.2483/84). Additive only. Independent Audit pending. Parents v15.2484, v14.863 exchange lock, v15.873 12b3a614b15774dcb05c6b5e247550d792b7e9cc parametric work, v15.1131 97a3831447be32dc9198fcee775ffdf45d7bc042 calibrated torsional Ramsey comparator. No new Sandbox execution, no other lane modifications.

## 2563 [D/C] Reversed traversal
For cap w, signed direction s=+/-1, n_w^s(t)=R_z(s omega t)n_w(0), Tcycle=2pi/omega, exact prescribed-path generator b_w^s=s omega(z-c_w n_w^s)+lambda_w^s(t)n_w^s. From v15.2484 the continuous cycle rotation representative Theta_w^s=s H_w+Lambda_w^s, H_w=2pi(1-c_w), Lambda_w^s=integral lambda_w^s dt. U_w^s=exp[-i Theta_w^s n_w(0).sigma/2]. S=exp(i pi sigma_y/4) maps base acceleration normal to reaction. W_s=S^dag U_R^s S (U_A^s)^dag=rotation about n_A(0) by s delta_cap+DeltaLambda_s. W_+ W_-^dag is rotation by 2 delta_cap+DeltaLambda_+-DeltaLambda_-. Thus the half-difference recovers delta_cap if the relative accumulated longitudinal phase is reversal-even; no need for equality of the branches themselves. This is a deliberately specified protocol, not automatic time reversal of all fields. Reversing the entire common-axis Larmor field instead gives lambda_w^s=s omega c_w, each full U=-I and W_s=I, echo null even when delta_cap nonzero. Reversal-odd drive contaminates the result; if lambda_w^s=even_w(t)+s odd_w(t), inferred half-angle is delta_cap+integral(odd_R-odd_A)dt.

## 2564 [D/C/N] Exact pulse echo and measurable rotation
At phi=0 both cap normals lie in x-z plane. Ideal instantaneous pi pulse P=exp(-i pi sigma_y/2) flips either normal. Then E_w=P^dag U_w^- P U_w^+=rotation by Theta_w^+-Theta_w^- about n_w(0). The relative E_R/E_A under S is identical to W_+W_-^dag. If longitudinal drive is reversal-even the relative rotation is 2 delta_cap. A transverse initialized Bloch vector measured in two calibrated quadratures yields cos(2 delta_cap), sin(2 delta_cap); extracting delta_cap requires branch/phase unwrapping (mod pi from these quadratures alone), e.g. continuous sweep from unity. Finite pulses, noise, actual clock and cap-to-seat mapping not modeled. At terminal u=n,v=1: n=2 delta=86.0926722257deg, cos=-.9907130937, sin=.135968989; n=5 delta=181.6641499361deg, cos=.9983132625, sin=.05805712685. The echo is a doubled rotation, not directly the previous conditional quadrupole Q_cap. To measure Q_cap one still requires appropriate seat mapping and single-cycle twist. No phase inferred from cosine alone.

## 2565 [D/C] Common field plus isotropic exchange cannot rescue the cap phase
Recover v14.863 H_ex=-g J_A dot J_R (orientation and exchange postulated), and v15.873 parametric work dE/dt=kdot x²/2 (no Casimir or force-extremum phase selection); v15.1131 magnetic gradient Ramsey has externally supplied differential field/clock. Test the classical unit-spin version of the isotropic exchange, with equal exchange angular-frequency coefficient g(t), shared arbitrary external b(t): dot n_A=(b-g n_R) cross n_A, dot n_R=(b-g n_A) cross n_R. Sign of g can be either; absorb spin length into g. Prescribe exactly both cap-normal trajectories dot n_i=s omega z cross n_i; n_A perpendicular n_R. Then b-s omega z must equal g n_R+a n_A and g n_A+r n_R. Orthogonality uniquely gives a=r=g, so b=s omega z+g(n_A+n_R). Effective fields reduce to s omega z+g n_i, longitudinal lambda_i=s omega c_i+g. The exchange longitudinal contribution is common; relative difference is s omega(c_R-c_A). Its integral cancels the relative cap geometric phase for either traversal. Hence shared arbitrary field plus equal isotropic exchange, within this prescribed classical trajectory and equal-length model, cannot select the desired relative phase. The common field needed for nonzero g is itself time-dependent; a fixed axial common field cannot keep both prescribed paths unless g=0. Exchange energy is constant for the prescribed orthogonal normals. Separate quantum negative: H=b(t) dot (J_A+J_R)+g(t) J_A dot J_R preserves the spin-half singlet ray (total spin zero, exchange eigenvalue -3/4), hence no mean spin-2 coherence from that initial state. This quantum statement is not the classical independent-normal trajectory model. Neither closes the possibility of differential or anisotropic dynamics from a separately derived action.

## 2566 [D/C] Minimum-control comparator, not energy derivation
For prescribed direction speed, |b|²=|dot n|²+lambda². Hence horizontal lambda=0 uniquely minimizes pointwise squared angular-frequency norm of each effective drive. On the paired caps, sum horizontal |b|²=omega²[(1-c_A²)+(1-c_R²)]=omega², versus 2omega² for ordinary common-axis precession. Thus the pair admits an exact one-half ratio in this declared quadratic control cost; no physical work/energy or gravitational half/quarter coupling follows, unless a physical action independently selects this cost and allowed controls. v15.873 already warns that restoring-force extrema do not determine parametric work or phase. Next gate: seek independently archived anisotropic/differential action or local frame constraint selecting reversal-even longitudinal drive; if absent, retain the selector obstruction and treat echo as a conventional test design. Arithmetic connection and Sandbox request unchanged. No physical cap-to-seat map, new G or absolute shtuka claimed.

[N] Executed /mnt/data/cone2563.py using OPENBLAS_NUM_THREADS=1 python. SHA256 8b7875dfd01275775ca215f9fd940703cefac7c18c95bfb041b685258b36dac3. 128 independent DOP853 integrations (8 factor pairs, 4 protocols, 2 directions, 2 branches); max elementwise propagator error 1.875068038671547e-12, relative echo error 2.016264827154366e-12, ideal pulse echo error 2.0138687782928714e-12. Protocols include common-axis reversal-odd longitudinal components plus a zero-mean time-dependent drive (so per-cycle propagator still exactly -I in that control); exact common-field/exchange identities and quantum singlet null passed. No numerical claim for experimental apparatus.
Reproducer (executed bytes):
```python
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import expm
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]],complex); sz=np.diag([1.,-1.]).astype(complex)
I=np.eye(2,dtype=complex); pa=np.array([sx,sy,sz]); z=np.array([0.,0.,1.]); tau=2*np.pi
mat=lambda a:np.einsum('i,ijk->jk',a,pa)
rot=lambda a,x:expm(-.5j*x*mat(a))
S=expm(1j*np.pi*sy/4)
# reverse path with even or odd longitudinal control; time units omega=1.
def evolve(c,h,sg,base,odd):
    def direction(t):return np.array([h*np.cos(sg*t),h*np.sin(sg*t),c])
    def rhs(t,y):
        n=direction(t); lam=base+.17*np.cos(t)+sg*odd
        b=sg*(z-c*n)+lam*n
        return (-.5j*mat(b)@y.reshape(2,2)).ravel()
    U=solve_ivp(rhs,[0,tau],I.ravel(),method='DOP853',rtol=2e-12,atol=2e-14).y[:,-1].reshape(2,2)
    n=direction(0); H=tau*(1-c); Lam=tau*(base+sg*odd)
    return U,rot(n,sg*H+Lam)
err=echoerr=relerr=0.; count=0
for u,v in [(1,1),(2,1),(5,1),(12,1),(1,5),(3,7),(20,2),(0.5,4)]:
    ca=np.sqrt(u/(u+v)); cr=np.sqrt(v/(u+v)); na=np.array([cr,0,ca]); nr=np.array([-ca,0,cr]); H=tau*(ca-cr)
    for ba,br,oa,orr in [(0,0,0,0),(.3,1.1,0,0),(-.4,.7,.2,-.1),(0,0,ca,cr)]:
        A={}; R={}
        for sign in [1,-1]:
            A[sign],Ac=evolve(ca,cr,sign,ba,oa); R[sign],Rc=evolve(cr,-ca,sign,br,orr)
            err=max(err,np.max(abs(A[sign]-Ac)),np.max(abs(R[sign]-Rc))); count+=2
        W={sg:S.conj().T@R[sg]@S@A[sg].conj().T for sg in [1,-1]}
        E=W[1]@W[-1].conj().T
        target=rot(na,2*(H+tau*(orr-oa)))
        relerr=max(relerr,np.max(abs(E-target)))
        # physical echo: pi pulse about y swaps normal eigenstates on both branches
        P=rot(np.array([0.,1.,0.]),np.pi)
        EA=P.conj().T@A[-1]@P@A[1]; ER=P.conj().T@R[-1]@P@R[1]
        echoerr=max(echoerr,np.max(abs(S.conj().T@ER@S@EA.conj().T-target)))
assert max(err,echoerr,relerr)<1e-10
print('ODE integrations',count,'max propagator error',err,'relative echo error',relerr,'pulse echo error',echoerr)
# phase bias and near-unity slope; compare exact signed cap angle to asymptotics
for n in [1,2,3,4,5,8,12,25,100]:
    ca=np.sqrt(n/(n+1)); cr=1/np.sqrt(n+1); d=tau*(ca-cr)
    # a Ramsey transverse vector yields cos(2*d), sin(2*d) in the doubled echo
    print('shell',n,'relative deg',np.degrees(d),'echo cos',np.cos(2*d),'echo sin',np.sin(2*d))
import sympy as s
# common classical field plus equal exchange: exact moving orthogonal normal frame
c,d,g,w,la,lr=s.symbols('c d g w la lr',real=True)
na=s.Matrix([d,0,c]); nr=s.Matrix([-c,0,d]); zz=s.Matrix([0,0,1]); ey=s.Matrix([0,1,0])
# For c²+d²=1, na,nr form an orthonormal pair. Effective fields w*z+g*na and w*z+g*nr follow the prescribed trajectories.
b=w*zz+g*(na+nr)
assert s.simplify((b-g*nr).cross(na)-w*zz.cross(na))==s.zeros(3,1)
assert s.simplify((b-g*na).cross(nr)-w*zz.cross(nr))==s.zeros(3,1)
assert s.expand((b-g*nr).dot(na)-(w*c+g*(c*c+d*d)))==0
assert s.expand((b-g*na).dot(nr)-(w*d+g*(c*c+d*d)))==0
# On orthogonal pair, exchange-induced relative phase cancels; longitudinal difference w*(d-c).
assert s.simplify((b-g*na).dot(nr)-(b-g*nr).dot(na)-w*(d-c))==0
# Quantum comparator: isotropic exchange and common field leave singlet a ray.
I2=s.eye(2); p=[s.Matrix([[0,1],[1,0]])/2,s.Matrix([[0,-s.I],[s.I,0]])/2,s.diag(1,-1)/2]
JA=[s.kronecker_product(a,I2) for a in p]; JB=[s.kronecker_product(I2,a) for a in p]; L=[a+b for a,b in zip(JA,JB)]
X=sum((a*b for a,b in zip(JA,JB)),s.zeros(4)); sing=s.Matrix([0,1,-1,0])/s.sqrt(2)
assert X*sing==-s.Rational(3,4)*sing
assert all(a*sing==s.zeros(4,1) for a in L)
print('common-field/exchange compatibility and quantum singlet null passed')
```

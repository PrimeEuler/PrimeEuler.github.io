# Gravity v15.2516 — Accelerated-reference FW first variation and Sandbox flux-channel diagnosis (2595–2598)

Initial/prewrite HEAD b3ddd6a4543f767e985c110ff21ed493cb6231e1 (Audit liveness v15.2515). Additive only; no certified source, Suzuki or far-tail edits. Sandbox v15.2500 82104921ac170bb820b45896bf53e498fe74097a returned full K4 metric FW/optical calculations; amendment ce3d2f7; Audit Round 785 89826159469a2c4f19cfc3ed00f25a1354e60460 verified control hashes and summary data, not expensive field/snapshot rerun. Parent v15.2494/2495 geodesic-center tomography and v15.2498 full synthetic optical comparator. Prioritize observed flux failure over planned first-gradient optical controls. Independent Audit of new gates pending.

## 2595 [D] Covariant first variation about an accelerated central worldline
Let gamma(tau) be any smooth timelike central curve parametrized by proper time, tangent u, acceleration a=D_u u. Choose parallel Fermi-Walker orthonormal spatial triad S_i along gamma, D_u S_i=u(a dot S_i). Consider smooth family of nearby curves x(tau,epsilon), common endpoints and tangents with base gamma. T=partial_tau x (not necessarily unit away from base), xi=partial_epsilon x, [T,xi]=0, U=T/N, N=sqrt(-T.T). At base N=1. w=D_xi U=P D_u xi, P=I+u tensor u_flat. Each family spin vector is FW transported, D_T S=N U (a_family dot S), initially same frame. At base the spatial part of D_xi(D_T S) is w(a dot S). With convention [D_T,D_xi]S=R(T,xi)S, spatial projection of D_u D_xi S is w(a dot S)+P R(u,xi) S. Since D_xi S=spatial variation +u(w dot S), differentiating the time component contributes a(w dot S) to the spatial projection. Hence the skew matrix of the spatial frame variation obeys in the central FW triad
d(delta W)/d tau = [R^i_j0k xi_perp^k] + w a^T - a w^T.
If xi has tangential component f u, its contribution to w is f a and drops from the skew term, and R(u,fu)=0. With xi_perp components xi^k, the remaining w is ordinary derivative of those components in the FW triad. This proves the axial rotation-vector identity, same orientation as v15.2494:
delta dot Theta_i = M_ik xi^k + (a cross dot xi)_i,
M_ik=-epsilon_iab R_ab0k/2 = B_ki+epsilon_ikj Ric_0j/2,
where all curvature components are in the CENTRAL OBSERVER'S rest frame (not necessarily slice-normal).
For common endpoints xi=0, integrate by parts:
delta Theta = int [M xi + xi cross j] d tau,
j=P D_u a (spatial proper jerk, components da^i/dtau in FW triad).
Apply to relative plus-minus path separation (no extra factor two if xi denotes the actual first-order signed separation). At leading order in signed excursion parameter, common endpoint frame rotations cancel in relative operator expressed in initial central FW triad. This is an exact first-variation identity along an arbitrary accelerated center, not an exact finite-separation formula. Central curve must be timelike, smooth; endpoint tangents matched; physical separation components and proper time used. For straight fixed axes in central FW triad and common normalized time weight, apparent mixed-curvature response M_app=M+epsilon_ikj j_j (weighted along central curve). Thus symmetric magnetic channel is unchanged by this particular jerk contribution, while Ric0_app=Ric0+2j. Unknown jerk is exactly degenerate with momentum flux in this first variation; no number of additional separation directions alone breaks that degeneracy. Geodesic center j=a=0 gives v15.2494; constant FW-frame acceleration also j=0. No assumption that all global chart contamination is pure jerk, or that symmetric channel is protected under arbitrary changing axes/normalizations/observer boosts.

## 2596 [N/C] Flat accelerated-chart control
Exact flat spacetime metric in FW coordinates about arbitrary nonrotating accelerated curve, g00=-(1+a(t).x)^2, g0i=0,gij=delta_ij, valid locally where lapse N>0. a(t)=a0+j t with a0=(.12,-.08,.05), j=(-.03,.20,.15); t central proper time. Prescribe mirrored straight excursions of v15.2495, peak coordinate beta=.08,.04,.02,.01, D=.04,.12, three axes, and constant acceleration control j=0. Integrate full Christoffel FW coordinate equations, not first-variation formula. 96 actual integrations; all timelike, endpoint rest-frame Gram and time component checks passed. Target normalized matrix columns e_k cross j (curvature identically zero). At D=.12, beta=.08/.04/.02/.01 Frobenius errors .0007625891724725039,.00019009719140660047,.00004749006391244732,.000011870378707232398; symmetric leakage at beta=.01 2.055011987378243e-10. Two-speed Richardson .02/.01 error 2.849694508215405e-9 (D=.04 2.849633414410968e-9). Constant-acceleration control max normalized matrix norm 1.016512144460882e-12 across tested grid. This is numerical evidence for the derived jerk effect and its distinction from constant acceleration, not universal finite-speed null theorem. No physical curvature or new coupling in this control.

## 2597 [N/C] Independent summary reanalysis and quantitative falsifiable targets
Read committed payload summaries/summary_straight.json at v15.2500 (actual directory sandbox_k4_fw_tomography_v15_2500), weighted_M_a0.1_N24 and offcenter_ladder.decomposition (speed Richardson .04/.02). Reproduce B relative Frobenius error .02179799203408147; flux vector difference norm .10029090369901815. Measured apparent flux (-.004220672590296816,.0802082656196462,.056655896601161014); extracted weighted slice-normal flux (-.001876704585664335,.0009941631158218768,-.004808704131883713). If all residual were jerk in same physical normalization/frame, required weighted jerk is half difference = approximately (-.00117198400231624,.03960705125191216,.03073230036652236). This is a diagnostic target inferred from difference, NOT an independent jerk extraction or proof explanation holds in frozen field. Central coordinate-rest curve in Sandbox is not prescribed geodesic and may differ from slice-normal observer. Need independently compute acceleration and jerk along it, rotate curvature and separations into central FW tetrad, use full matrix of weighted separations, actual proper clocks. Raw summary uses initial spatial metric sqrt in area_vec_straight (scripts/analysis_straight.py) and simple sin²(s) averaging of slice-normal curvature rather than instantaneous physical length and proper time. In analytic coasting background a proportional t with s=ln(t/ti)/ln(tf/ti), replacing initial spatial scale by instantaneous a gives area correction ratio rho=[int sin²(pi s) exp(2 L s) ds]/[int sin²(pi s) exp(L s) ds]=1.0194932153321452, L=ln(1.06/1.02). As a deliberately approximate check, applying this scalar to weighted extracted B reduces relative norm discrepancy from .02179799203408147 to .002322810703096651 (absolute unscaled .00018124083985468525). Not a full correction: actual field metric, central boost, triad rotation, temporal curvature dependence and time weighting differ; rho not fitted but derived in background approximation only. Do not promote to corrected field result or independent curvature certification. No raw full-field replay by Gravity. The straight-path B channel remains encouraging matched N24 evidence, not continuum.

## 2598 [O] Targeted Sandbox follow-up (additive handoff)
Before expensive new Fermi chart construction, reuse existing central coordinate-rest trajectory at offcenter event CENTER+(0.7,-0.5,0.3), N24 A=.1, ti=1.02,tf=1.06. Independently integrate central FW tetrad starting with actual canonical endpoint rest tetrad (not slice normal), compute U,A and j=P nabla_U A along it from analytic metric first/second derivatives or converged centered finite differences of FW acceleration components. Compare against diagnostic jerk target from 2597 only after accounting for all frame/area/time differences. For each existing global coordinate straight path family obtain first variation separation as derivative in beta; project into rest triad at same reference time (tangential shift drops as proved), use actual central proper time and three physical separation vectors. Predict unnormalized rotation vector per axis directly by quadrature int (M xi+xi cross j) d tau with M from Route A Riemann in boosted central FW tetrad. No scalar area normalization necessary for this comparison, retain full separation matrix and signed rotation vectors. Compare to measured raw beta-odd SO3 logs and beta Richardson; use A=0 control, time step and derivative refinement; distinguish field-vs-background residual from field transport. Report curvature-only, jerk-only and sum separately, with no fitted jerk. Test whether remaining symmetric discrepancy comes from actual separation/time/observer conversion, not background scalar alone. Then run genuinely central geodesic version with small straight Fermi excursions (or variational Jacobi map at first order) and compare actual FW to optical odd curvature in same physical frame; no jerk for geodesic, assess Ricci channel without acceleration aliasing. Full optical gradients/centered-ray follow-up remains separate; ordinary circular loops already negative at tested speeds. Prior radar convergence request also remains open. This entry is handoff request only, not claim new Sandbox execution. No G-free new gravitational law, physical cap phase or absolute shtuka claimed.

[N] Executed OPENBLAS_NUM_THREADS=1 python /mnt/data/cone2595.py, SHA256 f0ebb36cdc214f1ed73af5cfa2c35ddbd9347c9173d4e2c5c9867f90e0dd4265. Exact source:
```python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.spatial.transform import Rotation
from hashlib import sha256
from pathlib import Path
# Flat accelerated Fermi coordinates; central proper time t, arbitrary a(t).
eta=np.diag([-1.,1.,1.,1.]); I=np.eye(3); init=np.eye(4)[:,1:]
# a(t)=a0+j*t; jerk in central FW frame.
a0=np.array([.12,-.08,.05]); j=np.array([-.03,.20,.15])
def frame(beta,D,k,sign,jerk):
    e=sign*I[k]
    def rhs(s,Y):
        t=D*s; a=a0+jerk*t
        x=beta*D/np.pi*np.sin(np.pi*s)**2*e
        v=beta*np.sin(2*np.pi*s)*e; acc=2*np.pi*beta/D*np.cos(2*np.pi*s)*e
        N=1+a@x; Nt=jerk@x
        g=eta.copy();g[0,0]=-N*N
        G=np.zeros((4,4,4));G[0,0,0]=Nt/N;G[0,0,1:]=G[0,1:,0]=a/N;G[1:,0,0]=N*a
        V=np.r_[1.,v]; dV=np.r_[0.,acc]
        norm=N*N-v@v; assert norm>0
        gam=norm**-.5; dg=-(N*(Nt+a@v)-v@acc)*gam**3
        U=gam*V; dU=dg*V+gam*dV; C=np.einsum('abc,b->ac',G,V); A=dU+C@U
        F=np.outer(U,A@g)-np.outer(A,U@g)-C
        return (D*F@Y.reshape(4,3)).ravel()
    sol=solve_ivp(rhs,[0,1],init.ravel(),rtol=2e-12,atol=2e-14,method='DOP853'); assert sol.success
    W=sol.y[:,-1].reshape(4,3); assert np.max(abs(W.T@eta@W-I))<1e-9 and np.max(abs(W[0]))<1e-9
    return W[1:]
T=np.column_stack([np.cross(e,j) for e in I]); count=0; records={}; nullmax=0.
for D in [.04,.12]:
    for beta in [.08,.04,.02,.01]:
        for label,jerk in [('jerk',j),('constant',np.zeros(3))]:
            cols=[]
            for k in range(3):
                a=frame(beta,D,k,1,jerk); b=frame(beta,D,k,-1,jerk); count+=2
                cols.append(Rotation.from_matrix(b.T@a).as_rotvec()/(beta*D**2/np.pi))
            M=np.column_stack(cols); target=T if label=='jerk' else np.zeros((3,3)); err=np.linalg.norm(M-target)
            if label=='constant':nullmax=max(nullmax,err)
            else:records[D,beta]=M
            print(D,beta,label,'err',err,'sym',np.linalg.norm((M+M.T)/2))
    rich=(4*records[D,.01]-records[D,.02])/3
    print('Richardson',D,np.linalg.norm(rich-T))
assert np.linalg.norm((4*records[.12,.01]-records[.12,.02])/3-T)<1e-6
print('FW solves',count,'constant acceleration finite speed max',nullmax)
# Direct replay of committed Sandbox summary, no trajectory rerun.
Bw=np.array([[-.0019600402083140424,-.004508195324080616,.0019455747559153518],[-.004508195324080616,.001968702053456057,.0025686778889399357],[.0019455747559153518,.0025686778889399357,-.000008661845142014557]])
Bm=np.array([[-.0020042484352651518,-.004606707833682552,.001987819169173878],[-.004606707833682552,.0020121849200044483,.002623557828039316],[.001987819169173878,.002623557828039316,-.000007718665707799405]])
fm=np.array([-.004220672590296816,.0802082656196462,.056655896601161014]); fw=np.array([-.001876704585664335,.0009941631158218768,-.004808704131883713])
print('B relative error',np.linalg.norm(Bm-Bw)/np.linalg.norm(Bw),'flux error',np.linalg.norm(fm-fw),'jerk target',(fm-fw)/2)
L=np.log(1.06/1.02); w=lambda s:np.sin(np.pi*s)**2
rho=quad(lambda s:w(s)*np.exp(2*L*s),0,1)[0]/quad(lambda s:w(s)*np.exp(L*s),0,1)[0]
print('background area ratio',rho,'scaled B error',np.linalg.norm(Bm-rho*Bw)/np.linalg.norm(Bw),'unscaled',np.linalg.norm(Bm-Bw))
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
```

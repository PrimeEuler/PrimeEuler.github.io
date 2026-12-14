# Gravity v15.2493 — Timelike paired Fermi–Walker transport and homogeneous FLRW cancellation (2575–2578)

Initial/prewrite HEAD 1cd9a92b61e166b8f0e76e038192220900bacd13 (v15.2492; Audit of that entry still pending). Additive only. Parents v15.2492, v15.2483/84, v15.2441 physical radar, v15.2434 disk evaluator. No changes to Suzuki/far-tail or frozen source. Independent audit requested. No physical spin-state coupling or cap-to-worldline identification assumed.

## 2575 [D/C] Matched timelike comparator
In spatially flat FLRW ds²=-dt²+a(t)² dx², c=1, use chi=int dt/a. For archived coasting a=t/sqrt3, chi-chi0=sqrt3 ln(t/t0). Set s=(chi-chi0)/Delta chi in [0,1], theta=2pi(3s²-2s³), x=r sin theta, y=sign*r(1-cos theta), z=0 relative to common initial point. Both paths return to same event with same zero peculiar velocity. v=a dx/dt=dx/dchi, speed v=4 beta s(1-s), beta=3pi r/Delta chi <1. Both proper clocks equal exactly by reflection and isotropy. These are prescribed accelerated paths, not freely falling geodesics nor derived cap meridians. Flat comparator uses same peculiar velocity history as function of s, constant scale factor, uniform coordinate time with same total duration t_f-t0. It gives closed mirrored paths and equal clocks within its own pair. Proper clocks need not equal between curved and flat experiments (sample alpha=.08 beta=.6: .074640425704248 vs .07463907871370731); physical path dimensions need not be equal between metrics. The matching criterion is the velocity curve, not simultaneous matching of all lengths and times.

## 2576 [D] Exact homogeneous cancellation for any velocity history
In global comoving Cartesian orthonormal tetrad, connection along worldline per unit cosmic time is C=H K(v), where K(v) is boost generator with symmetric time-space entries v_i. Canonical rotationless boost B(v) sends (1,0,0,0) to U=gamma(1,v). It commutes with K(v). For Fermi–Walker transport of spatial rest-frame vectors S, dS/dt+C S=(U A^T g-A U^T g)S, A=dU/dt+C U (proper acceleration times d tau/dt), g=diag(-1,1,1,1). With S=B(v)(0,W), FW RHS in instantaneous rest frame has vanishing spatial-spatial block. Therefore dW/dt=-[B^-1 dB/dt+B^-1 C B]_sp W=-[B^-1 dB/dt]_sp W. The homogeneous connection contributes only a boost, removed from the FW rest-frame rotation. Thus *any* prescribed peculiar velocity history in spatially flat FLRW produces exactly the Minkowski Thomas-Wigner rest-frame rotation for the same velocity history, including nonplanar curves where rotations must be path-ordered. No claim about generic spacetime, spatially curved FLRW, path matching by physical distance, or geodesic parallel transport along spacelike paths. For planar velocity azimuth sign*theta, rest-frame angle Theta_sign=-sign int(gamma-1)dtheta, both endpoints at rest in common tetrad. Relative rotation R_minus^T R_plus angle -2 int(gamma-1)dtheta. The earlier spacelike circle holonomy v15.2492 is a different observable; no contradiction. This cancellation holds for any a(t)>0 in this tetrad, not just coasting.

## 2577 [N/C] Independent full tetrad integrations
Actual local execution OPENBLAS_NUM_THREADS=1 python /mnt/data/cone2575.py. 40 FLRW and 10 flat full 4x3 transported spatial-frame ODE solves, beta=.05,.2,.4,.6,.8; alpha=ln(tf/t0)=.01,.08,.3,1; both signs. Integrate full FW tetrad equation (not simplified scalar angle), compare analytic scalar quadrature and matched flat transport. Maximum entrywise analytic error 4.628408767359815e-12, matched-flat difference 1.30069566228741e-14, final frame Gram error 4.061195824078823e-12, endpoint temporal component 9.2805624296588e-13. Relative rotation compared to analytic matrix at each grid. Unwrapped magnitude of relative rotation in degrees: beta=.05 .6180796036798428; .2 10.120758558452167; .4 43.83039036459447; .6 115.27745286002408; .8 278.07830425348067. All this is ordinary kinematic Thomas rotation. No independent factor-shell phase selected. The spatial proper accelerations of the curved and flat paths need not match, and these values are not gravitational spin predictions. Independent audit pending. Script SHA256 63e63539c9a4bbf88d7579488ba3e46e66632f8194e4367da001ddcb8dadb417.

## 2578 [D/O] Inhomogeneous metric discriminator and Sandbox request
For general chosen orthonormal tetrad e, connection along prescribed worldline C_s is e-projected Levi-Civita connection contracted with dx/ds; exact FW rest-frame rotation generator is -[B^-1 dB/ds+B^-1 C_s B]_sp. In homogeneous Cartesian FLRW the second term vanishes, but in the frozen inhomogeneous metric it need not. Neither term separately gauge-invariant under arbitrary tetrad rotations; the physically defined full relative SO(3) transport between common initial and final rest frames is primary. Matched flat-velocity subtraction is a declared comparator in a fixed smoothly defined reference tetrad; do not interpret connection term alone as new observable. Noncommuting terms require full path ordering, not scalar angle subtraction.

SANDBOX request: use v15.2434 disk-backed arbitrary-event metric evaluator and frozen v15.1347 field (A=.1 and amplitude zero, t_i=1.02 interior; initial short duration within existing snapshots, e.g. t_f=1.06, beta=.2/.4, r=beta Delta chi/(3pi) in comoving coords). Construct two mirrored closed paths as above at origin and then an offcenter/generic point if feasible; paths identical in coordinate prescription between field/background, start/end at common events with equal endpoint tangent per pair (coordinate-rest tangent timelike, not necessarily slice-normal in field; construct common actual endpoint rest frame). Derive full Christoffels from independent evaluator; integrate FW transport with exact acceleration of prescribed worldlines and proper clocks, verify U norm, frame orthonormality, U dot S, endpoint matching; compare transport in a common physical endpoint tetrad, report relative SO(3) matrix or log/axis-angle with branch conventions. Clock difference field may be nonzero; report separately, no forced equality. Check flat and analytic homogeneous controls from 2575–2577 before field. Also evaluate canonical boost-frame equation in fixed smooth slice-normal tetrad (declare spatial legs, e.g. positive symmetric square root of spatial metric), use actual peculiar velocity histories to build matched flat Thomas control; distinguish same-coordinate-background subtraction from matched-velocity subtraction. For distinct paths the flat matched-velocity comparator need not close in the field; it is a reference transport of velocity history, not a second physical reunion experiment. Do not subtract noncommuting rotation generators as scalars: compare group operators in consistently identified rest frames. Record tetrad-gauge test with smooth spatial rotation identity at endpoints and show full relative rotation invariant (decomposition may vary). Begin N16/N24, temporal/refinement, then N32 or higher if feasible; use strict small amplitude response (A=.05/.1 or centered prescribed metric scaling), vary loop duration and size at fixed peak speed, compare mirrored sign and axes. Distinguish curvature-driven contribution from acceleration changes and field-dependent tetrad. Report negative results, raw residuals and hashes, memory failures; no claim cap phase or G-free new law unless independently derived. Prior radar/curvature convergence request remains open and separate. This is a committed handoff, not claim of new Sandbox execution.

Executed reproducer (exact source):
```python
import numpy as np
from scipy.integrate import solve_ivp, quad
from scipy.linalg import expm
from hashlib import sha256
from pathlib import Path
G=np.diag([-1.,1.,1.,1.]); I=np.eye(4); E=I[:,1:]; J=np.array([[0.,-1.,0.],[1.,0.,0.],[0.,0.,0.]])
def K(v):
    C=np.zeros((4,4)); C[0,1:]=v; C[1:,0]=v; return C

def path(s,b,sg):
    theta=2*np.pi*(3*s*s-2*s**3); dtheta=12*np.pi*s*(1-s)
    speed=4*b*s*(1-s); dspeed=4*b*(1-2*s)
    e=np.array([np.cos(theta),sg*np.sin(theta),0.]); ep=np.array([-np.sin(theta),sg*np.cos(theta),0.])
    v=speed*e; dv=dspeed*e+speed*dtheta*ep
    return v,dv

def transport(b,sg,alpha):
    def rhs(s,Y):
        v,dv=path(s,b,sg); gam=1/np.sqrt(1-v@v); dg=gam**3*(v@dv)
        U=gam*np.r_[1.,v]; dU=dg*np.r_[1.,v]+gam*np.r_[0.,dv]
        C=alpha*K(v); A=dU+C@U
        F=np.outer(U,A@G)-np.outer(A,U@G)-C
        return (F@Y.reshape(4,3)).ravel()
    sol=solve_ivp(rhs,[0,1],E.ravel(),method='DOP853',rtol=2e-12,atol=2e-14)
    assert sol.success
    return sol.y[:,-1].reshape(4,3)

err=flaterr=gram=temporal=0.; count=0
for b in [.05,.2,.4,.6,.8]:
    theta=quad(lambda s:(1/np.sqrt(1-(4*b*s*(1-s))**2)-1)*12*np.pi*s*(1-s),0,1,epsabs=1e-13)[0]
    flat={sg:transport(b,sg,0.) for sg in [-1,1]}
    for alpha in [.01,.08,.3,1.]:
        out={sg:transport(b,sg,alpha) for sg in [-1,1]}
        for sg in [-1,1]:
            W=out[sg]; expected=expm(-sg*theta*J)
            err=max(err,np.max(abs(W[1:]-expected)))
            flaterr=max(flaterr,np.max(abs(W-flat[sg])))
            gram=max(gram,np.max(abs(W.T@G@W-np.eye(3))))
            temporal=max(temporal,np.max(abs(W[0])))
            count+=1
        rel=out[-1][1:].T@out[1][1:]
        assert np.max(abs(rel-expm(-2*theta*J)))<1e-9
    print('peak speed',b,'one-arm angle deg',np.degrees(theta),'relative angle deg',2*np.degrees(theta))
assert max(err,flaterr,gram,temporal)<1e-9
print('FLRW runs',count,'flat runs',10,'analytic error',err,'matched flat difference',flaterr,'Gram error',gram,'endpoint time component',temporal)
# t0=1; alpha=log(tf/t0). Flat comparator duration tf-t0.
alpha=.08; b=.6
proper=quad(lambda s:alpha*np.exp(alpha*s)*np.sqrt(1-(4*b*s*(1-s))**2),0,1)[0]
flatproper=np.expm1(alpha)*quad(lambda s:np.sqrt(1-(4*b*s*(1-s))**2),0,1)[0]
print('sample proper clocks FLRW',proper,'flat',flatproper)
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())
```

No new gravitational coupling, cap-normal constraint, absolute shtuka, or independent phase selector derived.
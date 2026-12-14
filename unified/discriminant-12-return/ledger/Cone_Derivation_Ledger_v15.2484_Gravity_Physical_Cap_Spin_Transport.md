# Gravity v15.2484 — Confocal cap normal spin transport and Larmor phase selector test (2559–2562)

Initial/prewrite HEAD 5a1a45e687a80365cc9d2807dde5ddcdf7ef14f8 (Gravity v15.2483). No subsequent Audit commit visible at this check; independent audit of v15.2483/2484 pending. Parents v14.680 (c15b89db616a78f648841b3b6691098c66052512), v15.1124, v15.2481, v15.2483. Additive only; no Suzuki or far-tail changes; no new Sandbox execution initiated. The archived v14.680 phase-integrated complex null vector w(chi)=(1,i cos chi,i sin chi) and its Schlaefli/Laplace-Heine integral give spherical harmonic profiles, with ordinary fixed-axis Larmor azimuth chi=omega_L t. That result does not prescribe an active transport of the confocal cap normals, longitudinal magnetic drive, or map of cap frames to seat spin frames.

2559 [D] At the shared rim R=sqrt(uv), define c_A=sqrt(u/(u+v)), c_R=sqrt(v/(u+v)). Upward Gauss normals n_A=(c_R cos phi,c_R sin phi,c_A), n_R=(-c_A cos phi,-c_A sin phi,c_R). They are orthonormal, for all phi, with e_phi their common transverse axis. At phi=0 the hinge S=exp(+i pi sigma_y/4) rotates n_A to n_R by -pi/2. Their normal-sphere latitude solid angles are H_A=2pi(1-c_A), H_R=2pi(1-c_R), equal to integrated Gaussian curvature of the respective caps from v15.2483. This is Gauss-map pullback of the unit sphere tangent connection. These normals are not the reflected seat directions of v15.2481.

2560 [D/C] For any prescribed differentiable unit Bloch direction n(t), a spin-half Hamiltonian H=(1/2)b.sigma (hbar=1) transports n exactly iff dot n=b cross n. General solution b=n cross dot n + lambda(t)n, because the component parallel to n is not fixed by the trajectory. It rotates the transported transverse frame without changing n. Horizontal connection (no instantaneous rotation about n) is lambda=0, whose generator is n cross dot n. For cap normal n(phi), phi=omega t, omega>0, c=n_z constant, b=omega(z-c n)+lambda n. With rotating frame R_z(phi)=exp(-i phi sigma_z/2), H_rot=(lambda-omega c)n(0).sigma/2, which commutes with itself even if lambda depends on time. At tau=2pi/omega, U=-exp[-i (Lambda-2pi c)n(0).sigma/2]=exp[-i (H_cap+Lambda)n(0).sigma/2], Lambda=integral lambda dt. Exact, not adiabatic. Spin-frame holonomy angle is H_cap+Lambda modulo 4pi (SO3 angle modulo 2pi); a single spin eigenstate phase is minus/plus half the angle. Comparing reaction with acceleration after the fixed hinge identification W=S^dag U_R S U_A^dag gives W=exp[-i (H_R-H_A+Lambda_R-Lambda_A)n_A(0).sigma/2]. Horizontal lambda_A=lambda_R=0 or equal accumulated longitudinal drive produces delta_cap exactly. This is a physical-control realization if one engineers the specified b; not an independently derived Cone interaction. Arbitrary unequal longitudinal drives change twist without changing the trajectories.

2561 [D/C] Decisive matched countercontrol: ordinary common-axis Larmor field b_A=b_R=omega z realizes exactly the same two cap normal paths, with lambda_A=omega c_A, lambda_R=omega c_R. Thus H_A+Lambda_A=H_R+Lambda_R=2pi, U_A=U_R=-I, W=I. The common-axis precession used in v14.680 by itself does not select nonzero relative cap holonomy. Opposite traversal would change geometric orientation; not a substitute for longitudinal-drive calibration. For same-path horizontal transport vs ordinary rotation the missing independent physical law is the longitudinal component of angular velocity. If a common longitudinal splitting Omega is added to both horizontal generators, relative geometric phase remains; in effective spin units b_i=omega z+(Omega-omega c_i)n_i, a conventional controlled field, not one derived from the Cone. To relate W to v15.2481 spin-quadrupole twist one still must map each cap normal frame to its corresponding seat spin frame by fixed rotations, preserve the relative phase and prepare the singlet; conditional Q_cap follows only under that additional identification. Prior Q_cap chart n=50 approximate value .7314 corrected to .7331278133033956 (formula unchanged).

2562 [D/N] Alternative conventional adiabatic experiment with ordinary field along moving cap normal, b=Omega n, is not the exact prescribed direction transport (initial eigenstate follows only approximately). Let g=Omega/omega. Exact rotating-frame one-cycle operator U=-exp[-i pi(g n0-z).sigma]. Remove dynamic phase by right multiplying exp(+i pi g n0.sigma); as g->infinity the result tends to horizontal U_hor=exp[-i pi(1-c)n0.sigma]. Indeed |g n0-z|=g-c+O(1/g), direction tends to n0, and dynamic compensation commutes with limiting normal rotation. At n=5, c_A=sqrt(5/6), c_R=sqrt(1/6), operator norm errors for g=2,10,50,200,1000: A=(.2659555188,.0314868060,.00579600835,.00142755825,.000284388064), R=(.8257136122,.1623951279,.0317080362,.00788680782,.00157517947). For g=1000 eigenstate leakage probabilities A=1.2223747947564134e-8, R=7.660200762370297e-7. These are exact finite-speed two-level comparator calculations, not physical Cone frequency prediction; equal gaps and periods cancel relative dynamic phase only in adiabatic limit unless exact horizontal/counterdiabatic correction is supplied. No gravitational coupling, G, physical spin-frame mapping, or actual phase selection derived.

[N] Local execution OPENBLAS_NUM_THREADS=1 python /mnt/data/cone2559.py. 64 DOP853 one-cycle ODE integrations across 8 factor pairs and 4 longitudinal protocols (including ordinary common-axis), compared against exact rotating-frame operator and holonomy form; max elementwise errors 5.320489537465685e-13 (individual), 5.361348008276711e-13 (relative operator), hinge 3.3306690738754696e-16. Actual script SHA256 3acea05c87fffecafb6ccc9ecc61b1898c179b4052abc3bb4d4e6dbfa5f585a4. Reproducer below.
```python
import numpy as np
import sympy as s
from scipy.integrate import solve_ivp
from scipy.linalg import expm
sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]],complex); sz=np.diag([1.,-1.]).astype(complex)
pa=np.array([sx,sy,sz]); I=np.eye(2,dtype=complex)
mat=lambda a:np.einsum('i,ijk->jk',a,pa)
z=np.array([0.,0.,1.]); T=2*np.pi
# use azimuth itself as evolution parameter; lambda is twist per radian
# n=c z + sin(theta) rotating radial vector; signed sin(theta) allowed

def normal(phi,c,sg):
    h=sg*np.sqrt(1-c*c)
    return np.array([h*np.cos(phi),h*np.sin(phi),c])
def evolve(c,sg,lam):
    def rhs(phi,y):
        n=normal(phi,c,sg)
        H=mat(z+(lam-c)*n)/2
        return (-1j*H@y.reshape(2,2)).ravel()
    U=solve_ivp(rhs,[0,T],I.ravel(),rtol=2e-12,atol=2e-14,method='DOP853').y[:,-1].reshape(2,2)
    n0=normal(0,c,sg)
    closed=-expm(-1j*np.pi*(lam-c)*mat(n0))
    hol=expm(-1j*np.pi*(1-c+lam)*mat(n0))
    return U,closed,hol
err=0.; count=0; hinge_err=0.; relative_err=0.
for u,v in [(1,1),(2,1),(5,1),(12,1),(1,5),(3,7),(20,2),(0.5,4)]:
    ca=np.sqrt(u/(u+v)); cr=np.sqrt(v/(u+v))
    # S takes N_A to N_R by -pi/2 about y at azimuth zero
    S=expm(1j*np.pi*sy/4)
    na=normal(0,ca,1); nr=normal(0,cr,-1)
    hinge_err=max(hinge_err,np.max(abs(S@mat(na)@S.conj().T-mat(nr))))
    for la,lr in [(0,0),(1,1),(.3,-.2),(ca,cr)]:
        A,Ac,Ah=evolve(ca,1,la); B,Bc,Bh=evolve(cr,-1,lr)
        err=max(err,np.max(abs(A-Ac)),np.max(abs(B-Bc)),np.max(abs(A-Ah)),np.max(abs(B-Bh)))
        W=S.conj().T@B@S@A.conj().T
        d=2*np.pi*(ca-cr+lr-la)
        relative_err=max(relative_err,np.max(abs(W-expm(-.5j*d*mat(na)))))
        count+=2
assert max(err,hinge_err,relative_err)<1e-10
print('ODE comparisons',count,'max error',err,'hinge',hinge_err,'relative',relative_err)
# Adiabatic normal-field protocol H=gap*n.sigma/2, gap ratio g=Omega/omega.
# exact rotating frame, compare after removing dynamical phase to horizontal transport.
for g in [2,10,50,200,1000]:
    errors=[]; leak=[]
    for c in [np.sqrt(5/6),np.sqrt(1/6)]:
        n=normal(0,c,1); P=(I+mat(n))/2
        U=-expm(-1j*np.pi*mat(g*n-z))
        Ugeo=U@expm(1j*np.pi*g*mat(n)); Uhor=expm(-1j*np.pi*(1-c)*mat(n))
        errors.append(np.linalg.norm(Ugeo-Uhor,2)); leak.append(np.linalg.norm((I-P)@U@P,2)**2)
    print('adiabatic ratio',g,'errors',errors,'leak probabilities',leak)
# correction to earlier illustrative chart; n*= exact continuous cancellation
for n in [1,2,3,4,5,8,12,25,50,100]:
    r=2*np.sqrt(n)/(n+1)
    print('chart',n,(1-r*r)*np.cos(np.pi*np.sqrt(1-r))**2,1-r*r)
```

Next: test if actual archived acceleration/reaction restoring-force Hamiltonian can supply equal accumulated longitudinal phase without engineered controls, including physically derived drive orientation and clock. Consider differential forward/reverse cycles to isolate geometric vs dynamic phase, but do not assume such cycles occur physically. If no independent selector, retain this exact constructive comparator and matched ordinary-Larmor null. Arithmetic branch and Sandbox requests unchanged.
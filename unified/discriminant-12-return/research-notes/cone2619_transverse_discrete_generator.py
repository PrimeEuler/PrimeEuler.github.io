import numpy as np
from scipy.linalg import expm
from hashlib import sha256
from pathlib import Path
worst=0.; primitive_err=0.; blockerr=0.; commerr=0.; count=0
for D in range(2,65):
    T=D/2; m=np.arange(D)-(D-1)/2; x=m[:-1]+.5
    w=np.sqrt(T*T-x*x); Jp=np.diag(w,-1); Jm=Jp.T
    Jx=(Jp+Jm)/2; Jy=(Jp-Jm)/(2j); Jz=np.diag(m)
    Q=Jx@Jx+Jy@Jy; R=np.sqrt(T*T-m*m)
    worst=max(worst,np.max(abs(Q+np.eye(D)/4-np.diag(R*R))))
    F=m*m/(T*R); Fedge=x*x/(T*w)
    # Conditional diagonal generator fixed by the link frequencies, not by the algebra.
    h=np.r_[0.,np.cumsum(Fedge)]; h-=np.mean(h); H=np.diag(h)
    commerr=max(commerr,np.max(abs(H@Jp-Jp@H-np.diag(w*Fedge,-1))))
    primitive_err=max(primitive_err,np.max(abs(h+h[::-1])))
    # Naive state-center multiplication H=Jz F(Jz) is not a link-frequency generator.
    bad=np.diff(m*F)
    if D in [2,3,5,9,33,65]:
        print('D',D,'naive max gap error',np.max(abs(bad-Fedge)),'min edge',min(Fedge),'max edge',max(Fedge))
    # Actual evolution of J+ in the constructed diagonal Hamiltonian.
    t=.37; U=expm(-1j*t*H); out=U.conj().T@Jp@U
    blockerr=max(blockerr,np.max(abs(out-np.diag(w*np.exp(1j*t*Fedge),-1))))
    count+=D-1
print('D range 2..64, edges',count,'quarter identity',worst,'odd primitive',primitive_err,'commutator',commerr,'evolution',blockerr)
assert max(worst,primitive_err,commerr,blockerr)<1e-10
# Continuum primitive sampled on the same discrete carriers, interior links only.
for D in [16,32,64,128,256]:
    T=D/2; m=np.arange(D)-(D-1)/2; x=m[:-1]+.5; y=m/T
    h=T/2*(np.arcsin(y)-y*np.sqrt(1-y*y))
    F=x*x/(T*np.sqrt(T*T-x*x)); keep=abs(x/T)<=.8
    print('continuum',D,'interior midpoint error',np.max(abs(np.diff(h)[keep]-F[keep])))
print('sha256',sha256(Path(__file__).read_bytes()).hexdigest())

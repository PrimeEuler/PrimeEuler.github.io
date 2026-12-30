"""Direct nonlinear Hamiltonian and momentum coefficient check.
Import G3054's first-order and corrected forced fields, but reconstruct
the constraints from full metric identities, not from F2/Q definitions."""
from cone3054_recover_2k_closure import *
# Use raw symbolic amplitudes for exact epsilon/Fourier expansion.
As,Ps,Xs,Ys,Sv,Sw=S.symbols('As Ps Xs Ys Sv Sw',real=True)
U,Namp,Xamp,Yamp,Pamp,Qamp=S.symbols('U Namp Xamp Yamp Pamp Qamp',real=True)
# U is psi amplitude; Namp is lapse amplitude.
psi=e*U*c+e**2*Xamp*(2*c*c-1)
alpha=e*Namp*c+e**2*Yamp*(2*c*c-1)
psi_s=e*Ps*c+e**2*Xs*(2*c*c-1)
phi_s=e*Sv*s/k+e**2*Sw*s*c/k
phi_z=1+e*Pamp*c+e**2*Qamp*(2*c*c-1)
fi=trunc(1+2*psi+4*psi**2)
Ni=trunc(1-alpha+alpha**2)
om=trunc(-psi-psi**2)
hloc=trunc(Ni*(1-trunc(psi_s*fi)))
H=trunc(-6*fi*zder(zder(om))-3*fi*zder(om)**2+3*hloc**2
        -Ni**2*phi_s**2/3-fi*(2+phi_z**2))
M=trunc(-2*zder(hloc)-S.Rational(2,3)*Ni*phi_s*phi_z)
hr=cos2(H.coeff(e,2));mr=sin2(M.coeff(e,2))
sub={U:P,Namp:A,Xamp:X,Yamp:Y,Ps:D(P),Xs:D(X),Sv:v,Sw:w,Pamp:p,Qamp:q}
# Simultaneous substitution prevents replacing p/q symbols introduced by X,Y.
hh=simp(hr.subs(sub,simultaneous=True));mm=simp(mr.subs(sub,simultaneous=True))
print('direct exact H cos2k coefficient',hr)
print('direct exact M sin2k coefficient',mr)
print('direct full dimensionless H,M residuals',hh,mm)
assert hh==mm==0
assert simp(H.coeff(e,1).coeff(c,1).subs(sub,simultaneous=True))==0
assert simp(M.coeff(e,1).coeff(s,1).subs(sub,simultaneous=True))==0
print('PASS direct full canonical Einstein-triplet constraints, not just eliminated F2/Q equations')
# Independently expand R_nn using formal time jets of raw amplitudes, then
# substitute corrected solution with q,w arbitrary on its forced oscillator.
Pss,Xss=S.symbols('Pss Xss',real=True)
def SD(g):
    return Ps*S.diff(g,U)+As*S.diff(g,Namp)+Xs*S.diff(g,Xamp)+Ys*S.diff(g,Yamp)+Pss*S.diff(g,Ps)+Xss*S.diff(g,Xs)
NR=trunc(-3*Ni*(SD(hloc)-hloc)-3*hloc**2
         +3*Ni*fi*(zder(zder(alpha))+zder(om)*zder(alpha))
         -S.Rational(2,3)*Ni**2*phi_s**2)
sub.update({As:D(A),Ys:D(Y),Pss:D(D(P)),Xss:D(D(X))})
nn=simp(cos2(NR.coeff(e,2)).subs(sub,simultaneous=True))
assert nn==0
assert simp(NR.coeff(e,1).coeff(c,1).subs(sub,simultaneous=True))==0
print('direct full metric trace-reversed R_nn cos2k residual',nn,'PASS')

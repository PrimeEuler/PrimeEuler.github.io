"""Direct isotropic mean Hamiltonian and Rnn, plus scalar wave parity.
Then shear from G3057 has zero effect on these conditions at this order.
"""
from cone3054_recover_2k_closure import *
from cone3057_mean_shear import mean
As,Ps,Ms,Mss,Pss=S.symbols('As Ps Ms Mss Pss',real=True)
U,Namp,M0=S.symbols('U Namp M0',real=True)
# 2k terms integrate to zero in every mean equation, so omit them.
psi=e*U*c+e**2*M0
alpha=e*Namp*c # lapse mean fixed zero
psi_s=e*Ps*c+e**2*Ms
phi_s=e*v*s/k
phi_z=1+e*p*c
fi=trunc(1+2*psi+4*psi**2)
Ni=trunc(1-alpha+alpha**2)
om=trunc(-psi-psi**2)
hloc=trunc(Ni*(1-trunc(psi_s*fi)))
H=trunc(-6*fi*zder(zder(om))-3*fi*zder(om)**2+3*hloc**2
        -Ni**2*phi_s**2/3-fi*(2+phi_z**2))
M=trunc(-2*zder(hloc)-S.Rational(2,3)*Ni*phi_s*phi_z)
def SD(g):return Ps*S.diff(g,U)+As*S.diff(g,Namp)+Ms*S.diff(g,M0)+Pss*S.diff(g,Ps)+Mss*S.diff(g,Ms)
NR=trunc(-3*Ni*(SD(hloc)-hloc)-3*hloc**2+3*Ni*fi*(zder(zder(alpha))+zder(om)*zder(alpha))-S.Rational(2,3)*Ni**2*phi_s**2)
sub={U:P,Namp:A,Ps:D0(P),As:D0(A),Pss:D0(D0(P))}
hr=simp(mean(H.coeff(e,2)).subs(sub,simultaneous=True))
nr=simp(mean(NR.coeff(e,2)).subs(sub,simultaneous=True))
F0=simp(2*hr.subs({M0:0,Ms:0}))
F0claim=(-(3*k**8+7*k**6+15*k**4+16*k*k)*p*p-(4*k**4+6*k*k-8)*p*v-(k**6+k**4+2*k*k-3)*v*v)/(3*k**4*(1+k*k)**2)
assert simp(F0-F0claim)==0
assert simp(hr-(F0/2-6*(M0+Ms)))==0
B1,B2,B3=S.symbols('M1 M2 M3')
trial=B1*p*p+B2*p*v+B3*v*v
ans=S.solve(S.Poly(simp(D0(trial)+trial-F0/12),p,v).coeffs(),[B1,B2,B3],dict=True)
assert len(ans)==1
mp=simp(trial.subs(ans[0]));msp=D0(mp);mssp=D0(msp)
res={M0:mp,Ms:msp,Mss:mssp}
assert simp(hr.subs(res,simultaneous=True))==0
assert simp(nr.subs(res,simultaneous=True))==0
assert mean(M.coeff(e,2))==0
# Extra homogeneous m ~ 1/t is free.
assert simp(nr.diff(M0)-nr.diff(Ms)+nr.diff(Mss))==0
for z in [B1,B2,B3]:print(z,'=',simp(ans[0][z]))
print('mean H, Rnn, M all zero; homogeneous m~1/t freedom checked.')
# Exact scalar equation in divergence form: z parity odd for both flux derivatives.
N=1+alpha
fz=trunc(1-2*psi)
# - d_s[t^2 f^(3/2)/N * phi_s] + 3 t^2 d_z[N f^(1/2)*phi_z]
# after dividing by t^2: - (D_s+2)(f^(3/2)/N phi_s)+3 d_z(N f^(1/2)phi_z).
F=trunc((1-3*psi+S.Rational(3,2)*psi**2)*Ni*phi_s)
J=trunc(N*(1-psi-psi**2/2)*phi_z)
assert mean(F.coeff(e,2))==0
assert mean(zder(J).coeff(e,2))==0
print('mean scalar flux and divergence vanish by parity; shear at order2 adds spatially constant flux only.')

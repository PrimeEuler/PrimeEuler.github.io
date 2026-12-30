"""Exact symbolic replay of the earlier repair of v15.138/v15.142/v15.181, per R406/R416.
Fixed k>0, t>0, canonical massless Einstein triplet, conformal zero-shift
ansatz, second-order 2k harmonic only. No full nonlinear/IR claim.
Use s=log t, v=t*p_dot, w=t*q_dot. All certificates exact SymPy identities.
"""
import sympy as S
k=S.symbols('k', positive=True)
p,v,q,w=S.symbols('p v q w', real=True)
c,s,e=S.symbols('c s epsilon', real=True)
AA,PP,XX,YY,pa,qa=S.symbols('A P X Y p q',real=True)
L=1+4*k*k
ap=3*k*k+4
aq=12*k*k+4
def simp(x):return S.factor(S.cancel(x))
def zder(x):return -k*s*S.diff(x,c)+k*c*S.diff(x,s)
def cos2(x):
    x=S.Poly(S.expand(x),s,c)
    # even s powers only; reduce s^2=1-c^2
    y=0
    for (i,j),a in x.terms():
        assert i%2==0
        y+=a*(1-c*c)**(i//2)*c**j
    y=S.expand(y)
    assert S.degree(y,c)<=2
    return simp(y.coeff(c,2)/2)
def sin2(x):
    x=S.Poly(S.expand(x),s,c);assert set(x.monoms())<={(1,1)}
    return simp(x.coeff_monomial(s*c)/2)
def trunc(x):
    z=S.expand(x);return sum(z.coeff(e,i)*e**i for i in range(3))
# Reconstruct raw traceless equation coefficient from exact omega=(log f)/2
# at second order, without using either posted E2.
psi=e*PP*c+e**2*XX*(2*c*c-1)
N=1+e*AA*c+e**2*YY*(2*c*c-1)
omega=-psi-trunc(psi**2)
piz=e*pa*c+e**2*qa*(2*c*c-1)
E=trunc(-zder(zder(N))+2*zder(omega)*zder(N)+N*(-zder(zder(omega))+zder(omega)**2-S.Rational(2,3)*(2*piz+piz**2)))
raw=cos2(S.expand(E).coeff(e,2))
claim=4*k*k*(YY-XX)+k*k*AA*PP/2-5*k*k*PP**2/2-S.Rational(2,3)*AA*pa-pa**2/3-4*qa/3
assert simp(raw-claim)==0
print('raw exact E2 =',raw,flush=True)
def D0(g):return simp(v*S.diff(g,p)+(-2*v-ap*p)*S.diff(g,v))
P=(v-k*k*p)/(3*k*k*(1+k*k))
A=((3*k*k+4)*p+v)/(3*k*k*(1+k*k))
Fbar=(-(3*k**8+13*k**6+15*k**4+16*k**2)*p**2+(8*k**4-6*k*k+8)*p*v+(k**6+3*k**4-6*k*k+3)*v**2)/(3*k**4*(1+k*k)**2)
Qbar=(-(3*k*k+7)*v**2+(3*k**6+13*k**4+6*k*k-12)*p*v+(12*k**4+16*k*k)*p**2)/(9*k**3*(1+k*k)**2)
# Fbar=t^2 F2, Qbar=t Q. Both from source-certified v15.137.
X0=simp((Fbar/12+Qbar/(4*k))/L)
Y0=simp(-D0(X0)-Qbar/(4*k))
E0=simp(raw.subs({AA:A,PP:P,XX:X0,YY:Y0,pa:p,qa:0}))
# discover exact expression: verify against audited coefficients via direct reconstruction
print('corrected E0 =',E0,flush=True)
print('p=0 control =',simp(E0.subs(p,0)),'v=0 control =',simp(E0.subs(v,0)),flush=True)
dsc=S.factor((24*k**4+50*k*k+24)**2-4*(27*k**6+81*k**4+79*k*k+24)*(4*k*k+3))
print('quadratic numerator discriminant',dsc,flush=True)
assert simp(dsc-12*(1+k*k)**2*(3*k*k+8)*(4*k*k+3))==0
# R406 incorrectly asserted the p=0 value vanishes; direct calculation shows otherwise.
assert simp(E0.subs(p,0)+v**2*(4*k*k+3)/(9*k*k*(1+k*k)**2*L))==0
assert simp(E0.subs(v,0)+(27*k**6+81*k**4+79*k*k+24)*p**2/(9*k*k*(1+k*k)**2*L))==0
# Exact q forced solution in log-time: q_ss+2 q_s+aq q=3 L E0.
C1,C2,C3=S.symbols('C1 C2 C3')
proposal=C1*p*p+C2*p*v+C3*v*v
forcing=simp(3*L*E0)
eq=simp(D0(D0(proposal))+2*D0(proposal)+aq*proposal-forcing)
coefs=S.Poly(eq,p,v).coeffs()
ans=S.solve(coefs,[C1,C2,C3],dict=True);assert len(ans)==1
qp=simp(proposal.subs(ans[0]));wp=D0(qp)
assert simp(D0(wp)+2*wp+aq*qp-forcing)==0
print('q particular =',qp,flush=True)
for z in [C1,C2,C3]:print(z,'=',simp(ans[0][z]),flush=True)
# Two homogeneous constants allowed. Test arbitrary q,w satisfying forced differential equations.
def D(g):return simp(D0(g)+w*S.diff(g,q)+(-2*w-aq*q+forcing)*S.diff(g,w))
X=simp(X0+(-q/3+w/(12*k*k))/L)
Y=simp(-D(X)-Qbar/(4*k)-w/(12*k*k))
Hres=simp(L*X+D(X)+Y+q/3-Fbar/12)
Mres=simp(D(X)+Y+w/(12*k*k)+Qbar/(4*k))
Tres=simp(raw.subs({AA:A,PP:P,XX:X,YY:Y,pa:p,qa:q}))
assert Hres==Mres==Tres==0
print('H M traceless residuals',Hres,Mres,Tres,flush=True)
# Matter flux expansion: normalized t^2 times v15.181 wave residual.
# Derive from f^(3/2) phi_s/N and N*f^(1/2)*phi_z, retaining exactly e^2.
C=3*P+A
# time term: phi_ss +2 phi_s and derivative prefactor, a^3/t factor
# spatial term after multiplying by 2k and t^2/a^2=3
Jt=e*v*s/k+e**2*(w*s*c/k-C*v*s*c/k)
# Wait phi_2=q sin(2kz)/(2k) => phi_s=w*s*c/k. first-order prefactor -C c.
time2=simp(2*k*sin2(S.expand(D(Jt)+2*Jt).coeff(e,2)))
# spatial flux N sqrt(f) (1 + pi_z)
# sqrt(1-2psi)=1-psi-psi^2/2
psi2=e*P*c+e**2*X*(2*c*c-1)
N2=1+e*A*c+e**2*Y*(2*c*c-1)
phiz=1+e*p*c+e**2*q*(2*c*c-1)
Js=trunc(N2*(1-psi2-trunc(psi2**2)/2)*phiz)
space2=simp(-6*k*sin2(S.expand(zder(Js)).coeff(e,2)))
W=simp(time2+space2);assert W==0
print('independently expanded matter wave t^2 W =',W,flush=True)
# Recover old residual for audit control, by the precise source error (E0_bad=E0-2 k^2 A P)
oldforce=simp(3*L*(E0-2*k*k*A*P))
def DB(g):return simp(D0(g)+w*S.diff(g,q)+(-2*w-aq*q+oldforce)*S.diff(g,w))
Xb=X
Yb=simp(-DB(Xb)-Qbar/(4*k)-w/(12*k*k))
wb=simp(DB(w)+2*w+12*k*k*(q+Yb-Xb)-(DB(C*v)+2*C*v-12*k*k*((A-P)*p/2-P*P/4-A*P/2)))
oldtarget=8*(k*k*p-v)*(v+(3*k*k+4)*p)/(3*(1+k*k)**2)
assert simp(wb-oldtarget)==0
print('old coefficient negative control t^2 W =',wb,flush=True)
# Independent spatial trace check via exact R_nn identity (canonical triplet).
# hloc=t*H_local=N^-1(1 + f_s/(2f)), f=1-2psi
# t^2 R_nn=-3 N^-1(D hloc-hloc)-3 hloc^2
#           +3 (N f)^-1(N_zz+omega_z*N_z).
# Trace-reversed scalar source t^2 R_nn=(2/3)N^-2 (phi_s)^2.
h1=simp(-A-D(P))
h2=simp(-Y-D(X)+(A*A+A*D(P)-2*P*D(P))/2)
# R_nn cos2 coeff; h2 already harmonic coefficient. D commutes with z projection.
time=simp(-3*(D(h2)-h2+Y+(-A*(D(h1)-h1)-A*A)/2)-3*(2*h2+h1*h1/2))
sp=simp(3*(-4*k*k*Y+k*k*(A*A-A*P)/2))
rnn=simp(time+sp+v*v/(3*k*k))
linear=simp(-3*(D(h1)-h1+A)-6*h1-3*k*k*A)
assert linear==0
print('R_nn first-order check',linear,flush=True)
print('trace-reversed normal-normal t^2 residual cos2k =',rnn,flush=True)
assert rnn==0
print('PASS fixed-k 2k coefficient chain H,M,traceless,wave,R_nn; DC/other harmonics/IR/nonlinear not inferred')

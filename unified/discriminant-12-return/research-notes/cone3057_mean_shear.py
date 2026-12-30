"""Exact homogeneous tracefree standing-wave check and minimal shear repair.
Same fixed-k, t>0 canonical triplet as G3054-56. Formal order epsilon^2.
"""
from cone3054_recover_2k_closure import *
def mean(g):
    y=0
    for (i,j),a in S.Poly(S.expand(g),s,c).terms():
        if i%2 or j%2: continue
        y+=a*(1-c*c)**(i//2)*c**j
    y=S.expand(y)
    assert S.degree(y,c)<=2
    return simp(y.coeff(c,0)+y.coeff(c,2)/2)
eraw=mean(E.coeff(e,2))
assert simp(eraw-(-S.Rational(3,2)*k*k*AA*PP+k*k*PP**2/2-S.Rational(2,3)*AA*pa-pa**2/3))==0
emean=simp(eraw.subs({AA:A,PP:P,pa:p},simultaneous=True))
print('raw mean longitudinal-transverse residual',eraw)
print('mean with linear solution',emean)
assert simp(emean.subs(p,0)+v*v/(9*k*k*(1+k*k)**2))==0
print('p=0 obstruction',simp(emean.subs(p,0)))
# Independent homogeneous Bianchi I geometry, formal parameter d=epsilon^2.
t=S.symbols('t',positive=True)
d=S.symbols('d',real=True)
b=S.Function('b')(t)
a=t/S.sqrt(3)
g=[-1,a*a*S.exp(-d*b),a*a*S.exp(-d*b),a*a*S.exp(2*d*b)]
# Direct Christoffel/Ricci for diagonal homogeneous metric.
G={}
for i in range(1,4):
    G[0,i,i]=S.diff(g[i],t)/2
    G[i,0,i]=G[i,i,0]=S.diff(g[i],t)/(2*g[i])
def gamma(i,j,l):return G.get((i,j,l),S.S.Zero)
def der(f,i):return S.diff(f,t) if i==0 else S.S.Zero
def ric(i,j):
    return S.simplify(sum(der(gamma(l,i,j),l)-der(gamma(l,i,l),j)+sum(gamma(l,l,m)*gamma(m,i,j)-gamma(l,j,m)*gamma(m,i,l) for m in range(4)) for l in range(4)))
R=[ric(i,i) for i in range(4)]
def lin(f):return S.simplify(S.diff(f,d).subs(d,0))
delta=lin(R[3]-R[1])
assert S.simplify(delta-(t*t*S.diff(b,t,2)+3*t*S.diff(b,t)+4*b)/2)==0
assert lin(R[0])==0
assert lin(sum(R[i]/g[i] for i in range(1,4)))==0
assert lin(R[0]+sum(R[i]/g[i] for i in range(4))/2)==0
assert lin(sum(1/g[i] for i in range(1,4)))==0
assert S.simplify(g[1]*g[2]*g[3]-a**6)==0
assert all(ric(i,j)==0 for i in range(4) for j in range(i+1,4))
print('direct Bianchi I mean shear delta Rzz-Rxx:',delta)
print('linear shear delta Rnn, spatial trace, Gnn, matter gradient norm: all zero')
# Since E=N*(Rzz-Rxx - canonical source difference) with N=1 at order zero,
# the mean is corrected by b_ss+2 b_s+4 b = -2 Emean.
B1,B2,B3=S.symbols('B1 B2 B3')
trial=B1*p*p+B2*p*v+B3*v*v
rhs=-2*emean
ans=S.solve(S.Poly(simp(D0(D0(trial))+2*D0(trial)+4*trial-rhs),p,v).coeffs(),[B1,B2,B3],dict=True)
assert len(ans)==1
bp=simp(trial.subs(ans[0]))
assert simp(emean+(D0(D0(bp))+2*D0(bp)+4*bp)/2)==0
for z in [B1,B2,B3]:print(z,'=',simp(ans[0][z]))
print('PASS homogeneous mean diagonal condition with shear. Free homogeneous additions t^-1*cos/sin(sqrt(3)*log t).')

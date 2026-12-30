"""Independent exact Christoffel/Ricci replay for conformal zero-shift metric.
Validates the two curvature identities used in G3054 before perturbation.
"""
import sympy as s
t,x,y,z=s.symbols('t x y z',real=True)
q=(t,x,y,z)
N=s.Function('N')(t,z);f=s.Function('f')(t,z);a=s.Function('a')(t)
g=s.diag(-N*N,a*a*f,a*a*f,a*a*f);gi=g.inv()
sf=lambda e:s.factor(s.cancel(e))
def d(e,i):return s.diff(e,q[i])
Gamma=[[[sf(sum(gi[i,l]*(d(g[l,k],j)+d(g[l,j],k)-d(g[j,k],l))/2 for l in range(4))) for k in range(4)] for j in range(4)] for i in range(4)]
def Ric(i,j):
    return sf(sum(d(Gamma[k][i][j],k)-d(Gamma[k][i][k],j)+sum(Gamma[k][k][l]*Gamma[l][i][j]-Gamma[k][j][l]*Gamma[l][i][k] for l in range(4)) for k in range(4)))
omz=d(f,3)/(2*f)
H=(d(a,0)/a+d(f,0)/(2*f))/N
rnn=sf(Ric(0,0)/N**2)
rnn_expected=-3*d(H,0)/N-3*H*H+(d(d(N,3),3)+omz*d(N,3))/(N*a*a*f)
res=sf(rnn-rnn_expected);assert res==0
print('Christoffel R_nn minus local-expansion identity',res)
e=sf(N*(Ric(3,3)-Ric(1,1))-(-d(d(N,3),3)+2*omz*d(N,3)+N*(-d(omz,3)+omz**2)))
assert e==0
print('Christoffel N*(R_zz-R_xx) minus traceless identity',e)
# Complete normal-normal Einstein and normal-z mixed constraints from Ricci:
R=[Ric(i,i) for i in range(4)]
Rscalar=sf(sum(gi[i,i]*R[i] for i in range(4)))
Gnn=sf(R[0]/N**2+Rscalar/2)
R3=(-4*d(omz,3)-2*omz**2)/(a*a*f)
assert sf(Gnn-(R3/2+3*H*H))==0
assert sf(Ric(0,3)/N+2*d(H,3))==0
print('Christoffel G_nn and R_nz constraints PASS')
# Divergence coefficients, choosing positive square root for physical N,a,f>0.
metric_density=N*a**3*f**s.Rational(3,2)
assert sf(metric_density*gi[0,0]+a**3*f**s.Rational(3,2)/N)==0
assert sf(metric_density*gi[3,3]-N*a*s.sqrt(f))==0
# The x,y scalar backgrounds have fluxes independent of x,y; their equations vanish.
assert d(metric_density*gi[1,1],1)==d(metric_density*gi[2,2],2)==0
print('wave divergence coefficients and transverse scalar backgrounds PASS')
# Trace reversal identity: E_nn = Q_nn + Qtrace/2, Qtrace=-Q_nn+sum spatial Qii.
qn,qx,qy,qz=s.symbols('Qnn Qxx Qyy Qzz',real=True)
qt=-qn+qx+qy+qz
enn=qn+qt/2
assert s.expand(qx+qy+qz-(2*enn-qn))==0
print('spatial trace from Hamiltonian and trace-reversed normal-normal PASS')

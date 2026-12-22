"""Local curvature convention and dimensionless four-magnitude timing stencil."""
import sympy as S
from cone2816_tidal_relay import tidal,f,g,D,L
from cone2812_mirror_response import M
A,B,C,U,V,W,Phi=S.symbols('A B C U V W Phi',real=True)
t,x,y,z=S.symbols('t x y z',real=True);coords=(t,x,y,z)
phi=(A*x*x+2*B*x*y+C*y*y-(A+C)*z*z)/2+U*x+V*y+W*z+Phi
h=-2*phi*S.eye(4);eta=S.diag(-1,1,1,1)
def riem(a,b,c,d):
    return S.simplify((S.diff(h[a,d],coords[c],coords[b])+S.diff(h[b,c],coords[d],coords[a])-S.diff(h[b,d],coords[c],coords[a])-S.diff(h[a,c],coords[d],coords[b]))/2)
Ric=S.Matrix(4,4,lambda b,d:sum(eta[a,a]*riem(a,b,a,d) for a in range(4)))
electric=S.Matrix(3,3,lambda i,j:riem(0,i+1,0,j+1))
assert Ric==S.zeros(4)
assert electric==S.Matrix([[A,B,0],[B,C,0],[0,0,-A-C]])
print('linearized Ricci zero; R_0i0j =',electric)
# q=2,3,4,5; third divided difference and q² coefficient
q=S.symbols('q',real=True)
ws=S.Matrix([[-1,3,-3,1]])/6
w2=S.Matrix([[1,-2,1,0]])/2-9*ws
assert ws*S.Matrix([1]*4)==S.zeros(1,1)
for power in range(4):
    v=S.Matrix([i**power for i in (2,3,4,5)])
    assert (ws*v)[0]==int(power==3)
    assert (w2*v)[0]==int(power==2)
print('stencil for e3/o3',ws,'e2/o2',w2)
K=tidal(f,f)[3,:]
# exact samples and flat nuisance columns
Hs=[];Bs=[]
for i in (2,3,4,5):
    d=S.sqrt(i);mp=M[3,:].subs({g:f,D:d},simultaneous=True);mm=M[3,:].subs({g:f,D:-d},simultaneous=True)
    kp=K.subs(D,d);km=K.subs(D,-d)
    Hs.append(((1+i)*(kp+km)/2).col_join((1+i)*(kp-km)/(2*d)))
    Bs.append(((1+i)*(mp+mm)/2).col_join((1+i)*(mp-mm)/(2*d)))
HE=S.Matrix.vstack(*(m[0,:] for m in Hs));HO=S.Matrix.vstack(*(m[1,:] for m in Hs))
BE=S.Matrix.vstack(*(m[0,:] for m in Bs));BO=S.Matrix.vstack(*(m[1,:] for m in Bs))
cweight=-(w2+ws)/(8*L)
aE=4*cweight-3*ws/(4*f)
bO=3*ws/(4*f)
F=S.Matrix.vstack(aE*HE,bO*HO,cweight*HE).applyfunc(S.simplify)
assert F==f**2*S.eye(3)
assert S.Matrix.vstack(aE*BE,bO*BO,cweight*BE).applyfunc(S.simplify)==S.zeros(3,10)
# constant offset or clock scale error (nominal flight length independent of D)
assert aE*S.Matrix([3,4,5,6])==S.zeros(1,1)
assert cweight*S.Matrix([3,4,5,6])==S.zeros(1,1)
print('dimensionless timing estimator equals h²(A,B,C), annihilates all 10 alignment columns and constant clock offset')
print('weights on E(q) for h²A, h²C:',aE,cweight)
print('weights on O(q) for h²B:',bO)
print('hold geometry fixed; no G, no prediction of curvature source or strength')

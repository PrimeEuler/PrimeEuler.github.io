"""Finite-flight first-order timing on the nominal reciprocal path.
Manufactured time-dependent isotropic metric, midpoint harmonic amplitude.
Ideal nominal closure/endpoint capture assumed, NOT a moving-ray closure proof.
"""
import sympy as S
from cone2832_dynamic_lowfreq import x,xi,w0,wm,wc,old,weights,q,qvals,shapes,opoly,dt,at,sub,P,Q,S0,E,u,v,h,L,D,p,y,r,m
from cone2821_proper_radial_support import proper,T0,A,B,C,U,V
a=L-p
s=S.symbols('s',real=True)
# w is an inversion-odd displacement amplitude (per unit cross curvature).
# Exact paired endpoint factors: launch pair and retroreflection, first and
# second mirror visits (center time t_emit+T0).
def boundary2(w):
    return S.factor((u.dot(at(w,S0)))*T0**2/2-(u-v).dot(at(w,P))*((a+2*r)**2+a**2)/2)
# Metric null travel-time contribution -2 int(phi cos[omega(T0-s)] ds);
# source proper clock +phi(S) sin(omega*T0)/omega. B=1, phi=X Y.
def integral2(o,k,ell,offset):
    xx=o+s*k
    return S.integrate(S.expand(xx[0]*xx[1]*(T0-offset-s)**2),(s,0,ell))
direct2=S.factor(boundary2(xi)+integral2(S0,u,a,0)+integral2(P,v,2*r,a)+integral2(Q,u,a,a+2*r)-S0[0]*S0[1]*T0**3/6)
mech2=boundary2(w0)
def toO(t):
    assert S.factor(t+t.subs(D,-D))==0
    return S.Poly(S.cancel((1+D**2)*t/D).subs(D,S.sqrt(q)),q)
old_direct=old(toO(direct2));old_mech=old(toO(mech2))
new_direct=(weights.T*S.Matrix([toO(direct2).eval(k) for k in qvals]).subs(sub))[0].simplify()
new_mech=(weights.T*S.Matrix([toO(mech2).eval(k) for k in qvals]).subs(sub))[0].simplify()
print('retarded omega² direct/mechanical old stencil',S.factor(old_direct.subs(sub)),S.factor(old_mech.subs(sub)))
print('retarded omega² direct/mechanical extended stencil',new_direct,new_mech)
print('retarded correction polynomial degrees',toO(direct2).degree(),toO(mech2).degree())
# Material response and flight corrections at Omega² scale (lambda=mu=1,R=8)
assert new_mech!=0
print('extended fixed-stencil residual at omega² from finite flight:',S.factor(new_direct+new_mech))
# Can a frequency-independent six-height stencil eliminate all static,
# quintic and retarded mechanical directions treated independently?
N=S.Matrix([[1,k,*[opoly(z).eval(k) for z in shapes],toO(mech2).eval(k)] for k in qvals]).subs(sub).subs(m,1)
ref=S.Matrix([toO(proper.subs({A:0,B:1,C:0,U:0,V:0})).eval(k) for k in qvals]).subs(sub)
print('six-height independent retarded nuisance rank/increment',N.rank(),N.row_join(ref).rank()-N.rank())

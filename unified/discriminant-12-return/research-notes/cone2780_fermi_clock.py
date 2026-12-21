"""Exact first-order radial Fermi clock formulas; independent manufactured controls."""
import sympy as S
import numpy as np
from scipy.integrate import quad,solve_ivp
from scipy.optimize import brentq
def exact_identities():
    T,z,L,u,r=S.symbols('T z L u r',positive=True)
    t=S.sqrt(T*T-z*z);x=S.sqrt(3)*S.atanh(z/T)
    J=S.Matrix([t,x]).jacobian([T,z])
    assert S.simplify(J.T*S.diag(-1,t*t/3)*J-S.diag(-1,1))==S.zeros(2)
    # Constant curvature + normalized first time moment of supported/free kernels.
    I=lambda f:S.integrate(S.integrate((r-z)*f,(z,0,r)),(r,0,L))
    A=2*I(1);At=I(r)+I(2*L-r)
    C=2*S.integrate(S.integrate(L-u,(z,0,L)),(u,0,L))
    Ct=2*S.integrate(S.integrate((L-u)*u,(z,0,L)),(u,0,L))
    assert S.simplify(A-L**3/3)==0 and S.simplify(C-L**3)==0
    assert S.simplify(At/A-L)==0 and S.simplify((At+Ct)/(A+C)-L/2)==0
    print('exact coasting radial Milne-to-Fermi pullback, supported/free masses and time moments PASS')
def controls():
    rng=np.random.default_rng(2780);maxerr=[0.,0.];coarse=[0.,0.]
    for k in range(12):
        # E(T,z)=a+b T+c z^2; n(T,z)=integral (z-y) E dy, so nzz=E.
        a,b,c=rng.uniform(-.3,.3,3);L=rng.uniform(.15,.35)
        def n(T,z):return (a+b*T)*z*z/2+c*z**4/12
        def nz(T,z):return (a+b*T)*z+c*z**3/3
        def nt(T,z):return b*z*z/2
        supports=-quad(lambda r:n(r,r)+n(2*L-r,r),0,L,epsabs=1e-13)[0]
        free=supports-2*quad(lambda u:(L-u)*nz(u,L),0,L,epsabs=1e-13)[0]
        def exact(e,fall):
            def N(T,z):return 1+e*n(T,z)
            out=solve_ivp(lambda T,y:[N(T,y[0])],(0,1.5*L),[0.],rtol=3e-13,atol=1e-15,dense_output=True)
            if fall:
                def rhs(T,y):
                    z,v=y;g=N(T,z)
                    return v,-g*e*nz(T,z)+e*nt(T,z)*v/g+2*e*nz(T,z)*v*v/g
                mir=solve_ivp(rhs,(0,1.5*L),[L,0.],rtol=3e-13,atol=1e-15,dense_output=True)
                pos=lambda T:mir.sol(T)[0]
            else:pos=lambda T:L
            hit=brentq(lambda T:out.sol(T)[0]-pos(T),0,1.5*L,xtol=1e-15)
            def ev(T,y):return y[0]
            ev.terminal=True;ev.direction=-1
            sol=solve_ivp(lambda T,y:[-N(T,y[0])],(hit,3*L),[pos(hit)],events=ev,rtol=3e-13,atol=1e-15)
            return sol.t_events[0][0]
        for idx,(fall,pred) in enumerate(((False,supports),(True,free))):
            errs=[]
            for e in (.02,.01,.005):
                errs.append(abs((exact(e,fall)-exact(-e,fall))/(2*e)-pred))
            maxerr[idx]=max(maxerr[idx],errs[-1])
            coarse[idx]=max(coarse[idx],errs[0])
    print('24 time-dependent supported/free mirror controls; max fine amplitude errors',maxerr)
    print('max coarse errors',coarse)
    assert max(maxerr)<1e-7
if __name__=='__main__':exact_identities();controls()

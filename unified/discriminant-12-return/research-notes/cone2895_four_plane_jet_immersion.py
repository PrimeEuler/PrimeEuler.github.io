"""Exact everywhere-immersion of the four-plane jet on nonzero real TT states.
Complex case follows by taking any nonzero real or imaginary quadrature.
"""
import sympy as s
from cone2854_inverse_map import sym_map
from cone2894_four_plane_global_jet import x,y,z,t,sphere,red,scaled_M,minors,unit
def main():
    M=scaled_M()
    # Pair x rolls fix dx,dA,dB whenever x>-1. Away from poles tangent at fixed x
    # is multiple of (-z,y) in yz. Include paired identities at y,z as constraints.
    D=M.diff(z)*y-M.diff(y)*z
    rows=[list(D[i,:]) for i in range(6)]+[list(z*M[3,:]),list(y*M[5,:])]
    unit([sphere,1-t*(1-x*x),*minors(rows,red)],(t,z,y,x),'off-pole rotation tangent')
    # At poles static rows (2,3,4,5) alone have nonzero real-polarization minor.
    u,v,A,B=s.symbols('u v A B')
    # First-order Taylor of exact stereographic transverse frame.
    k0=s.Matrix([1,2*u,2*v]);p0=s.Matrix([-2*u,1,0]);q0=s.Matrix([-2*v,0,1])
    for sg in (1,-1):
        R=s.diag(sg,sg,1);k=R*k0;p=R*p0;q=R*q0
        E=A*(p*p.T-q*q.T)+B*(p*q.T+q*p.T)
        Jac=sym_map(k,E).jacobian([u,v,A,B]).subs({u:0,v:0})
        minor=s.factor(Jac[2:6,:].det())
        assert s.expand(minor+sg*40*(A*A+B*B))==0
        print('pole',sg,'static Jacobian minor rows 2..5',minor,flush=True)
    print('real rank4 at every nonzero TT state; complex immersion via nonzero real quadrature and known-direction gain')
if __name__=='__main__':main()

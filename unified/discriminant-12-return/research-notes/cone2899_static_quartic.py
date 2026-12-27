"""Static four-plane reduced map in x-centered stereographic coordinates.
Pair of original and rolled x odd outputs determines scaled amplitudes a,b.
Scale rolled H4 by sqrt(2) to keep rational coefficients.
"""
import sympy as s
from cone2854_inverse_map import sym_map,high
u,v=s.symbols('u v');D=1+u*u+v*v
a,b=s.symbols('a b')
def static_reduced():
    k=s.Matrix([1-u*u-v*v,2*u,2*v])/D
    p=s.Matrix([-2*u,1-u*u+v*v,-2*u*v])/D
    q=s.Matrix([-2*v,-2*u*v,1+u*u-v*v])/D
    c=s.sqrt(2)/2;R=s.Matrix([[1,0,0],[0,c,-c],[0,c,c]])
    M=[]
    for E in (p*p.T-q*q.T,p*q.T+q*p.T):
        vals=list(sym_map(k,E))+[s.sqrt(2)*high(R.T*k,R.T*E*R)[0],high(R.T*k,R.T*E*R)[1]]
        M.append([s.cancel(z*D**2/4) for z in vals])
    M=s.Matrix.hstack(*map(s.Matrix,M))
    assert M[1,:]==s.Matrix([[0,-1]]) and M[7,:]==s.Matrix([[1,0]])
    return M
def check(M):
    # u,v real; explicitly extract real/imaginary parts as polynomial coefficients.
    for row,w in ((3,u+1+s.I*v),(5,u+s.I*(v+1))):
        z=s.Poly(s.expand(w**4),u,v)
        assert s.expand(M[row,0]+sum(s.im(c)*u**i*v**j for (i,j),c in z.terms())/4)==0
        assert s.expand(M[row,1]-sum(s.re(c)*u**i*v**j for (i,j),c in z.terms())/4)==0
    J=(M*s.Matrix([a,b])).jacobian([u,v])
    H=u+v+1;C=u*u+v*v+u+v
    assert s.cancel(J[[3,5],:].det()+(a*a+b*b)*H*(3*C*C-H*H))==0
    return J
if __name__=='__main__':
    M=static_reduced();check(M)
    print('paired odd rows (-b,a), a=(1+x)^2 A,b=(1+x)^2 B')
    print('B_y=Re[(b+i a)(w+1)^4]/4, B_z=Re[(b+i a)(w+i)^4]/4, w=u+i v (a,b real; extend linearly to complex)')
    print('Jacobian determinant of two unpaired odd rows = -(a^2+b^2) H (3 C^2-H^2), H=u+v+1,C=u^2+v^2+u+v')
    print('only real exceptional curves: H=0 or 3 C^2=H^2; south pole x=-1 separate')

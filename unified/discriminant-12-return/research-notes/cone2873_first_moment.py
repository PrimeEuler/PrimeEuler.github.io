"""Exact polynomial first retarded moment and rational quotient norms.
No numerical quadrature or floating bound used for Lipschitz constants."""
import sympy as s
from math import isqrt
from cone2848_oblique_transfer import oblique
from cone2854_inverse_map import high
import numpy as np
D,l,x,y,z=s.symbols('D l x y z',real=True)
e=s.symbols('e:5',real=True)
k=s.Matrix([x,y,z]);E=s.Matrix([[e[0],e[1],e[3]],[e[1],e[2],e[4]],[e[3],e[4],-e[0]-e[2]]])
P=s.Matrix([(D*D-1)/2,D,0]);U=s.Matrix([-1,0,0]);r=(D*D+1)/2;a=5-P[0]
def moments():
    K=r+k.dot(P);X=-l*P;t=6+r*l;u=t-k.dot(X)
    alpha=2*K*z*X.dot(E*P)-K*K*(E*X)[2]
    beta=K*K*z*(-X.dot(E*X))/2
    f0=(1-l)*alpha;f1=(1-l)*(alpha*u+beta)
    X=-P+a*l*U;t=6+r+a*l;u=t-k.dot(X);sig=1-k.dot(U)
    alpha=-2*sig*z*X.dot(E*U)-sig**2*(E*X)[2]
    beta=sig**2*z*(-X.dot(E*X))/2
    f0-=a*a*l*alpha;f1-=a*a*l*(alpha*u+beta)
    def integ(f):
        q=s.Poly(f,l,D,x,y,z,*e)
        return s.Poly.from_dict({m:s.Rational(0) for m in []},(D,x,y,z,*e)) if q.is_zero else s.Poly(sum(c*s.prod(g**p for g,p in zip((D,x,y,z,*e),m[1:]))/(m[0]+1) for m,c in q.terms()),D,x,y,z,*e)
    return integ(f0),integ(f1)
def gram(n):
    # G_ij=inner product after whitened projection; signed pairs,
    # even/odd independently residualize q^p vs {1,q}.
    q=list(range(2,8));Gs=s.zeros(n+1)
    for parity in [0,1]:
        W=s.diag(*[s.Rational(2*d**parity,2+(11-d)**2+(d+1)**2) for d in q])
        A=s.Matrix([[1,d] for d in q]);B=s.eye(6)-A*(A.T*W*A).inv()*A.T*W
        for i in range(parity,n+1,2):
            vi=B*s.Matrix([d**((i-parity)//2) for d in q])
            for j in range(parity,n+1,2):
                vj=B*s.Matrix([d**((j-parity)//2) for d in q])
                Gs[i,j]=(vi.T*W*vj)[0]
    return Gs
def ceil_sqrt(r,den=1000):
    r=s.Rational(r);assert r>=0
    n=int(r.p)*den*den;d=int(r.q)
    a=isqrt(n//d)
    if a*a*d<n:a+=1
    return s.Rational(a,den)
def bounds(poly):
    n=poly.degree(D);G=gram(n);blocks={}
    for powers,c in poly.terms():
        j=powers[0];m=powers[1:4];es=powers[4:];assert sum(es)==1
        i=es.index(1)
        blocks.setdefault(m,s.zeros(n+1,5))[j,i]+=c
    totals=[s.Rational(0),s.Rational(0)]
    for m,B in blocks.items():
        h=ceil_sqrt(s.trace(B.T*G*B));totals[0]+=h;totals[1]+=sum(m)*h
    return n,len(blocks),totals
if __name__=='__main__':
    f0,f1=moments()
    # Independent static high coefficients agree exactly.
    hh=high(k,E)
    for j,h in zip((4,5),hh):
        assert s.expand(s.Poly(f0.as_expr(),D).coeff_monomial(D**j)-h/12)==0
    print('static and derivative moment degree/blocks/L_E,L_k',bounds(f0),bounds(f1),flush=True)
    # derivative -i first moment; direct finite difference diagnostic
    K=np.array([.3,.4,np.sqrt(.75)]);En=np.array([[.7,-.2,.3],[-.2,-.4,.1],[.3,.1,-.3]])
    fn=s.lambdify((D,x,y,z,*e),f1.as_expr(),'numpy')
    vals=[En[0,0],En[0,1],En[1,1],En[0,2],En[1,2]]
    worst=0.
    for d in (-2.1,1.7,2.4):
        w=1e-6;got=(oblique(d,w,K,En)-oblique(d,-w,K,En))/(2*w)
        want=-1j*fn(d,*K,*vals)
        worst=max(worst,abs(got-want))
    print('finite difference max first moment discrepancy',worst);assert worst<1e-6

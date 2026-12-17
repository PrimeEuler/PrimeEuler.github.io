"""Rational screened jet controls, above-cutoff initial source transform,
26-direction contraction of matched data. Requires cones 2671, 2684–2686.
"""
import itertools,json,sys
import sympy as sp
import numpy as np
from numpy.polynomial.legendre import leggauss
import cone2671_local_solid as poly
from cone2684_screened_weyl import local_exact
from cone2685_initial_screened import initial,fhat
Q=sp.Rational
I=sp.eye(3)
def stf(M):return M-sp.trace(M)/3*I
def jets():
    for q0 in itertools.product(range(-2,3),repeat=3):
        q=sp.Matrix(q0);L=q.dot(q);H=stf(q*q.T)
        D=lambda M:stf(q*(M*q).T+(M*q)*q.T)
        T=sp.Matrix([[Q(3,7),Q(2,5),Q(-1,3)],[Q(2,5),Q(-5,3),Q(7,4)],[Q(-1,3),Q(7,4),Q(11,8)]])
        r=sp.trace(T);S=stf(T);r2=-3*q.dot(T*q);j1=3*T*q
        # J=i sqrt(3) F; r_s=-q.J, J_s=3Tq.
        U2=-18*S;U3=72*S
        A=3*H*r/(1+L)
        B=-6*H*r/(1+L)+(D(U2)+6*stf(q*j1.T+j1*q.T))/(4+3*L)-H*(q.dot(U2*q)/2+3*q.dot(j1))/((1+L)*(4+3*L))
        C=H*(12*r+3*r2-q.dot(U2*q)/2)/(1+L)+(D(U3)-24*stf(q*j1.T+j1*q.T))/(4+3*L)-H*(q.dot(U3*q)/2-12*q.dot(j1))/((1+L)*(4+3*L))
        assert B==-A and C==-L*A
    print('exact screened jet checks: 125/125 modes incl homogeneous')
    R,x,y,z,s=poly.R,poly.x,poly.y,poly.z,poly.s
    chi=(1-x*x)**3*(1-y*y/4)**3*(1-z*z)**3
    E0=[poly.diff(chi,1)/10,-poly.diff(chi,0)/10,R.zero]
    E=[poly.evolve(p) for p in E0];B=[-poly.evolve(p,1) for p in poly.curl(E0)]
    M=poly.stf([[-E[i]*E[j]-3*B[i]*B[j] for j in range(3)] for i in range(3)])
    toQ=lambda v:Q(int(v.numerator),int(v.denominator))
    S2=sp.Matrix([2*toQ(poly.center(M[i][i]).get(2,0)) for i in range(3)])
    LS=sp.Matrix([toQ(poly.center(-poly.lap(M[i][i])).get(0,0)) for i in range(3)])
    AM=poly.A(M);AS=sp.Matrix([toQ(poly.center(AM[i][i]).get(0,0)) for i in range(3)])
    # (U+U_s)'' = U''+U''' =54 S; S0 center vanishes.
    loc=-3*S2-18*LS+12*AS
    den=sp.diag(Q(36,100),Q(225,10000),0);jet=3*stf(den).diagonal().T
    const=Q(3,2)*(loc+jet)
    assert tuple(const)==(Q(243,800),Q(243,50),-Q(4131,800))
    print('Sss, LS, AS, local_ss, screened Hessian, Wtt_nonlocalfree',*[tuple(x) for x in (S2,LS,AS,loc,jet,const)])
    # exact combined physical stress numerator series in epsilon=t-1
    mom,b=poly.moments();V=poly.coeffs(mom,4);e=sp.Symbol('e');u=sp.log(1+e)
    B2=3*sum(toQ(c)*u**m for m,c in b.items())**2
    P=[sp.series((1+e)**-3*sum(toQ(c)*u**j for j,c in enumerate(V[i]))+3*B2*(1+e)**-4*[1,1,-2][i],e,0,5).removeO().expand() for i in range(3)]
    p2=sp.Matrix([v.coeff(e,2) for v in P]);p3=sp.Matrix([v.coeff(e,3) for v in P]);p4=sp.Matrix([v.coeff(e,4) for v in P]);assert p3==-5*p2
    n4=(p2.dot(p4))/p2.dot(p2)
    W0,_=initial(2048);W2=12*W0+np.array(const,dtype=float).ravel();w=np.linalg.norm(W0);p=float(W0@W2/w**2);c=np.linalg.norm(np.array(p2,dtype=float))/2/w
    # denominator norm = w [1-3e + p/2 e²+o(e²)]
    # D = c e² [1-2e + (n4-6-p/2)e²+o(e²)]
    print('P2,P3,P4,n4',tuple(p2),tuple(p3),tuple(p4),n4)
    print('W0,W2,p,c,c4rel,c4',W0,W2,p,c,float(n4)-6-p/2,c*(float(n4)-6-p/2))

def angular(log):
    dirs=[];ws=[]
    for k in itertools.product((-1,0,1),repeat=3):
        d=sum(v*v for v in k)
        if d: dirs.append(np.array(k)/np.sqrt(d));ws.append([None,1/21,4/105,9/280][d])
    n=np.array(dirs);w=np.array(ws);assert abs(w.sum()-1)<1e-15
    rows=[json.loads(l) for l in open(log) if l.startswith('{')];rows=[r for r in rows if r['N']==96 and r['t']>1];lx=local_exact([r['t'] for r in rows])
    for r in rows:
        t=r['t'];P=lx[t][1]+lx[t][2];W=np.array(r['match2']);a=n*n@P;b=n*n@W
        dp=np.sqrt(np.sum(w*a*a)/np.sum(w*b*b))/2
        assert abs(dp-r['D2'])<1e-13
        print('angular',t,dp,'err',abs(dp-r['D2']),'W cubic err',abs(np.dot(w,b**3)-8/105*np.sum(W**3)))
    q=np.arange(97)/2;z,w=leggauss(160)
    for a in (1,2):
        f=a/(4*np.pi)*(np.cos(q[:,None]*a*z)@(w*(1-z*z)**3))
        exact=fhat(3,a,q);assert max(abs(f-exact))<1e-14
        print('GL160 vs analytic Bessel transform',a,max(abs(f-exact)))
if __name__=='__main__':jets();angular(sys.argv[1])

"""Four axial readouts cancel independent launch slope and two mirror
angular kicks, plus common axial translation. Readout frames assumed
calibrated; arbitrary independent detector offsets/slopes not nulled.
"""
import sympy as s
import numpy as np
from cone2838_ppwave_axial import geom,column,Eplus,Ecross,gn,gw
a,r=s.symbols('a r',positive=True)
# [focus displacement, exit displacement, exit slope, focus slope]
N=s.Matrix([[a+r,r,0,1],[2*a+2*r,a+2*r,a,1],[1,1,1,0],[1,1,0,0]])
w=s.Matrix([[-1,1,-a,-r]])
assert N.rank()==3 and w*N==s.zeros(1,4)
assert N[:3,:3].det()!=0
print('N rank',N.rank(),'3-readout tilt determinant',s.factor(N[:3,:3].det()),'four-readout tilt-null row',w)
D,h,L,A,B,t=s.symbols('D h L A B t',real=True)
p=h*(D*D-1);r0=h*(D*D+1);a0=L-p
P=s.Matrix([p,2*h*D]);S=s.Matrix([L,2*h*D]);U=s.Matrix([-1,0]);V=-P/r0
E=s.Matrix([[A,B],[B,-A]])
def F(X):return -(X.T*E*X)[0]
# Static slope at point X relative launch is F(X)-F(S).
zz=s.integrate(F(t*V)-F(S),(t,0,r0))+s.integrate(F(-P+t*U)-F(S),(t,0,a0))
C=s.factor(zz+r0*F(S)) # subtract r*focus slope=-r*F(S), exit slope=0: zz+r*F(S)
print('static C plus:',s.factor(s.diff(C,A)))
print('static C cross:',s.factor(s.diff(C,B)))
# independent acceleration quadrature of C. Fpartial_t=-iw F.
def integral(D,w,E):
    S,P,U,V,a,r=geom(D)
    ans=0j
    for O,n,ll,off,weight in ((np.zeros(2),V,r,a+r,lambda x:r-x),(-P,U,a,a+2*r,lambda x:-x)):
        ss=ll*(1+gn)/2;X=O+ss[:,None]*n;tt=off+ss
        f=-np.einsum('ij,jk,ik->i',X,E,X)
        grad=-2*X@E@n
        acc=(grad-.5j*w*f)*np.exp(-1j*w*tt)
        ans+=ll/2*(gw@(weight(ss)*acc))
    return ans
if __name__=='__main__':
    rng=np.random.default_rng(2840)
    worst=0.;worst_cancel=0.
    # normalized lengths, slopes scaled by h for equal length noise
    # C weights on [z_f,z_e,h*p_e,h*p_f], i.e. (-1,1,-a/h,-r/h).
    for omega in (0.,.002,.02,.1,.4):
        rows=[];noise=[]
        for Dval in tuple(np.sqrt(np.arange(2.,8.)))+tuple(-np.sqrt(np.arange(2.,8.))):
            S,P,U,V,aa,rr=geom(Dval)
            W=np.array([-1.,1.,-aa,-rr])
            M=np.array(N.subs({a:aa,r:rr})).astype(float)
            n=rng.normal(size=4)+1j*rng.normal(size=4)
            cur=np.column_stack((column(Dval,omega,Eplus),column(Dval,omega,Ecross)))
            cc=W@cur;true=np.array([integral(Dval,omega,Eplus),integral(Dval,omega,Ecross)])
            err=np.max(abs(cc-true));worst=max(worst,err)
            mix=np.array([.37-1j,.24+.5j]);out=W@(cur@mix+M@n)
            worst_cancel=max(worst_cancel,abs(out-cc@mix))
            rows.append(cc);noise.append(np.linalg.norm(W*np.array([1.,1.,2.,2.])))
            if omega==0.:
                exact=np.array([float(s.diff(C,f).subs({D:Dval,h:.5,L:5})) for f in (A,B)])
                assert np.max(abs(exact-cc))<1e-10
        rows=np.array(rows);noise=np.array(noise);wh=rows/noise[:,None]
        # only for equal independent z and h*angle noise per ray
        sv=np.linalg.svd(wh,compute_uv=False);norm=np.linalg.norm(wh,axis=0)
        print('omega',omega,'D=2 C plus/cross',rows[2], 'whitened singular values',sv,'estimator noise gain',1/norm)
        assert np.min(sv)>1
    print('max integral error',worst,'max synthetic arbitrary tilt/launch/translation cancellation error',worst_cancel)
    assert worst<1e-10 and worst_cancel<1e-10
    # Free independent z offsets in focal and exit readout frames span C;
    # angle offsets add further nuisance. No universal alignment immunity.
    assert w*s.Matrix([0,1,0,0])==s.Matrix([[1]])

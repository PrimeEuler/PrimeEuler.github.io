"""Variable-projection inversion of static six coefficients; exact/global
ambiguity checks. All noise gains under illustrative weights only."""
import numpy as np
from scipy.optimize import least_squares
from cone2854_inverse_map import weighted,design,basis,weights
rng=np.random.default_rng(2855)
def direction(a):return basis(*a)[0]
def angle(k,l):return np.rad2deg(np.arccos(np.clip(k@l,-1,1)))
def residual(a,y):
    M=weighted(*a);amp=np.linalg.lstsq(M,y,rcond=None)[0];r=M@amp-y
    return np.r_[r.real,r.imag] if np.iscomplexobj(y) else r
def fit(y,seeds):
    sol=[]
    for a in seeds:
        k=least_squares(lambda x:residual(x,y),a,xtol=1e-11,gtol=1e-11,ftol=1e-11,max_nfev=80)
        d=direction(k.x);err=np.linalg.norm(k.fun)/np.linalg.norm(y)
        if not any(angle(d,dd)<1e-3 for _,dd in sol):sol.append((err,d))
    return sorted(sol,key=lambda t:t[0])
def seedlist(n=48):
    z=np.linspace(-.98,.98,n)
    return np.column_stack([np.arccos(z),2*np.pi*np.mod(np.arange(n)*(np.sqrt(5)-1)/2,1)])
if __name__=='__main__':
    cases=[(.61,.83,np.array([.8,-.6])),(1.2,2.4,np.array([.29,.94])),
           (2.2,4.1,np.array([.8,.6])),(0.,0.,np.array([1.,0.])),
           (.61,.83,np.array([.8+.2j,-.6+.7j])),(1.2,2.4,np.array([.29+.3j,.94-.7j])),
           (0.,0.,np.array([1.+0j,1j]))]
    for th,ph,a in cases:
        y=weighted(th,ph)@a;fs=fit(y,seedlist());k0=direction((th,ph))
        zeros=[(err,angle(k,k0),k) for err,k in fs if err<1e-7]
        bestwrong=min([err for err,k in fs if angle(k,k0)>1e-2],default=np.inf)
        print('case theta phi amp',th,ph,a,'exact numerical fits',zeros,'best other minimum',bestwrong,flush=True)
        assert min(err for err,ang,k in zeros)<1e-8
    # Circular/elliptical quadrature with static transfer: real+imag matrix
    # rank2 determines the output subspace. Antipodal axes intersect only in
    # one dimension, hence independent quadratures reject that ambiguity.
    for amp in ([1.,0.],[1.,1j]):
        y=weighted(0,0)@amp;M=weighted(np.pi,0);err=np.linalg.norm(M@np.linalg.lstsq(M,y,rcond=None)[0]-y)/np.linalg.norm(y)
        print('north to south',amp,'relative residual',err)

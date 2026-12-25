"""Sample and minimize direction-plane separation; no global certificate."""
import numpy as np
from scipy.spatial import cKDTree
from scipy.optimize import least_squares,minimize
from cone2854_inverse_map import design,weighted,basis
from cone2855_inverse_numeric import seedlist
rng=np.random.default_rng(2862)
def k(a):return basis(*a)[0]
def proj(a,weight=False):
    M=(weighted if weight else design)(*a)
    Q=np.linalg.qr(M)[0]
    return Q@Q.T
def jac(a,weight=False,h=1e-5):
    # normalized spherical tangent plane by moving direction in two orthogonal directions
    ka,E=basis(*a);th,ph=a
    t=np.array([np.cos(th)*np.cos(ph),np.cos(th)*np.sin(ph),-np.sin(th)])
    w=np.array([-np.sin(ph),np.cos(ph),0])
    def ang(k):return np.array([np.arctan2(np.hypot(k[0],k[1]),k[2]),np.arctan2(k[1],k[0])])
    return np.column_stack([((proj(ang(ka*np.cos(h)+v*np.sin(h)),weight)-proj(ang(ka*np.cos(h)-v*np.sin(h)),weight))/(2*h)).ravel() for v in (t,w)])
def dist(a,b,weight=False):
    return np.linalg.norm(proj(a,weight)-proj(b,weight))
def ratio(x,weight=False):
    den=np.linalg.norm(k(x[:2])-k(x[2:]))
    if den<1e-6:return 10
    return dist(x[:2],x[2:],weight)/den
if __name__=='__main__':
    A=seedlist(12000);K=np.array([k(a) for a in A])
    for weight in (False,True):
        ps=np.array([proj(a,weight).ravel() for a in A])
        # nearest projected planes sufficiently separated on sphere
        dd,ii=cKDTree(ps).query(ps,k=40)
        chord=np.linalg.norm(K[ii]-K[:,None],axis=2)
        rat=np.divide(dd,chord,out=np.full_like(dd,np.inf),where=chord>1e-7)
        best=np.unravel_index(np.argmin(rat),rat.shape)
        a,b=best[0],ii[best]
        print('weighted',weight,'grid ratio minimum among 39 nearest',rat[best],'chord',chord[best],flush=True)
        candidates=np.argsort(rat.ravel())[:1500];seeds=[]
        for v in candidates:
            i,j=np.unravel_index(v,rat.shape);x=np.r_[A[i],A[ii[i,j]]]
            if not any(np.linalg.norm(K[i]-k(y[:2]))<.15 and np.linalg.norm(K[ii[i,j]]-k(y[2:]))<.15 for y in seeds):seeds.append(x)
            if len(seeds)==20:break
        seeds+=list(np.hstack([A[rng.integers(len(A),size=40)],A[rng.integers(len(A),size=40)]]))
        fits=[minimize(lambda x:ratio(x,weight),x,method='Nelder-Mead',options={'maxiter':500,'xatol':1e-8,'fatol':1e-10}) for x in seeds]
        res=min(fits,key=lambda r:r.fun)
        print('min optimized ratio',res.fun,'directions',k(res.x[:2]),k(res.x[2:]),'chord',np.linalg.norm(k(res.x[:2])-k(res.x[2:])),flush=True)
        vals=[np.linalg.svd(jac(a,weight),compute_uv=False)[-1] for a in A[::4]]
        print('sample local projector tangent gain min',min(vals),'at',k(A[::4][np.argmin(vals)]),flush=True)

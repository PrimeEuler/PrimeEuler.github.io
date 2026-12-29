"""Numerical two-branch comparison; bracket a candidate transition, not a certified global crossing."""
from cone3014_retarded_branch import *
from scipy.optimize import minimize
def face(x,w):
    r=minimize(lambda x:sig(2,np.r_[x,1.],w)**2,x,method='Nelder-Mead',bounds=[(-2,2)]*3,options={'maxiter':350,'xatol':2e-9,'fatol':1e-19})
    return np.r_[r.x,1.],np.sqrt(r.fun),r.success
def inside(p,w):
    r=minimize(lambda x:sig(2,x,w)**2,p,method='Nelder-Mead',bounds=[(-2,2)]*3+[(0,1)],options={'maxiter':450,'xatol':2e-9,'fatol':1e-19})
    return r.x,np.sqrt(r.fun),r.success
if __name__=='__main__':
    ws=[.005,.006,.007,.008,.009,.010,.011,.012,.013,.014,.015]
    p=np.array([.0736853184,-.0827546242,-.8252327458,1.]);q=np.array([.130311794,-.043226712,-1.083257706,.909065368])
    A={};B={}
    for w in ws:
        p,v,ok=face(p[:3],w);A[w]=(p.copy(),v,ok)
    for w in ws[::-1]:
        q,v,ok=inside(q,w);B[w]=(q.copy(),v,ok)
    for w in ws:
        p,a,ok=A[w];q,b,ok2=B[w]
        print('omega',w,'face',a,'interior-seeded',b,'diff',a-b,'t_int',q[3],'t_sep_degrees',np.rad2deg(2*np.arccos((q[3]+1)/2)),'q_face',*p,'q_int',*q,'converged',ok,ok2,flush=True)

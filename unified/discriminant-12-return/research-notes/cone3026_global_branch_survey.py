"""Seeded numerical global search at the certified crossing; not interval coverage."""
from cone3014_retarded_branch import *
from scipy.stats import qmc
from multiprocessing import Pool
from scipy.optimize import minimize
from pathlib import Path
import re,ast
W=.00688403902631572
# 8-point quadrature sufficient as a numerical proposal at this tiny frequency.
setup(8)
def scan(job):
    j,p=job
    return sig(j,p,W),j,p
def opt(job):
    j,p=job
    r=minimize(lambda x:sig(j,x,W)**2,p,method='Nelder-Mead',bounds=[(-2,2)]*3+[(-1,1)],options={'maxiter':500,'xatol':1e-8,'fatol':1e-18})
    return np.sqrt(r.fun),j,r.x,r.success
def reprcanon(j,q):
    a=np.insert(q[:3],j,1.)
    k=int(np.argmax(abs(a)))
    if k in [1,3]:
        w,x,y,z=a;a=np.array([-x,w,z,-y]);k=int(np.argmax(abs(a)))
    # k at most sign pair, exact tie practically absent.
    if k not in [0,2]:return j,q
    return k,np.r_[np.delete(a/a[k],k),q[3]]
if __name__=='__main__':
    jobs=[]
    for j in (0,2):
        z=qmc.Sobol(4,scramble=True,seed=3026+j).random_base2(12)*2-1
        jobs.extend((j,p) for p in z)
        z=qmc.Sobol(3,scramble=True,seed=3030+j).random_base2(11)*2-1
        jobs.extend((j,np.r_[p,1.]) for p in z)
        z=qmc.Sobol(4,scramble=True,seed=3034+j).random_base2(11)*2-1
        z[:,3]=1-(z[:,3]+1)**2/16
        jobs.extend((j,p) for p in z)
    print('samples',len(jobs),'frequency',W,flush=True)
    with Pool(7) as pool:
        vals=pool.map(scan,jobs,chunksize=50)
        vals.sort(key=lambda z:z[0]);print('best sampled gains',[(a,j,p.tolist()) for a,j,p in vals[:8]],flush=True)
        # choose low distinct seeds in each chart, not only numerically best cluster.
        seeds=[]
        for v,j,p in vals:
            if len(seeds)>=40:break
            if all(j!=k or np.linalg.norm(p-q)>.12 for k,q in seeds):seeds.append((j,p))
        rs=pool.map(opt,seeds,chunksize=1)
    rs.sort(key=lambda r:r[0]);clusters=[]
    for v,j,p,ok in rs:
        k,q=reprcanon(j,p)
        if all(k!=h or np.linalg.norm(q-r)>.015 for _,h,r,_ in clusters):clusters.append((v,k,q,ok))
    print('optimized seeds',len(rs),'converged',sum(r[3] for r in rs),'distinct clusters at tolerance .015',len(clusters),flush=True)
    for v,j,p,ok in clusters:
        print('cluster',v,'chart',j,'coordinates',*p,'converged',ok,flush=True)
    setup(24)
    for v,j,p,ok in clusters[:5]:
        print('24-node replay',sig(j,p,W),'delta',sig(j,p,W)-v,flush=True)
    print('Survey is not a lower bound and may miss narrow minima.')

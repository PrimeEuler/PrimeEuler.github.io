"""Deterministic numerical exploration only: not a global certificate."""
from pathlib import Path
import numpy as np
from scipy.stats import qmc
from scipy.optimize import minimize
from collections import defaultdict
import sys
raw=np.loadtxt(Path('cone2919_chart_coeffs.txt'),skiprows=1,dtype=np.int64)
E=raw[:,:4]
weights=np.sqrt([14648519/6953463036,2357973/285047695]*3+[14648519/(2*6953463036),2357973/285047695])
P=[raw[:,4:36].astype(float)*np.repeat(weights,4),raw[:,36:68].astype(float)*np.repeat(weights,4)]
def mon(x):
    a=np.asarray(x)
    powers=np.power(a[...,None,:],np.arange(9)[...,None])
    return np.prod(np.stack([powers[...,E[:,j],j] for j in range(4)],axis=-1),axis=-1)
def matrix(x,j):
    return (mon(x)@P[j]).reshape(*np.asarray(x).shape[:-1],8,4)/(64*(1+np.sum(np.asarray(x)[...,:3]**2,axis=-1))**4)[...,None,None]
# Analytic derivative via four reduced exponent tables.
Ed=[E.copy() for _ in range(4)]
for j in range(4):Ed[j][:,j]=np.maximum(0,E[:,j]-1)
def obj(x,j):
    pw=np.asarray(x)[None,:]**np.arange(9)[:,None]
    m=np.prod(np.stack([pw[E[:,k],k] for k in range(4)],axis=-1),axis=-1)
    D=1+x[:3]@x[:3];C=(m@P[j]).reshape(8,4)/(64*D**4)
    u,s,v=np.linalg.svd(C,full_matrices=False)
    sig=s[-1];grad=[]
    for k in range(4):
        e=Ed[k];md=np.prod(np.stack([pw[e[:,l],l] for l in range(4)],axis=-1),axis=-1)*E[:,k]
        d=(md@P[j]).reshape(8,4)/(64*D**4)
        if k<3:d-=8*x[k]*C/D
        grad.append(u[:,-1]@d@v[-1]/sig)
    return np.log(sig),np.array(grad)
def main():
    N=int(sys.argv[1]) if len(sys.argv)>1 else 15
    for j in range(2):
        X=2*qmc.Sobol(4,scramble=True,seed=2975+j).random_base2(N)-1
        X=np.concatenate([X,np.c_[X[:len(X)//4,:3],np.ones(len(X)//4)],np.c_[X[:len(X)//4,:3],-np.ones(len(X)//4)]])
        s=np.concatenate([np.linalg.svd(matrix(x,j),compute_uv=False)[:,-1] for x in np.array_split(X, max(1,len(X)//512))])
        print('chart',j*2,'samples',len(X),'sample min',s.min(),flush=True)
        ids=np.argsort(s);starts=[]
        for i in ids:
            if all(np.linalg.norm(X[i]-x)>.075 for x in starts):starts.append(X[i])
            if len(starts)==96:break
        rng=np.random.default_rng(2975+j);starts+=list(rng.uniform(-1,1,(32,4)))
        if j==1:starts += [np.array([.06719726,-.09435163,-.71401805,1.])]
        minima=[]
        for x in starts:
            z=minimize(obj,x,args=(j,),jac=True,method='L-BFGS-B',bounds=[(-1,1)]*4,options={'ftol':1e-13,'gtol':1e-8,'maxiter':400,'maxls':40})
            minima.append((np.exp(z.fun),z.x,z.success))
        clusters=[]
        for val,x,ok in sorted(minima,key=lambda y:y[0]):
            for c in clusters:
                if np.linalg.norm(x-c[1])<.005:
                    c[2]+=1;break
            else:clusters.append([val,x,1,ok])
        print('starts',len(starts),'successful',sum(z[2] for z in minima),'clusters',len(clusters),flush=True)
        for v,x,n,ok in clusters[:30]:
            print('minimum proposal %.12g'%v,'point',*(format(a,'.10g') for a in x),'count',n,'success',ok,flush=True)
if __name__=='__main__':main()

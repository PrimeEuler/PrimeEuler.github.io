"""Exact rational upper witness on the best global full weighted static floor.
Numerical search only proposes points/vectors; final inequality exact."""
from pathlib import Path
from fractions import Fraction as F
import numpy as np
from scipy.optimize import minimize
from math import sqrt
# Actual (not dyadic proxy) squared weights of raw rows.
gA=F(14648519,6953463036);gB=F(2357973,285047695)
w2=[gA,gB,gA,gB,gA,gB,gA/2,gB]
num=[3007,5960,3007,5960,3007,5960,2126,5960]
assert all(F(k,65536)**2<q<F(k+1,65536)**2 for k,q in zip(num,w2))
print('exact dyadic lower weights verified, fractional loss in squared weights',max(float(1-F(k,65536)**2/q) for k,q in zip(num,w2)))
path=Path('cone2919_chart_coeffs.txt');data=np.loadtxt(path,skiprows=1,dtype=np.int64)
exps=data[:,:4];P=[data[:,4:36],data[:,36:68]]
weights=np.sqrt(np.array(w2,float))
def mat(v,j):
    return (np.prod(np.power(v,exps),axis=1)@P[j]).reshape(8,4)/(64*(1+v[:3]@v[:3])**4)
def sv(v,j):return np.linalg.svd(weights[:,None]*mat(v,j),compute_uv=False)[-1]
rng=np.random.default_rng(2950)
seed=np.array([0.06653152,-0.09647885,-0.69710005,1.])
starts=[seed]+[np.clip(seed+rng.normal(0,.02,4),-1,1) for _ in range(12)]
best=(float('inf'),None,None)
for v in starts:
    opt=minimize(sv,v,args=(1,),method='Nelder-Mead',bounds=[(-1,1)]*4,options={'maxiter':2500,'xatol':1e-12,'fatol':1e-15})
    if opt.fun<best[0]:best=(opt.fun,opt.x,1)
print('numerical localized sigma upper estimate',best[0],'chart',2*best[2],'point',best[1])
def exact_witness(v,j,force_distinct=False):
    den=2**24;q=[F(round(float(x)*den),den) for x in v]
    if force_distinct and q[3]==1:q[3]=1-F(1,2**24)
    Q=np.array(q,float);a=np.linalg.svd(weights[:,None]*mat(Q,j))[2][-1];y=[F(round(float(x)*2**30),2**30) for x in a]
    # phi = exact polynomial evaluation at dyadic point.
    powers=[[x**i for i in range(9)] for x in q]
    mon=[powers[0][i]*powers[1][k]*powers[2][l]*powers[3][m] for i,k,l,m in exps]
    C=[sum((mon[i]*int(P[j][i,k]) for i in range(len(mon)) if P[j][i,k]),F(0)) for k in range(32)]
    D=1+sum(x*x for x in q[:3]);C=[v/(64*D**4) for v in C]
    Cy=[sum(C[i*4+k]*y[k] for k in range(4)) for i in range(8)]
    rr=sum(w*z*z for w,z in zip(w2,Cy))/sum(x*x for x in y)
    # exact rational upper: round up to next multiple 1e-9 from numeric proposal, verify.
    from math import ceil
    up=F(ceil(sqrt(float(rr))*10**9)+1,10**9);assert rr<up*up
    print('exact chart',2*j,'point',tuple(map(str,q)),'witness vector',tuple(map(str,y)))
    print('squared Rayleigh ratio approx',float(rr),'rigorous upper',up,float(up),'distinct directions',q[3]<1)
    return up
exact_witness(best[1],best[2]);exact_witness(best[1],best[2],True)

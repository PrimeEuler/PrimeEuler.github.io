"""Numerical optimization near unresolved frontier; non-certifying."""
from cone2916_compact_secant import build_symbolic,evalC
import sympy as s
import numpy as np
from scipy.optimize import minimize
from pathlib import Path
a,C=build_symbolic();f=s.lambdify(a,C,'numpy',cse=True)
data=Path('cone2925_targeted_rank_results.txt').read_text().splitlines()
chart=None;best=(np.inf,None,None)
def objective(p,j):return np.linalg.svd(evalC(f,j,p),compute_uv=False)[-1]
for ln in data:
 if ln.startswith('unresolved task'):chart=int(ln.split()[4])
 if not ln.startswith('box '):continue
 P=np.array([float.fromhex(v) for v in ln.split()[2:6]]);P[3]=(1+P[3])/2
 q=minimize(objective,P,args=(chart,),method='Nelder-Mead',bounds=[(-1,1)]*3+[(0,1)],options={'maxiter':3500,'xatol':1e-13,'fatol':1e-14})
 if q.fun<best[0]:best=(q.fun,q.x,chart)
print('frontier-seeded best numerical sigma',best[0],'c-coordinate',best[1],'chart',best[2])
print('numerical upper bound on global infimum only; no collision or positive lower certificate')

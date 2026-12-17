"""Matched initial screened Weyl jets; read archived JSON lines or rerun.
R'(0)=-R(0), R''(0)=-|q|² R(0) modewise.
Second matching based on the exact initial local Maxwell density Hessian.
"""
from cone2684_screened_weyl import AnalyticSource,stf
from cone2685_initial_screened import initial
import numpy as np
import sys,json
def match(logpaths, J=2048):
    W0,err=initial(J);R0=2/3*W0
    T0=3*stf(np.array([.36,.0225,0.]))
    for path in logpaths:
        rows=[json.loads(l) for l in open(path) if l.startswith('{')]
        base=next(x for x in rows if x['t']==1)
        N=base['N'];src=AnalyticSource(N)
        r,*_=src.src(0)
        Tn=-3*stf(np.sum(r*src.q**2*src.phase,axis=(-3,-2,-1)).real)
        d0=R0-np.array(base['residual']);d2=T0-Tn
        for row in rows:
            t=row['t'];s=np.log(t);w=np.array(row['corrected'])
            w1=w+1.5/t**3*d0
            w2=w1+1.5/t**3*s*s*d2/2
            n1=np.linalg.norm(w1);n2=np.linalg.norm(w2);Pnorm=2*row['D']*row['norm']
            print(json.dumps(dict(N=N,m=row['m'],t=t,match1=w1.tolist(),match2=w2.tolist(),
                norm1=float(n1),norm2=float(n2),D1=float(Pnorm/(2*n1)),D2=float(Pnorm/(2*n2)),
                density_jet_ret=Tn.tolist(),density_jet_exact=T0.tolist())),flush=True)
if __name__=='__main__':match(sys.argv[1:])

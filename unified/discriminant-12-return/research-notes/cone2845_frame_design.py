"""Static shared-reference estimator design at fixed six distinct |D|.
Grid enumeration of selected geometry; no physical noise or sensitivity.
"""
import numpy as np
from itertools import combinations
from cone2833_disk_modes import h,L
def gains(q):
    q=np.asarray(q);a=L-h*(q-1);r=h*(q+1)
    N=np.sqrt(2+(a/h)**2+(r/h)**2)
    # +/- pair, independent equal variance per length/h-angle readout.
    # C signal surviving rigid frame projection top q² coefficient 2h³/3.
    out=[]
    for f in (np.ones_like(q),np.sqrt(q)):
        w=np.sqrt(2)*f/N
        X=w[:,None]*np.column_stack([np.ones(len(q)),q])
        y=w*q*q*2*h**3/3
        v=y-X@np.linalg.lstsq(X,y,rcond=None)[0]
        out.append(np.linalg.norm(v))
    return np.array(out)
if __name__=='__main__':
    old=np.arange(2.,8.)
    broad=np.linspace(1.25,10.75,6)
    print('old q',old,'gains',gains(old),'inverse',1/gains(old))
    print('span q',broad,'gains',gains(broad),'inverse',1/gains(broad))
    # exact grid optimum under selected min gap .5, 6 distinct q.
    # chosen margins D²>=1.25 and a>=.125 (length units).
    cand=np.arange(1.25,10.751,.5);best=(0.,None,None);count=0
    for q in combinations(cand,6):
        g=gains(q);objective=min(g);count+=1
        if objective>best[0]:best=(objective,q,g)
    q=np.array(best[1]);g=best[2]
    print('grid tested',count,'maximin q',q,'gains',g,'inverse',1/g,'improvement vs old',g/gains(old))
    assert count==38760 and min(g)>min(gains(old))
    # distinct sample count matters; two q magnitudes span nuisance in each parity.
    assert max(gains([2,7]))<1e-13

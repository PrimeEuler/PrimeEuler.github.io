import numpy as np
from math import pi
from scipy.optimize import minimize_scalar
q=np.array([11,7,5,1,5,7,11]); X=np.array([-5,-3,-2,0,2,3,5]); w=1/q; w/=w.sum()
b=.05

def waveform(a,weights,paired):
    t=a*X/5
    edges=list(zip(t,2*weights))
    edges+=list(zip(pi+t,-2*weights)) if paired else [(pi,-2.)]
    return sorted(edges)

def coeff(edges,r):
    return sum(d*np.exp(-1j*r*t) for t,d in edges)/(2j*pi*r)

def rate(edges,r,O):
    v=-1.; M=np.eye(2)
    for i,(t,d) in enumerate(edges):
        v+=d; end=edges[i+1][0] if i+1<len(edges) else edges[0][0]+2*pi
        k=1+b*v; h=r*np.sqrt(k); c=np.cos(h*(end-t)/O); s=np.sin(h*(end-t)/O)
        M=np.array([[c,s/np.sqrt(k)],[-s*np.sqrt(k),c]])@M
    assert abs(np.linalg.det(M)-1)<1e-10
    return np.arccosh(max(1.,abs(np.trace(M)/2)))*O/(2*pi)
for a in [pi/12,pi/6,pi/3]:
 for name,weights in [('V4',w),('uniform',np.ones(7)/7)]:
  for paired in [False,True]:
   e=waveform(a,weights,paired)
   for r in range(1,24):
    S=np.dot(weights,np.cos(r*a*X/5)); expected=(S-(-1)**r)/(2j*pi*r)*2 if not paired else S*(1-(-1)**r)/(1j*pi*r)
    assert abs(coeff(e,r)-expected)<1e-13
   print('case',round(a/pi,6),name,paired,'scaled',np.round([pi*r*abs(coeff(e,r))/2 for r in [1,2,3,5,7,11]],6),'growth',np.round([rate(e,r,2) for r in [1,3,5,7,11]],8))
print('square',np.round([rate([(0,2),(pi,-2)],r,2) for r in [1,3,5,7,11]],8))
print('PASS')

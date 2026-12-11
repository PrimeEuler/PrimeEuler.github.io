import numpy as np
from math import sqrt
# surfaces (focus x, sign, focal parameter, min y, max y)
def trace(beta,scale,y):
 g=(1+beta)/2; f=(1-beta)/2; r=f/g
 surfaces=[(0,1,g,.08,.32),(0,-1,f,-.32*r,-.08*r),(4,1,scale*f,-.32*r,-.08*r),(4,-1,scale*g,.08,.32)]
 p=np.array([-3.,y]); d=np.array([1.,0.]); length=0.; hits=[]
 for _ in range(5):
  candidates=[]
  for i,(c,sg,a,lo,hi) in enumerate(surfaces):
   # x=c+sg*(a-y²/(4a))
   coeff=[sg*d[1]**2/(4*a),d[0]+sg*p[1]*d[1]/(2*a),p[0]-c-sg*a+sg*p[1]**2/(4*a)]
   for t in np.roots(np.trim_zeros(coeff,'f')):
    if abs(t.imag)<1e-9 and t.real>1e-8:
     q=p+t.real*d
     if lo-1e-9<=q[1]<=hi+1e-9:candidates.append((t.real,i,q))
  end=(7-p[0])/d[0] if d[0]>0 else np.inf
  if not candidates or min(candidates,key=lambda z:z[0])[0]>end:
   assert np.isfinite(end) and end>0
   length+=end;p=p+end*d;break
  t,i,q=min(candidates,key=lambda z:z[0]);length+=t;p=q;hits.append(i)
  c,sg,a,lo,hi=surfaces[i]; n=np.array([1.,sg*p[1]/(2*a)]);n/=np.linalg.norm(n);d=d-2*np.dot(d,n)*n
 assert hits==[0,1,2,3],hits
 assert np.max(abs(d-[1,0]))<1e-10
 assert abs(p[1]-y)<1e-10
 assert abs(length-10-2*(g+f)*(1+scale))<1e-10
 return length-10
if __name__=='__main__':
 for beta in [0,.25,.315,.5,.7]:
  for scale in [.5,1.]:
   for y in np.linspace(.081,.319,31):trace(beta,scale,y)
   print(beta,scale,trace(beta,scale,.2))
 print('PASS 310 rays')

import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import minimize_scalar
X=np.array([-5,-3,-2,0,2,3,5]); w=1/(1+2*abs(X)); w/=sum(w)
alpha=np.pi/5; b=.1
angles=np.arcsin(X/(1+abs(X))); clocks={'linear':alpha*X/5,'angle':alpha*angles/angles[-1],'raw_angle':angles}
# Sharp staircase, exact propagator in (x,p/r); start before first edge.
def mat(t,r,O,paired=False):
 e=sorted(list(zip(t,2*w))+(list(zip(np.pi+t,-2*w)) if paired else [(np.pi,-2.)])); M=np.eye(2); f=-1.
 for i,(a,d) in enumerate(e):
  f+=d; end=e[i+1][0] if i+1<len(e) else e[0][0]+2*np.pi
  k=np.sqrt(1+b*f); c=np.cos(r*k*(end-a)/O); s=np.sin(r*k*(end-a)/O); M=np.array([[c,s/k],[-k*s,c]])@M
 assert abs(np.linalg.det(M)-1)<1e-10
 return M
print('angles',angles,'normalized',angles/angles[-1])
for name,t in clocks.items():
 for r in [1,2,3,4,5,7,11]:
  M=mat(t,r,2); mu=np.log(max(abs(np.linalg.eigvals(M))))/np.pi
  grid=np.linspace(1.97,2.03,121); vals=[np.log(max(abs(np.linalg.eigvals(mat(t,r,O)))))*O/(2*np.pi) for O in grid]; j=np.argmax(vals)
  print(name,r,'mu',mu,'scan',grid[j],vals[j])
# Autonomous equal seed energies, compare angular vs linear with common seed, and even seed rotated pi/4.
r=np.array([1,2,3,4,5,7,11.]); n=np.arange(1,81); I=4.
def run(t,phase,sigma,tol):
 S=np.cos(np.outer(n,t))@w; c=(S-(-1.)**n)/(1j*np.pi*n)*np.exp(-.5*(n*sigma)**2)
 def f(phi):
  z=c*np.exp(1j*n*phi); return 2*z.real.sum(),2*(1j*n*z).real.sum()
 def rhs(_,y):
  x,p=y[:7],y[7:14]; phi,P=y[14:16]; a=1+.5*(P/8-1); F,dF=f(phi); Q=np.dot(r*x,r*x); pd=-.5*b*a*a*dF*Q; work=-P/I*pd
  return np.r_[p,-r*r*a*a*(1+b*F)*x,P/I+a/16*(1+b*F)*Q,pd,max(work,0),max(-work,0)]
 th=np.where(r%2==0,phase,0); y0=np.r_[.1*np.cos(th)/(np.sqrt(7)*r),-.1*np.sin(th)/np.sqrt(7),0.,8.,0.,0.]
 sol=solve_ivp(rhs,(0,40),y0,method='DOP853',rtol=tol,atol=tol*.01,max_step=.06,t_eval=np.linspace(0,40,4001)); assert sol.success
 y=sol.y; x,p=y[:7],y[7:14]; phi,P=y[14:16]; F=np.array([f(v)[0] for v in phi]); a=1+.5*(P/8-1); E=.5*(p*p+(r[:,None]*a*x)**2*(1+b*F)); total=E.sum(0); j=total.argmax(); err=max(abs(total+P*P/8-8.005)); bal=max(abs(total-.005-y[16]+y[17])); assert err<1e-7 and bal<1e-7
 return np.r_[total[j],E[[1,3],j],E[[1,3]].max(axis=1),y[16:18,j],err,bal]
if __name__=='__main__':
 for name,phase,sigma in [('linear',0,.04),('angle',0,.04)]:
  a=run(clocks[name],phase,sigma,2e-10); z=run(clocks[name],phase,sigma,2e-12); assert max(abs(a[:7]-z[:7]))<2e-6; print('AUTO',name,phase,sigma,z,flush=True)
 print('PASS')

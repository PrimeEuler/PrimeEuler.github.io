import numpy as np
from scipy.integrate import solve_ivp
def A(u):return -.2*np.array([[np.cos(3*u),np.sin(3*u)],[np.sin(3*u),-np.cos(3*u)]])
def f(u):return np.array([.4*np.cos(u),-.3*np.sin(2*u)])
def run(tidal):
 def AA(u):return A(u) if tidal else np.zeros((2,2))
 def rhs(u,y,force):return np.r_[y[2:],AA(u)@y[:2]+force(u)]
 ts=np.linspace(0,1,201); zero=lambda u:np.zeros(2)
 kw=dict(t_eval=ts,rtol=1e-12,atol=1e-14)
 b=solve_ivp(lambda u,y:rhs(u,y,f),(0,1),np.zeros(4),**kw).y
 init=np.array([.2,-.1,.3,.1]); x=solve_ivp(lambda u,y:rhs(u,y,f),(0,1),init,**kw).y
 y=solve_ivp(lambda u,y:rhs(u,y,zero),(0,1),init,**kw).y
 def jac(u,y):return np.r_[y[4:],(AA(u)@y[:4].reshape(2,2)).ravel()]
 D=solve_ivp(jac,(0,1),np.r_[np.zeros(4),np.eye(2).ravel()],**kw).y[:4,-1].reshape(2,2)
 err=np.max(np.abs(x-b-y)); assert err<1e-10
 print(tidal, 'translation error',err,'det',np.linalg.det(D),'rotation',np.arctan2(D[1,0]-D[0,1],np.trace(D)))
if __name__=='__main__':
 for tidal in (False,True):run(tidal)

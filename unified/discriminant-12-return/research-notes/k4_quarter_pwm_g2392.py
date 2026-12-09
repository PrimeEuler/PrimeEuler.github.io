import numpy as np
from math import pi,sqrt,log
from numpy.linalg import eigvals,det,matrix_power

def M(k,t):
    w=sqrt(k); c=np.cos(w*t); s=np.sin(w*t)
    return np.array([[c,s/w],[-w*s,c]])

def result(b,d,N):
    lo,hi=1-b,1+b; ke=lo+d*(hi-lo)
    th=pi/(2*sqrt(ke)); tl=pi/(2*sqrt(lo)); dt=th/N
    cell=M(lo,(1-d)*dt/2)@M(hi,d*dt)@M(lo,(1-d)*dt/2)
    cycle=M(lo,tl)@matrix_power(cell,N)
    avg=M(lo,tl)@M(ke,th)
    rho=max(abs(eigvals(cycle))); ra=sqrt(ke/lo)
    assert abs(det(cycle)-1)<1e-9
    assert np.max(abs(avg-np.diag([-ra,-1/ra])))<1e-12
    if d==1: assert abs(rho-ra)<1e-12
    return rho,log(rho)/(th+tl),ra,log(ra)/(th+tl),np.max(abs(cycle-avg))

for b in [.05,.2,.4]:
    for d in [.25,.5,.75,1.]:
        for N in [1,4,16,64,256]:
            rho,mu,ra,mua,err=result(b,d,N)
            if N==256: assert err<2e-5
            if b==.2 or N==256: print(f'{b:.2f} {d:.2f} {N:3d} {rho:.10f} {mu:.10f} {ra:.10f} {mua:.10f} {err:.6g}')
print('PASS')

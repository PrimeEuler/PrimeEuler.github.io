"""Complex D continuation: argument-principle counts and migration of
simple real single-ray response zeros, in normal and oblique wave fields.
No claim that complex rays themselves propagate physically.
"""
import numpy as np
from scipy.optimize import root
from cone2848_oblique_transfer import basis,oblique
from cone2843_frame_frequency import coeffnum
from cone2838_ppwave_axial import Eplus,Ecross
def find(k,E,w,z):
    def f(q):
        c=oblique(q[0]+1j*q[1],w,k,E);return [c.real,c.imag]
    sol=root(f,[z.real,z.imag],tol=1e-11)
    zz=sol.x[0]+1j*sol.x[1]
    assert np.linalg.norm(f(sol.x))<1e-9
    return zz
def winding(k,E,w,center,R,N):
    zz=center+R*np.exp(2j*np.pi*np.arange(N+1)/N)
    f=np.array([oblique(z,w,k,E) for z in zz])
    # numerical argument principle via phase increments.
    step=np.angle(f[1:]/f[:-1])
    turns=step.sum()/(2*np.pi)
    return turns,np.min(abs(f)),np.max(abs(step))
if __name__=='__main__':
    k,Es=basis(0,0)
    # exact static raw response polynomial leading to accessible real roots.
    polys=[[1/12,0,-73/6,0,383/4],[1/12,0,-11/2,0,365/12,0]]
    for j,E in enumerate(Es):
        roots=np.roots(polys[j]);z0=next(z.real for z in roots if abs(z.imag)<1e-10 and 1<z.real<np.sqrt(11))
        deriv=np.polyval(np.polyder(polys[j]),z0)
        dz=1j*coeffnum(z0,1,(Eplus,Ecross)[j])/deriv
        print('polarization',j,'static physical positive root',z0,'root derivative at omega=0',dz)
        z=complex(z0)
        for w in (1e-4,.002,.02,.1):
            z=find(k,E,w,z)
            count,mn,st=winding(k,E,w,z,.10,256)
            count2,mn2,st2=winding(k,E,w,z,.10,512)
            assert abs(count-1)<1e-9 and abs(count2-1)<1e-9 and max(st,st2)<.1
            print('omega',w,'complex root',z,'residual',abs(oblique(z,w,k,E)),'winding',count2,'min boundary modulus',mn2)
            if w==1e-4:assert abs((z-z0)/w-dz)<.1
    # entire function: apparent D=±i poles not counted as singularities.
    k,Es=basis(.72,.43)
    for c in (1j,-1j):
        n,mn,st=winding(k,Es[0],.1,c,.05,512)
        print('near apparent direction pole',c,'winding',n,'min boundary modulus',mn,'max phase increment',st)
        assert abs(n)<1e-9 and mn>1

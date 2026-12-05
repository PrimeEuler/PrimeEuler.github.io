import numpy as np
from scipy.integrate import solve_ivp
# M=omega0=1, epsilon=.05; finite positive pump inertia
# state x,y,z,px,py,pz,phi,P

def rhs(t,v,I,e):
    x,y,z,px,py,pz,phi,P=v
    c,s=np.cos(phi),np.sin(phi)
    return [px,py,pz,-x-e*z*c,-y-e*z*s,-z-e*(x*c+y*s),P/I,e*z*(x*s-y*c)]

def measures(v,I,e):
    x,y,z,px,py,pz,phi,P=v
    L=x*py-y*px
    E=(x*x+y*y+z*z+px*px+py*py+pz*pz)/2+e*z*(x*np.cos(phi)+y*np.sin(phi))
    return E,P*P/(2*I),L,P/I

for I in [.1,1.,10.]:
    v0=[.001,0,.001,0,0,0,0,2*I]
    t=np.linspace(0,600,12001)
    sol=solve_ivp(rhs,[0,600],v0,args=(I,.05),t_eval=t,rtol=2e-10,atol=2e-12)
    assert sol.success
    E,U,L,O=measures(sol.y,I,.05)
    H=E+U; J=L+I*O
    dh=np.max(abs(H-H[0])); dj=np.max(abs(J-J[0]))
    assert dh<2e-7 and dj<2e-7
    i=np.argmax(E)
    print(f'I={I:g} peak E={E[i]:.12g} time={t[i]:.6g} Omega={O[i]:.12g} L={L[i]:.12g} dH={dh:.3g} dJ={dj:.3g} final E={E[-1]:.9g}')
    if I==1:
        np.savetxt('/mnt/data/cone2260_trace.csv',np.column_stack([t,E,U,L,O]),delimiter=',',header='t,E_response,E_pump,L_response,Omega',comments='')

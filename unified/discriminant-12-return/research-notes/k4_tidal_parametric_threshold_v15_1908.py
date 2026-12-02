import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigvals
from itertools import product

def rate(e,g,d,sign=1):
    nu=2+d; T=2*np.pi/nu
    def rhs(t,y):
        M=np.array([[0,1],[-1-sign*e*np.cos(nu*t),-2*g]])
        return (M@y.reshape(2,2)).ravel()
    M=solve_ivp(rhs,[0,T],np.eye(2).ravel(),rtol=2e-11,atol=2e-12).y[:,-1].reshape(2,2)
    assert abs(np.linalg.det(M)-np.exp(-2*g*T))<1e-9
    return np.log(abs(eigvals(M))).max()/T
errors=[]; signs=[]
for e,g,d in product([.01,.025,.05],[0,.002,.008],[-.03,-.01,0,.01,.03]):
    a=rate(e,g,d); b=-g+np.sqrt(complex((e/4)**2-(d/2)**2)).real
    errors.append(abs(a-b)); signs.append(abs(a-rate(e,g,d,-1)))
assert max(errors)<.002
assert max(signs)<1e-9
print('PASS',len(errors),'Floquet comparisons; max approximation discrepancy',max(errors))
print('PASS opposite tidal signs, max exponent discrepancy',max(signs))
for g,d in [(0,0),(.003,0),(.00625,0),(.008,0),(.003,.008),(.003,.014)]:
 print('epsilon=.025 gamma=',g,'detuning=',d,'rate=',rate(.025,g,d),'leading=',-g+np.sqrt(complex((.025/4)**2-(d/2)**2)).real)
# Equal-amplitude orthogonal trial displacement, opposite signed stiffness pump.
from scipy.integrate import quad
for phi in np.linspace(-np.pi,np.pi,17):
 a=quad(lambda t:-.025*np.sin(2*t-np.pi/2)*np.cos(t+phi)**2,0,np.pi)[0]/np.pi
 b=quad(lambda t:+.025*np.sin(2*t-np.pi/2)*np.cos(t+phi+np.pi/2)**2,0,np.pi)[0]/np.pi
 assert abs(a-b)<1e-12
print('PASS 17 orthogonal quadrature work identities')

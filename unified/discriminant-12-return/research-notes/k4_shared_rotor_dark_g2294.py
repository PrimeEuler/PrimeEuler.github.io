import numpy as np
from scipy.linalg import eigh
# spin half, n_c=n_z=n, rotor momentum P0-r-n, r=0,1
# common bare resonance Delta=2*w, P0=I*Delta+1/2
# energies relative initial = N(N-1)/(2I), N=r+n

def model(I,gs,gp,nmax,det=0):
    states=[(r,n) for n in range(nmax+1) for r in (0,1)]
    idx={v:i for i,v in enumerate(states)}
    H=np.zeros((len(states),len(states)))
    for i,(r,n) in enumerate(states):
        N=r+n; H[i,i]=N*(N-1)/(2*I)+det*r
        if r==0:
            k=idx[1,n];H[i,k]=H[k,i]=gs
        if n<nmax:
            k=idx[r,n+1];H[i,k]=H[k,i]=gp*(n+1)
    return H,states,idx

gs=gp=.03
H,st,idx=model(5,gs,gp,12)
D=np.zeros(len(st));D[idx[1,0]]=gp;D[idx[0,1]]=-gs;D/=np.linalg.norm(D)
assert abs((H@D)[idx[0,0]])<1e-14
assert np.isclose(np.linalg.norm(H@D),2*gs*gp/np.hypot(gs,gp))
print('dark leakage',np.linalg.norm(H@D))
for I in [.5,2,5,20]:
    for nmax in [24,36]:
        H,st,idx=model(I,gs,gp,nmax)
        E,V=eigh(H);t=np.linspace(0,200,4001);u=V@(V[0,:].conj()[:,None]*np.exp(-1j*E[:,None]*t));p=abs(u)**2
        N=np.array([r+n for r,n in st]); spin=np.array([r for r,n in st]);pair=N-spin
        result=[np.max(N@p),np.max(spin@p),np.max(pair@p),np.max(p[N>=2].sum(axis=0)),np.max(p[-2:].sum(axis=0)),np.max(abs(p.sum(axis=0)-1))]
        if nmax==24: ref=result
        else:
            assert np.max(abs(np.array(ref[:4])-result[:4]))<1e-9
            print(I,*result)
# first shell detuned: dark no longer eigenstate unless det=0 or coupling zero
print('PASS')

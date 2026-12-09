import numpy as np
from scipy.linalg import eigh_tridiagonal
# Original circle links, odd branch observable sign(Jz), zero at origin.
for D in [12,24,48,96,192,384,768,1536]:
    a=np.arange(D-1); m=np.arange(D)-(D-1)/2
    eig,U=eigh_tridiagonal(np.zeros(D),np.sqrt((a+1)*(D-1-a))/2)
    A=U.T@(np.sign(m)[:,None]*U)
    assert np.max(abs(eig-m))<1e-10
    even=(np.arange(D)[:,None]-np.arange(D)[None,:])%2==0
    err=np.max(abs(A[even])); assert err<1e-10
    assert np.max(abs(A@A-np.eye(D)))<1e-10
    # Central column, fixed gap r; modulus independent of eigenvector gauge.
    i=D//2-1
    vals=np.array([abs(A[i+r,i]) for r in [1,3,5,7,11] if i+r<D])
    ratios=vals/vals[0]
    print(D,'even residual',err,'central amplitudes',vals,'scaled ratios',ratios*np.array([1,3,5,7,11][:len(vals)]))
    if D==1536:
        assert np.max(abs(ratios*np.array([1,3,5,7,11])-1))<.01
print('PASS')

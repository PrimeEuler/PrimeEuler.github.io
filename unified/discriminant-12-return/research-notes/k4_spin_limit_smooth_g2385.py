import numpy as np
from scipy.linalg import eigh_tridiagonal
from scipy.special import gammaln
from math import pi
# Work in Jx basis, gauge chosen so Jz is positive Jacobi.
for D in [24,48,96,192,384,768,1536]:
    j=(D-1)/2; m=np.arange(D)-j
    t=np.sqrt((j-m[:-1])*(j+m[:-1]+1))/2
    eig,U=eigh_tridiagonal(np.zeros(D),t)
    i=D//2-1; rs=np.array([1,3,5,7,11]); target=2*np.sin(pi*rs/2)/(pi*rs)
    A=U@ (np.sign(eig)*U[i,:]); actual=A[i+rs]
    # local sign operator has cosine Fourier convention, not arbitrary eigenvector gauge
    assert np.max(abs(actual-target))<.04
    # exact rank-two commutator in Jz spectral representation
    for B in [2,8]:
        f=np.tanh(B*eig/j)/np.tanh(B)
        smooth=(U@(f*U[i,:]))[i+rs]
        theta=np.arange(65536)*2*pi/65536
        coeff=np.fft.rfft(np.tanh(B*np.cos(theta))/np.tanh(B)).real/len(theta)
        if D==1536: assert np.max(abs(smooth-coeff[rs]))<.002
        if D in [24,1536]: print('smooth',D,B,smooth,coeff[rs])
    print('sharp',D,actual,'D times abs deficit',D*(abs(target)-abs(actual)))
print('PASS')

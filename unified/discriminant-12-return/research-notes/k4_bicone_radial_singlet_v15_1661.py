import numpy as np
from math import sqrt
from scipy.linalg import eigvalsh

def basis(n): return [(a,n-a,b,n-b) for a in range(n+1) for b in range(n+1)]
def pair(n,sign=-1):
    B=basis(n); C=basis(n+1); idx={v:i for i,v in enumerate(C)}; K=np.zeros((len(C),len(B)))
    for i,(a,b,c,d) in enumerate(B):
        K[idx[a+1,b,c,d+1],i]=sqrt((a+1)*(d+1))
        K[idx[a,b+1,c+1,d],i]=sign*sqrt((b+1)*(c+1))
    return K
def angular(n):
    B=basis(n); idx={v:i for i,v in enumerate(B)}; Z=np.diag([(a-b+c-d)/2 for a,b,c,d in B]); P=np.zeros_like(Z)
    for i,(a,b,c,d) in enumerate(B):
        if b:P[idx[a+1,b-1,c,d],i]+=sqrt((a+1)*b)
        if d:P[idx[a,b,c+1,d-1],i]+=sqrt((c+1)*d)
    return Z,P,Z@Z+(P@P.T+P.T@P)/2

worst=0.
for n in range(9):
    K=pair(n); Km=pair(n-1) if n else np.zeros((1,0)); Z,P,C=angular(n); Z1,P1,C1=angular(n+1); eye=np.eye(len(C))
    errors=[np.max(abs(Z1@K-K@Z)),np.max(abs(P1@K-K@P)),np.max(abs(C1@K-K@C)),np.max(abs(K.T@K-Km@Km.T-2*(n+1)*eye)),np.max(abs(n*(n+1)*eye-Km@Km.T-C))]
    expected=np.sort(np.concatenate([np.full(2*l+1,(n-l+1)*(n+l+2)) for l in range(n+1)])); errors.append(np.max(abs(eigvalsh(K.T@K)-expected)))
    worst=max(worst,*errors); print(n,len(C),max(errors),expected.min(),expected.max())
assert worst<1e-10
print('worst',worst)
# exact dimension and invariant coefficients of pair addition
for n in range(1,6):
    print('shell',n,'j',n/2,'T',(n+1)/2,'individual C',n*(n+2)/4,'delta C',(2*n+3)/4)

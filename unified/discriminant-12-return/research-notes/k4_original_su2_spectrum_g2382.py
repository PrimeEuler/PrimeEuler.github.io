import numpy as np
from scipy.linalg import eigvalsh
for D in (6,12,24,48,96):
    # D states a=0..D-1; D-1 links n=a+1,k=D-1-a
    a=np.arange(D-1); n=a+1; k=D-n
    X=(n-k)/2; Y=np.sqrt(n*k); T=D/2
    assert np.allclose(X*X+Y*Y,T*T)
    assert np.allclose(np.diff(X),1)
    theta=np.arccos(X/T); psi=.5*np.log(n/k)
    assert np.allclose(np.tanh(psi),X/T)
    Jp=np.diag(Y,-1); Jx=(Jp+Jp.T)/2
    spec=eigvalsh(Jx); expected=np.arange(D)-(D-1)/2
    assert np.max(abs(spec-expected))<1e-10
    # A diagonal population-square observable in Jx basis has only even gaps; Jz odd gap 1.
    Jz=np.diag(expected); _,U=np.linalg.eigh(Jx)
    for op,allowed in [(Jz,{1}),(Jz@Jz,{0,2})]:
        B=U.T@op@U; ii,jj=np.indices(B.shape); mask=~np.isin(abs(ii-jj),list(allowed))
        assert np.max(abs(B[mask]))<1e-9
    da=abs(np.diff(theta)); dp=np.diff(psi)
    print(D,'angular spread',max(da)/min(da),'rapidity spread',max(dp)/min(dp),'Jx spacing',np.min(np.diff(spec)),np.max(np.diff(spec)))
print('PASS')

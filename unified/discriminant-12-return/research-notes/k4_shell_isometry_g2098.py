import numpy as np
# basis |N-j,j> for each shell; upper and lower output shells direct sum
for N in [0,1,2,3,7,8,16,64,128]:
 d=N+1
 U=np.zeros((N+2,d)); L=np.zeros((N,d))
 for j in range(d):
  U[j,j]=np.sqrt(N-j+1)
  if j>0: L[j-1,j]=np.sqrt(j)
 V=np.vstack([U,L])/np.sqrt(d)
 err=np.max(abs(V.T@V-np.eye(d)))
 assert err<1e-12
 # same-output-shell overlaps cannot generate the off-diagonal fixed-shell ladder;
 # coherent two-step product a1^dagger a2 returns to initial shell
 J=np.zeros((d,d))
 for j in range(1,d):J[j-1,j]=np.sqrt(j*(N+1-j))
 # creation from N-1 lower output to N input shell
 create=np.zeros((d,N))
 for j in range(N):create[j,j]=np.sqrt(N-j)
 assert np.allclose(create@L,J,rtol=1e-14,atol=1e-14)
 # a one-shell norm and arbitrary superposition
 state=np.arange(1,d+1)+1j*np.arange(d,0,-1);state=state/np.linalg.norm(state)
 assert abs(np.linalg.norm(V@state)-1)<1e-12
 print(N,'isometry error',err,'ladder product error',np.max(abs(create@L-J)))

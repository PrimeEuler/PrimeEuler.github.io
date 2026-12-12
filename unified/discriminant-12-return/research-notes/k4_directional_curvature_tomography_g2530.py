import numpy as np
from fractions import Fraction as F
from itertools import product
# signature -+++; E=C_i0j0, B_ij=eps_jkl C_i0kl/2.
eps=np.zeros((3,3,3),dtype=int)
for i,j,k in product(range(3),repeat=3):
 eps[i,j,k]=(i-j)*(j-k)*(k-i)//2
# eps012=+1
assert eps[0,1,2]==1
g=np.diag([-1,1,1,1]); rng=np.random.default_rng(2530)
def stf(a):return 3*(a+a.T)-2*np.trace(a)*np.eye(3,dtype=int)
def tensor(E,B):
 C=np.zeros((4,4,4,4),dtype=int)
 def put(a,b,c,d,v):
  for A,D,sg in [( (a,b),(c,d),1),((b,a),(c,d),-1),((a,b),(d,c),-1),((b,a),(d,c),1)]:
   C[A+D]=C[D+A]=sg*v
 for i,j in product(range(3),repeat=2):
  put(i+1,0,j+1,0,E[i,j])
  for k in range(3):
   put(i+1,0,j+1,k+1,int(eps[j,k]@B[i]))
   for l in range(3):put(i+1,j+1,k+1,l+1,-int(eps[i,j]@E@eps[k,l]))
 return C
count=0
for _ in range(100):
 E=stf(rng.integers(-5,6,(3,3)));B=stf(rng.integers(-5,6,(3,3)))
 C=tensor(E,B)
 assert np.all(C+C.transpose(0,2,3,1)+C.transpose(0,3,1,2)==0)
 assert np.all(np.einsum('ac,abcd->bd',g,C)==0)
 Ric=rng.integers(-5,6,(4,4));Ric=Ric+Ric.T;scalar=np.sum(g*Ric)
 # R6=6R avoids fractions
 R6=6*C+3*(np.einsum('ac,bd->abcd',g,Ric)-np.einsum('ad,bc->abcd',g,Ric)-np.einsum('bc,ad->abcd',g,Ric)+np.einsum('bd,ac->abcd',g,Ric))-scalar*(np.einsum('ac,bd->abcd',g,g)-np.einsum('ad,bc->abcd',g,g))
 assert np.all(np.einsum('ac,abcd->bd',g,R6)==6*Ric)
 for k in range(3):
  a,b=(k+1)%3,(k+2)%3;ab=[a+1,b+1]; O=[]
  for sign in [1,-1]:
   l=np.zeros(4,dtype=int);l[0]=1;l[k+1]=sign
   oo=np.einsum('ibjd,b,d->ij',R6,l,l)[np.ix_(ab,ab)]
   assert np.trace(oo)==6*(l@Ric@l)
   O.append(oo)
  even=O[0]+O[1];odd=O[0]-O[1]
  assert even[0,0]-even[1,1]==24*(E[a,a]-E[b,b])
  assert odd[0,0]-odd[1,1]==-48*B[a,b]
  assert odd[0,1]==12*(B[a,a]-B[b,b])
  assert even[0,1]==24*E[a,b]
  er6=R6[a+1,0,a+1,0]-R6[b+1,0,b+1,0]
  # residual / L² = -(E_Caa-E_Cbb)/6 + (E_Raa-E_Rbb)/6
  assert er6-6*(E[a,a]-E[b,b])==-3*(Ric[a+1,a+1]-Ric[b+1,b+1])
  count+=1
print('exact random tensor-axis tests',count)
# Initial archived Maxwell source. Follow v15.1347 transverse/Nyquist projection,
# 2N padding, and retained stress band. Compare raw vs retained local difference.
def source(N):
 x=(np.arange(N)-N//2)*4*np.pi/N
 X=x[:,None,None];Y=x[None,:,None];Z=x[None,None,:]
 f=lambda x:np.where(abs(x)<1,(1-x*x)**3,0.)
 fp=lambda x:np.where(abs(x)<1,-6*x*(1-x*x)**2,0.)
 E=.1*np.array(np.broadcast_arrays(.5*f(X)*fp(Y/2)*f(Z),-fp(X)*f(Y/2)*f(Z),np.zeros((N,N,N))))
 j=np.rint(np.fft.fftfreq(N)*N).astype(int); k=np.array(np.meshgrid(j,j,j,indexing='ij')); norm=np.sqrt(np.sum(k*k,axis=0)); u=np.divide(k,norm,out=np.zeros_like(k,dtype=float),where=norm>0)
 h=np.fft.fftn(E,axes=(1,2,3)); h-=u*np.einsum('i...,i...->...',u,h); mask=np.all(abs(k)<N//2,axis=0);h[:,~mask]=0
 # physical x=.5,y=z=0, FFT coordinate shifted by 2pi each
 ph=np.exp(1j*(k[0]*(2*np.pi+.5)+k[1]*2*np.pi+k[2]*2*np.pi)/2)
 loc=np.einsum('iabc,abc->i',h,ph).real/N**3
 pad=np.fft.ifftshift(np.pad(np.fft.fftshift(h,axes=(1,2,3)),[(0,0)]+[(N//2,N//2)]*3),axes=(1,2,3))*8
 E2=np.fft.ifftn(pad,axes=(1,2,3)); assert np.max(abs(E2.imag))<1e-12;E2=E2.real
 d=E2[1]**2-E2[0]**2
 coeff=np.fft.fftn(d)/(2*N)**3;idx=j%(2*N); c=coeff[np.ix_(idx,idx,idx)];c[~mask]=0
 retained=np.sum(c*ph).real
 raw=loc[1]**2-loc[0]**2
 # a(1)=1/sqrt(3), kappa=1: Ricci contrast=9*retained
 print(N,'raw',raw,'retained',retained,'residual/L²',-.75*retained)
 return retained
for N in [16,24,32,48,64]:source(N)
exact=F(1,10)*F(27,16); print('continuum unprojected local stress',float(exact**2),'residual/L²',float(-F(3,4)*exact**2))

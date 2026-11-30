from fractions import Fraction as F
from math import factorial,comb

def table(n,m,H,P,Q):
    a,b=F(2,n),F(2,m); beta=(a+b)/2; xi=(a-beta)/beta
    assert xi==F(m-n,m+n)
    out=[]
    for h in range(H+1):
        t={}
        for p in range(P+1):
            for q in range(Q+1):
                def get(z,i,j):return z.get((i,j),F(0))
                rhs=F(int(p==q==0)) if h==0 else get(out[-1],p,q)-get(out[-1],p-1,q)-get(out[-1],p,q-1)+get(out[-1],p-1,q-1)
                t[p,q]=rhs-xi*get(t,p-1,q)+xi*get(t,p,q-1)+get(t,p-1,q-1)
        out.append(t)
    return [{k:v*factorial(h)/beta**(h+1) for k,v in t.items()} for h,t in enumerate(out)]

def direct(n,m,h,p,q):
    a,b=F(2,n),F(2,m); beta=(a+b)/2
    return sum(F((-1)**(i+j)*comb(p,i)*comb(q,j)*factorial(h+i+j),factorial(i)*factorial(j))*a**i*b**j/beta**(h+i+j+1) for i in range(p+1) for j in range(q+1))

count=0
for n in range(1,7):
 for m in range(1,7):
    T=table(n,m,3,n-1,m-1)
    for h in range(4):
     for p in range(n):
      for q in range(m):
       assert T[h][p,q]==direct(n,m,h,p,q);count+=1
print('PASS exact recurrence vs finite sum:',count)

def zmat(n,m):
 T=table(n,m,2,n-1,m-1)
 return [[F(4,n*n*m*m)*(T[2][p,q]*T[0][n-1-p,m-1-q]-T[0][p,q]*T[2][n-1-p,m-1-q]) for q in range(m)] for p in range(n)]
# final 3d vector [1,-2,1]/sqrt(6), so sum below is sqrt(6) times axial closure
S=F(0); target=F(81,64)
for n in range(1,65):
 L=zmat(1,n)[0]; R=zmat(n,3)
 term=sum(L[p]*(R[p][0]-2*R[p][1]+R[p][2]) for p in range(n)); S+=term
 if n==2: assert term==F(2,15)*F(524288,15625)
 if n==3: assert term==F(2,15)*F(-3645,128)
 if n>=4:
    expected=F(2,15)*F(82944*n**9,(n-3)**2*(n+1)**4*(n+3)**6)*F((n-1)*(n-3),(n+1)*(n+3))**(n-2)
    assert term==expected
 if n in (2,3,4,8,16,32,64): print('cutoff',n,'term',float(term),'fraction',float(S/target))
print('PASS 64 shell closure terms; exact agreement with radial formula')

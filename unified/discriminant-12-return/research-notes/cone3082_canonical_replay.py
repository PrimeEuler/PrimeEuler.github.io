"""Check direct canonical Gram and determinant jets against the original chart.
Exact interval chain rule for F(x,y,z,t)=(-y/z,x/z,-1/z,t), F^2=id.
"""
from cone3069_degree8_remainder import *
from cone3080_canonical_proof import canonical_data
from cone3076_canonical_input import CQ
def add(a,b):return tuple(v+w for v,w in zip(a,b))
G=canonical_data()[0];H=read8(False)[0]
x,y,z,t=CQ;inv=I(1)/z;inv2=inv*inv;inv3=inv2*inv
J=[[I() for j in range(4)] for i in range(4)]
J[0][1]=-inv;J[0][2]=y*inv2;J[1][0]=inv;J[1][2]=-x*inv2;J[2][2]=inv2;J[3][3]=I(1)
K=[[[I() for k in range(4)] for j in range(4)] for i in range(4)]
K[0][1][2]=K[0][2][1]=inv2;K[0][2][2]=-2*y*inv3
K[1][0][2]=K[1][2][0]=-inv2;K[1][2][2]=2*x*inv3
K[2][2][2]=-2*inv3
n=0
for key,A in H.items():
    B=G[key];inter_z(A[zero],B[zero]);n+=1
    for j in range(4):
        v=sum((A[eunit(i)]*J[i][j] for i in range(4)),Z())
        inter_z(v,B[eunit(j)]);n+=1
        for k in range(j,4):
            w=sum((A[add(eunit(i),eunit(l))]*(2 if i==l else 1)*J[i][j]*J[l][k] for i in range(4) for l in range(4)),Z())
            w+=sum((A[eunit(i)]*K[i][j][k]*rat(R8) for i in range(4)),Z())
            if j==k:w=w.divreal(I(2))
            inter_z(w,B[add(eunit(j),eunit(k))]);n+=1
assert n==165
print('canonical transformation, constant/first/second complex coefficient overlaps',n)

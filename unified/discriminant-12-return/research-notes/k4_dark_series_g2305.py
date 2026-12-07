import sympy as s
# dimensionless x=I*g, e=I*E, d=I*delta
x=s.symbols('x'); e2,e4,e6,d2,d4,d6=s.symbols('e2 e4 e6 d2 d4 d6')
st=[(r,N-r) for N in range(2,5) for r in (1,0)]
Q0=s.diag(*[s.Integer(sum(v)*(sum(v)-1))/2 for v in st]).applyfunc(s.Rational)
R=s.diag(*[r for r,n in st]); T=s.zeros(len(st))
for i,(r,n) in enumerate(st):
 for dest,c in [((1,n),1)]*(r==0)+[((r,n+1),n+1)]:
  if dest in st:
   k=st.index(dest); T[i,k]=T[k,i]=c
W=s.zeros(2,len(st)); W[0,0]=1; W[1,0]=1; W[1,1]=2
B=s.Matrix([1,1]); D=s.Matrix([1,-1]);
# inverse coefficients of e-Q, through x^4; external vertices add x^2
L={0:-Q0,1:-T,2:e2*s.eye(len(st))-d2*R,4:e4*s.eye(len(st))-d4*R}
A={0:L[0].inv()}
for k in range(1,5): A[k]=(-A[0]*sum((L[i]*A[k-i] for i in L if 0<i<=k),s.zeros(len(st)))).applyfunc(s.expand)
F={2:s.diag(d2,0)+W*A[0]*W.T,4:s.diag(d4,0)+W*A[2]*W.T,6:s.diag(d6,0)+W*A[4]*W.T}
sol={}
for k,ev,dv in [(2,e2,d2),(4,e4,d4),(6,e6,d6)]:
 M=F[k].subs(sol); eq=[(B.T*M*D)[0],ev-(D.T*M*D)[0]/2]; ans=s.solve(eq,[ev,dv]);sol.update(ans);print(k,ans,'matrix',M.subs(ans))
assert sol[d4]==0
print('PASS',sol)

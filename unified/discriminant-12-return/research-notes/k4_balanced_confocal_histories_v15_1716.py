import sympy as s
u,v,y,D,p,q=s.symbols('u v y D p q',positive=True)
xm=(y*y-u*u)/(2*u); xp=(v*v-y*y)/(2*v)
assert s.simplify(u*s.diff(xm,y,2)+v*s.diff(xp,y,2))==0
assert s.simplify(u*xm+v*xp-(v*v-u*u)/2)==0
assert s.simplify((xp-xm)-(u+v)/2*(1-y*y/(u*v)))==0
# canonical illustrative kinetic dynamics, Y common parameter
z=s.symbols('z',real=True)
assert s.simplify((u*s.diff(xm,y)**2+v*s.diff(xp,y)**2)-(1/u+1/v)*y*y)==0
U=s.Matrix([p,D-p]); V=s.Matrix([q,D-q]); W=U*V.T
assert s.factor(W.det())==0
assert s.simplify(sum(W)-D**2)==0
assert s.simplify(sum(W[i,i] for i in range(2))-sum(W[i,1-i] for i in range(2))-(2*p-D)*(2*q-D))==0
# common fractional progress y_ij=t sqrt(u_i v_j), summed weighted history
# derivative energy norm with common t: u*xm'(t)^2+v*xp'(t)^2=uv(u+v)t^2
assert s.simplify(sum(W[i,j]*(U[i]+V[j]) for i in range(2) for j in range(2))-D*(sum(x*x for x in U)+sum(x*x for x in V)))==0
print('PASS exact pair balance, gap, rank-one amplitude squares, channel norm, contrast and kinetic sum')
for n in range(1,13):
 D0=n+1
 for a in range(1,D0):
  for b in range(1,D0):
   w=[[i*j for j in (b,D0-b)] for i in (a,D0-a)]
   assert sum(map(sum,w))==D0**2 and w[0][0]*w[1][1]==w[0][1]*w[1][0]
print('PASS 650 occupation configurations through n=12')

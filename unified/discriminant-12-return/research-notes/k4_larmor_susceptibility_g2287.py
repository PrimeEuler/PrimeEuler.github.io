import sympy as s
w,D,A,B=s.symbols('w D A B', real=True)
# H0=D Jz; perturbation -fx Jx-fy Jy; hbar=1
# spectral response chi_ab=sum [a0n bn0/(gap-w)+b0n an0/(gap+w)]
chi=s.zeros(2)
for sign,C in [(1,A),(-1,B)]:
    v=s.Matrix([1,-s.I*sign])*C/2 # <n|J_a|m>
    chi+=v.conjugate()*v.T/(sign*D-w)+v*v.conjugate().T/(sign*D+w)
chi=chi.applyfunc(s.simplify)
print('chi=',chi)
expected=(A*A-B*B)/(2*(D*D-w*w))*s.Matrix([[D,-s.I*w],[s.I*w,D]])
assert (chi-expected).applyfunc(s.simplify)==s.zeros(2)
j,m=s.symbols('j m',real=True)
R=j*(j+1)-m*m
assert s.simplify(((A*A-B*B)/2).subs({A*A:R-m,B*B:R+m}))==-m
# quadratic energy H0-f Jx has exact eigenvalue m sqrt(D²+f²) for D>0
f=s.symbols('f',real=True); Dp=s.symbols('Dp',positive=True)
assert s.diff(m*s.sqrt(Dp**2+f*f),f,2).subs(f,0)==m/Dp
# anisotropic quadratic spectrum H0=D Jz+K Jz²: static chi_xx
K=s.symbols('K',real=True)
chi0=(R-m)/(2*(D+K*(2*m+1)))+(R+m)/(2*(-D+K*(1-2*m)))
print('magic j3 m2 static susceptibility=',s.factor(chi0.subs({j:3,m:2})))
for k in [s.Rational(-1,10),0,s.Rational(1,10)]:
 print('D=1 K=',k,'chi=',chi0.subs({j:3,m:2,D:1,K:k}))
# equal curvature H0=K(Jz-m)^2: both gaps K
assert s.simplify(((R-m)+(R+m))/(2*K)-R/K)==0
# normalized quadrature magnitudes: equal diagonal, ratio abs(w/D)
# exact imaginary cross phase and zero static mixed channel.
assert chi[0,1].subs(w,0)==0
print('PASS')

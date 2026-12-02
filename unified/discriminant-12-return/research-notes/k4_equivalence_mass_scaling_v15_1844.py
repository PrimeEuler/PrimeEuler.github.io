import sympy as s
m,M,Z,alpha,h,c,G,R=s.symbols('m M Z alpha hbar c G R', positive=True)
mu=m*M/(m+M); beta=Z*alpha; a=h/(mu*c*beta); Eh=mu*c*c*beta**2
ag=G*M*mu/(h*c)
eps=mu*a*a*G*M/(R**3*Eh)
assert s.simplify(eps-ag/beta*(a/R)**3)==0
assert s.simplify(eps*beta**2-G*M*a*a/(c*c*R**3))==0
# relative and center-of-mass coordinates, one axis; tensor generalizes bilinearly
X,x,g,K=s.symbols('X x g K', real=True)
x1=X+M/(m+M)*x; x2=X-m/(m+M)*x
assert s.simplify(m*x1+M*x2-(m+M)*X)==0
assert s.simplify(m*x1*x1+M*x2*x2-(m+M)*X*X-mu*x*x)==0
V=lambda y:g*y+K*y*y/2
assert s.simplify(m*V(x1)+M*V(x2)-(m+M)*V(X)-mu*K*x*x/2)==0
# rank-one covariance norm and characteristic tidal tensor
Q=s.diag(s.Rational(2,3),-s.Rational(1,3),-s.Rational(1,3))
assert s.trace(Q*Q)==s.Rational(2,3)
assert s.trace(9*Q*Q)==6
# static leading tidal shift with unit STF or point-source characteristic scale
Eamp=s.symbols('Eamp',real=True)
shift=-s.Rational(5,4)*(mu*a*a*Eamp)**2/Eh
assert s.simplify(shift*mu**3*beta**6*c**6/(-s.Rational(5,4)*h**4*Eamp**2)-1)==0
# mass and charge scaling at fixed external curvature
for f,p,q in [(a,-1,-1),(Eh,1,2),(mu*a*a/Eh,-2,-4),(shift,-3,-6)]:
    u,v=s.symbols('u v',positive=True)
    ff=f.subs({m:u*m,M:u*M,Z:v*Z}, simultaneous=True)
    assert s.simplify(ff/f-u**p*v**q)==0
print('PASS radius identities; COM uniform cancellation; tidal reduced mass; STF 2/3 and norm 6; four mass/charge scaling laws')
# illustrative reduced mass ratios and response scaling, mass ratios to electron
for name,z,light,heavy in [('H',1,1,1836.15267343),('D',1,1,3670.48296788),('He+',2,1,7294.29954),('muonic H',1,206.768283,1836.15267343),('positronium',1,1,1)]:
    mur=(light*heavy/(light+heavy))/(1836.15267343/1837.15267343)
    print(name,'mu/mu_H',format(mur,'.9g'),'a/a_H',format(1/(mur*z),'.9g'),'epsilon/epsilon_H',format(1/(mur**2*z**4),'.9g'),'shift/shift_H',format(1/(mur**3*z**6),'.9g'))

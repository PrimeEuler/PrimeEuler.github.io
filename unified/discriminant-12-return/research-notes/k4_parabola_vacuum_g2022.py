import sympy as s
r,v,p=s.symbols('r v p',positive=True)
F=(r-v)/(r-v+p)
G=s.factor((r*s.diff(F,r)+F-1)/r**2)
W=s.factor((r*r*s.diff(F,r,2)-2*r*s.diff(F,r)+2*(F-1))/(12*r*r))
assert s.simplify(G-p*(v-p)/(r*r*(r-v+p)**2))==0
assert s.simplify(F.subs(v,p)-(1-p/r))==0
assert s.simplify(W.subs(v,p)+p/(2*r**3))==0
# circle-shell function for profile Y^2=4p(r-v)
S=r*r+4*p*(r-v)
assert s.simplify(s.diff(S,r)-2*r-4*p)==0
print('4 symbolic assertions passed; G^t_t=',G,'W=',W)

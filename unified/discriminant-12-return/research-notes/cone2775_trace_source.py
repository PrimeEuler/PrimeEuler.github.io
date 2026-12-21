"""Exact frozen-source Riemann trace/STF closure sector by sector."""
import sympy as S
L,t=S.symbols('L t',positive=True)
p,ps,r,rs,Tnn=S.symbols('p p_s r r_s T_nn',real=True)
pss=-2*ps-(2+L)*p+9*(3*Tnn-r)/(2*L*t*t)
rss=-3*L*Tnn
phi=((pss+ps)/3-3*r/t**2-3*(rss-rs)/(2*L*t**2))/(1+L)
psi=((L*p-ps)/3-3*r/(2*t**2)+3*rs/(2*L*t**2))/(1+L)
Q=ps/3-3*rs/(2*L*t**2)
Qs=pss/3-3*(rss-2*rs)/(2*L*t**2)
psid=S.diff(psi,p)*ps+S.diff(psi,ps)*pss+S.diff(psi,r)*rs+S.diff(psi,rs)*rss+t*S.diff(psi,t)
assert S.simplify(psid+phi-Q)==0
assert S.simplify(3*(Qs+Q-(1+L)*phi)-9*r/t**2)==0
assert S.simplify(-6*(L*psi+Q)-(9*r/t**2+6*psi-2*L*p))==0
assert S.simplify(3*L*(phi-psi)-(-2*L*p+S.Rational(9,2)*(3*Tnn-r)/t**2))==0
# vector: Uv=-i sym q v; P_STF = i sqrt3 sym q (B_s+2B)/2 / t^2
v,vs,F,T=S.symbols('v v_s Fperp Tnp')
k=S.sqrt(L);D=4+3*L
vss=-2*vs-(2+S.Rational(3,2)*L)*v-18*S.I*T/(k*t*t)
Fs=-S.I*S.sqrt(3)*k*T
B=4*vs/(S.sqrt(3)*D)+18*F/(t*t*D)
Bs=4*vss/(S.sqrt(3)*D)+18*(Fs-2*F)/(t*t*D)
assert S.simplify(S.I*S.sqrt(3)*k*(Bs+2*B)/2-(-S.I*k*v+9*T/t**2))==0
# Mixed curvature contraction Ric_0i=D_j K_ji-D_i trK in the normal tetrad.
Fn=S.I*rs/(S.sqrt(3)*k)
assert S.simplify(2*S.I*S.sqrt(3)*k*Q/t**2-(-9*Fn/t**4+2*S.I*S.sqrt(3)*k*ps/(3*t**2)))==0
assert S.simplify(-S.Rational(3,2)*L*B/t**2-(-9*F/t**4-2*S.sqrt(3)*vs/(3*t**2)+2*B/t**2))==0
h,hs,Ts=S.symbols('h h_s Ttt')
hss=-2*hs-(2+3*L)*h+18*Ts/t**2
assert S.simplify((hss+2*hs+3*L*h)/2-(-h+9*Ts/t**2))==0
# homogeneous mean and shear.
r0=S.symbols('r0');u=S.Rational(3,2)*r0*(t-1)/t**2
us=t*S.diff(u,t);uss=t*S.diff(us,t)
assert S.simplify(-3*(uss+us)-9*r0/t**2)==0
sh,shs,Pi=S.symbols('sh sh_s Pi')
shss=-2*shs-2*sh+9*Pi/t**2
assert S.simplify(shss+2*shs-(-2*sh+9*Pi/t**2))==0
print('scalar/vector momentum contractions, electric trace, spatial dual trace, scalar/vector/TT and homogeneous Ricci STF: exact PASS')
print('tr E=9 t^-4 r (all modes, including mean); tr H_nonzero=t^-2[9 t^-2 r+6 psi-2L p]; tr H_mean=3/t^2+6 u_s/t^2')

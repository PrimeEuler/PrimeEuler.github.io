#!/usr/bin/env python3
"""Duck test: Ford circles vs the record's AM/GM ratios gamma_j.

Our side (v14.620/621, v15.1997): for consecutive integers j, j+1,
  AM = j + 1/2,  GM = sqrt(j(j+1)),  AM^2 - GM^2 = 1/4,
  gamma_j = AM/GM = cosh(psi_j),  psi_j = (1/2) ln((j+1)/j).

Ford side: C[p/q] (lowest terms, q > 0) is the circle of radius 1/(2 q^2)
tangent to the x-axis at p/q, centre (p/q, 1/(2 q^2)).

Parts:
  A  Farey-neighbour tangency formula (exact); integer pair: tangency
     abscissa = AM, mediant value = AM, Descartes gap circle radius 1/8.
  B  GM placement: the axis-tangent circle at x0 = GM tangent to C[j/1]
     needs radius j*(AM-GM); tangent to C[(j+1)/1] needs (j+1)*(AM-GM).
     Different -> no single Descartes circle at GM. FALSE as posed.
  C  Translation obstruction: the integer-pair Ford configuration is the
     translate by j of the j = 0 one; every invariant is j-independent,
     while gamma_j is strictly decreasing. gamma cannot be a Ford
     invariant of the integer pair.
  D  Reciprocal pair C[1/j], C[1/(j+1)] (Farey neighbours): exact
     tangency data; scan of natural Ford quantities vs gamma_j, j = 1..50.
  E  Framing check only: psi_j as a horocycle log-distance (generic).
"""
import sympy as sp
from fractions import Fraction
import mpmath as mp

mp.mp.dps = 50
out = []
def say(s=""):
    out.append(s)
    print(s)

# ---------- Part A: general Farey-neighbour tangency ----------
p, q, pp, qp = sp.symbols('p q pp qp', positive=True)
D = p*qp - pp*q                      # determinant
x1, y1, r1 = p/q, 1/(2*q**2), 1/(2*q**2)
x2, y2, r2 = pp/qp, 1/(2*qp**2), 1/(2*qp**2)
dist2 = (x1-x2)**2 + (y1-y2)**2
diff = sp.simplify(dist2 - (r1+r2)**2 - (D**2 - 1)/(q**2 * qp**2))
say("A1  dist^2 - (r1+r2)^2 - (det^2-1)/(q^2 q'^2)  simplifies to: %s" % diff)
assert diff == 0
say("    => Ford circles tangent iff |det| = 1 (Farey neighbours). [classical]")

# tangency point P = (r2*C1 + r1*C2)/(r1+r2)
xt = sp.simplify((r2*x1 + r1*x2)/(r1+r2))
yt = sp.simplify((r2*y1 + r1*y2)/(r1+r2))
say("A2  tangency point:  x_t = %s ,  y_t = %s" % (xt, yt))
assert sp.simplify(xt - (p*q + pp*qp)/(q**2 + qp**2)) == 0
assert sp.simplify(yt - 1/(q**2 + qp**2)) == 0

j = sp.symbols('j', positive=True)
AM = j + sp.Rational(1, 2)
GM = sp.sqrt(j*(j+1))
# integer pair j/1, (j+1)/1
xt_int = sp.simplify(xt.subs({p: j, q: 1, pp: j+1, qp: 1}))
yt_int = sp.simplify(yt.subs({p: j, q: 1, pp: j+1, qp: 1}))
say("A3  integer pair: x_t = %s (= AM: %s),  y_t = %s"
    % (xt_int, sp.simplify(xt_int - AM) == 0, yt_int))
assert sp.simplify(xt_int - AM) == 0 and yt_int == sp.Rational(1, 2)
# mediant of j/1 and (j+1)/1 is (2j+1)/2, value = AM; its Ford radius:
med_val = sp.simplify((2*j + 1)/2)
say("A4  mediant (2j+1)/2 value = %s (= AM: %s); Ford radius at q=2: 1/8"
    % (med_val, sp.simplify(med_val - AM) == 0))
# Descartes: line (k=0) + two k=2 circles -> k3 = (sqrt2+sqrt2)^2 = 8
k3 = (sp.sqrt(2) + sp.sqrt(2))**2
say("A5  Descartes gap curvature k3 = %s -> radius %s" % (k3, 1/k3))
assert k3 == 8
# centre-distance check: (j,1/2) to (AM,1/8) should be 1/2 + 1/8 = 5/8
d = sp.sqrt((AM - j)**2 + (sp.Rational(1, 2) - sp.Rational(1, 8))**2)
say("A6  centre distance integer->mediant circle: %s (5/8: %s)"
    % (sp.simplify(d), sp.simplify(d - sp.Rational(5, 8)) == 0))
assert sp.simplify(d - sp.Rational(5, 8)) == 0

# ---------- Part B: GM axis circle ----------
x0 = sp.symbols('x0')
# circle tangent to axis at x0: centre (x0, r). External tangency to C[j/1]:
# (x0-j)^2 + (r-1/2)^2 = (r+1/2)^2  =>  r = (x0-j)^2 / 2
r_left = sp.simplify((GM - j)**2 / 2)
r_right = sp.simplify(((j + 1) - GM)**2 / 2)
delta = sp.simplify(AM - GM)
say("B1  r_left  = (GM-j)^2/2   = %s ;  j*(AM-GM) residual: %s"
    % (r_left, sp.simplify(r_left - j*delta)))
say("B2  r_right = ((j+1)-GM)^2/2 = %s ;  (j+1)*(AM-GM) residual: %s"
    % (r_right, sp.simplify(r_right - (j+1)*delta)))
assert sp.simplify(r_left - j*delta) == 0
assert sp.simplify(r_right - (j+1)*delta) == 0
ratio = sp.simplify(r_right / r_left)
say("B3  r_right / r_left = %s  (=(j+1)/j: %s); equal iff AM = GM, never (AM^2-GM^2 = 1/4)"
    % (ratio, sp.simplify(ratio - (j+1)/j) == 0))
assert sp.simplify(ratio - (j+1)/j) == 0
say("    => no single axis-tangent circle at GM touches both neighbours. FALSE as posed.")
# at x0 = AM both requirements agree at r = 1/8 (the mediant circle)
say("B4  at x0 = AM: r = (1/2)^2/2 = 1/8 from both sides (mediant circle recovered).")

# ---------- Part C: gamma identity + translation obstruction ----------
gamma = AM / GM
gid = sp.simplify(gamma**2 - (1 + 1/(4*j*(j+1))))
say("C1  gamma_j^2 - (1 + 1/(4 j (j+1))) simplifies to: %s" % gid)
assert gid == 0
say("    => gamma_j strictly decreasing in j, gamma_j -> 1.")
say("C2  integer-pair Ford invariants (independent of j by translation z -> z + j):")
say("    radii 1/2, 1/2, 1/8 ; centre distances 1, 5/8, 5/8 ; tangency heights 1/2, 1/5, 1/5 ;")
say("    hyperbolic centre distance of the pair: cosh d = 1 + 1/(2*(1/2)*(1/2)) = 3, d = arcosh 3.")
for jj in (1, 2, 3, 10):
    gv = mp.mpf(2*jj + 1) / (2*mp.sqrt(jj*(jj + 1)))
    say("    j=%2d  gamma_j = %s" % (jj, mp.nstr(gv, 12)))
say("    => no invariant of the translated configuration can equal gamma_j. OBSTRUCTION.")

# ---------- Part D: reciprocal pair ----------
# C[1/j], C[1/(j+1)]: det = 1*(j+1) - 1*j = 1, Farey neighbours.
xt_rec = sp.simplify(xt.subs({p: 1, q: j, pp: 1, qp: j+1}))
yt_rec = sp.simplify(yt.subs({p: 1, q: j, pp: 1, qp: j+1}))
say("D1  reciprocal pair tangency: x_t = %s , y_t = %s" % (xt_rec, yt_rec))
assert sp.simplify(xt_rec - (2*j + 1)/(2*j**2 + 2*j + 1)) == 0
assert sp.simplify(yt_rec - 1/(2*j**2 + 2*j + 1)) == 0
say("D2  x_t / y_t = %s  (= 2j+1 = 2*AM)" % sp.simplify(xt_rec/yt_rec))
med_rec = sp.Rational(2, 1)/(2*j + 1)
say("D3  mediant(1/j, 1/(j+1)) = 2/(2j+1) = 1/AM ;  axis separation 1/j - 1/(j+1) = 1/(j(j+1)),")
say("    so gamma_j^2 = 1 + (axis separation)/4 exactly -- the 1/4 is our offset constant,")
say("    the Ford side contributes only the reciprocal placement. Weak contact, not an invariant.")

def ford_quantities(jj):
    """Natural Ford quantities for both pairs at integer j (mpmath, 50 dps)."""
    jj = mp.mpf(jj)
    g = (2*jj + 1) / (2*mp.sqrt(jj*(jj + 1)))
    q = {}
    # integer pair
    q['int radii ratio'] = mp.mpf(1)
    q['int tangency height'] = mp.mpf('0.5')
    q['Descartes k3/k1'] = mp.mpf(4)
    q['int hyp centre cosh d'] = mp.mpf(3)
    q['mediant radius'] = mp.mpf(1)/8
    # reciprocal pair
    q['rec radii ratio'] = ((jj + 1)/jj)**2
    q['rec sqrt radii ratio'] = (jj + 1)/jj
    q['rec x_t'] = (2*jj + 1)/(2*jj**2 + 2*jj + 1)
    q['rec y_t'] = 1/(2*jj**2 + 2*jj + 1)
    q['rec x_t/y_t'] = 2*jj + 1
    q['rec mediant value'] = 2/(2*jj + 1)
    q['rec mediant radius'] = 1/(2*(2*jj + 1)**2)
    # hyperbolic distance between reciprocal-pair centres
    dx = 1/jj - 1/(jj + 1)
    dy = 1/(2*jj**2) - 1/(2*(jj + 1)**2)
    coshd = 1 + (dx**2 + dy**2) / (2 * (1/(2*jj**2)) * (1/(2*(jj + 1)**2)))
    q['rec hyp centre cosh d'] = coshd
    q['rec hyp centre d'] = mp.acosh(coshd)
    return g, q

names = None
identity_hits, near_misses = [], []
for jj in range(1, 51):
    g, q = ford_quantities(jj)
    if names is None:
        names = list(q.keys())
        identity_hits = {n: True for n in names}
    for n in names:
        if abs(q[n] - g) > mp.mpf('1e-40'):
            identity_hits[n] = False
        elif abs(q[n] - g) < mp.mpf('1e-6'):
            near_misses.append((jj, n, mp.nstr(q[n], 10), mp.nstr(g, 10)))
say("D4  scan j=1..50, 12 natural Ford quantities vs gamma_j:")
say("    quantities holding as identities in j: %s"
    % [n for n in names if identity_hits[n]])
say("    (none expected; gamma_j is not among the natural Ford quantities of either pair)")

# ---------- Part E: framing check ----------
say("E1  psi_j = (1/2) ln((j+1)/j); horocycle Im z = c to Im z = ((j+1)/j) c has")
say("    hyperbolic distance ln((j+1)/j) = 2 psi_j. Exact, but generic log-ratio")
say("    bookkeeping -- framing [I], not a Ford theorem.")
say("")
say("ALL SYMBOLIC ASSERTIONS PASSED")

with open("output.txt", "w") as f:
    f.write("\n".join(out) + "\n")

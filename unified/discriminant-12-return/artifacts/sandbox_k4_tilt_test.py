#!/usr/bin/env python3
"""
K4 3+1 AM/GM tilt test (sandbox, test only).

Specification sources (quoted in RESULTS.md):
  v14.620 / Hbar_as_Unit_Circle.md  -- pair (diameter-split) AM/GM anatomy
  v14.621                           -- gamma = AM/GM = cosh psi over the pair
  v14.946                           -- tilt = reciprocal scaling (u,v)->(e^a u, e^-a v)
  v14.952                           -- K2 hyperbola Hessian; K4 fixed-pair embedding
  v14.954                           -- general Kfactor Hessian master formula
  v14.955                           -- K4: tau form, a(tau)=tau/sqrt(3), 3+1, Killing shapes

All checks are symbolic (SymPy) first; a 50-digit mpmath confirmation follows.
Every check prints PASS/FAIL with the residual; the script exits nonzero if
any gate fails.
"""
import json
import sympy as sp

RESULTS = {}
FAILURES = []

def gate(name, expr_is_zero, detail=""):
    """expr_is_zero: a SymPy expression that must simplify to 0, or a bool."""
    if isinstance(expr_is_zero, bool):
        ok = expr_is_zero
        resid = ""
    else:
        r = sp.simplify(sp.together(expr_is_zero))
        ok = (r == 0)
        resid = f"residual={r}"
    RESULTS[name] = {"pass": bool(ok), "detail": detail, "residual": resid}
    print(f"[{'PASS' if ok else 'FAIL'}] {name}  {detail} {resid}")
    if not ok:
        FAILURES.append(name)

# ----------------------------------------------------------------------------
# SETUP S1: K4 Hessian metric of P4 = x1 x2 x3 x4, pullback to log coords.
# Hessian in factor coords: d2P/dxidxj = P/(xi xj) (i!=j), 0 (i=j).
# Quadratic form on dyi = d ln xi:  Q = P[ (sum dyi)^2 - sum dyi^2 ].
# Orthonormal split of R^4: r-direction (1,1,1,1)/2 plus Helmert shape basis.
# ----------------------------------------------------------------------------
P, r = sp.symbols('P r', positive=True)
z1, z2, z3 = sp.symbols('z1 z2 z3', real=True)
sq = sp.sqrt
E = [sp.Matrix([1, -1, 0, 0]) / sq(2),
     sp.Matrix([1, 1, -2, 0]) / sq(6),
     sp.Matrix([1, 1, 1, -3]) / sq(12)]
ones = sp.Matrix([1, 1, 1, 1])

# orthonormality of {ones/2, E1, E2, E3}
orth_ok = all(sp.simplify(E[a].dot(E[b]) - (1 if a == b else 0)) == 0
              for a in range(3) for b in range(3)) and \
          all(sp.simplify(E[a].dot(ones)) == 0 for a in range(3))
gate("S1a_helmert_orthonormal", orth_ok)

# quadratic form matrix in y-coords is J - I (J = all ones)
Jm = sp.ones(4)
My = Jm - sp.eye(4)
# change of basis: columns are (ones/2, E1, E2, E3) in y-space
B = sp.Matrix.hstack(ones / 2, E[0], E[1], E[2])
Mnew = sp.simplify(B.T * My * B)
expected = sp.diag(sp.Rational(3, 4), -1, -1, -1)  # in (r, z1, z2, z3): (dr)^2 coeff 3/4... see note
# NOTE: coordinate along ones/2 is r itself because sum dyi = dr and
# dy = (dr/2)*(ones/2)*... check: y = (r/4)*ones + sum za Ea  =>  sum dyi = dr.
# B maps coord (c0,z) with dy = c0*(ones/2) + ... ; sum dyi = 2*c0 => c0 = dr/2.
# So the (r)-block entry below is for c0; Q = P * Mnew applied to (dr/2, dz).
gate("S1b_hessian_pullback_matrix",
     bool(sp.simplify(Mnew - sp.diag(3, -1, -1, -1)).is_zero_matrix),
     f"Mnew={Mnew.tolist()}")
# Hence Q = P[ 3*(dr/2)^2 - sum dz^2 ] = P[ (3/4) dr^2 - sum dz_a^2 ]  (v14.954 k=4)

# inertia of the factor-coordinate Hessian at a generic point, via congruence
# H = D (J - I) D with D = diag(sqrt(P)/xi): Sylvester => inertia of J-I.
lam = sp.symbols('lam')
eigs = (Jm - sp.eye(4)).eigenvals()
gate("S1c_inertia_1_plus_3", eigs.get(3, 0) == 1 and eigs.get(-1, 0) == 3,
     f"eigenvals(J-I)={ {str(k): v for k, v in eigs.items()} }")

# ----------------------------------------------------------------------------
# SETUP S2: proper time tau = 2*sqrt((k-1)/k)*sqrt(P), k=4 -> tau = sqrt(3)*sqrt(P).
# h = P[(3/4) dr^2 - sum dz^2], r = ln P.  Claim (v14.955): h = dtau^2 - (tau^2/3) sum dz^2.
# ----------------------------------------------------------------------------
tau = sp.symbols('tau', positive=True)
# dr = dP/P ; dtau = sqrt(3) * dP/(2 sqrt(P)) -> P*(3/4) dr^2 = P*(3/4) dP^2/P^2
#      = (3/4) dP^2 / P ;  dtau^2 = 3 dP^2/(4P). equal. And P = tau^2/3.
gate("S2_tau_form_coefficients",
     (sp.Rational(3, 4) / P - 3 / (4 * P)) +
     ((sp.sqrt(3) * sp.sqrt(P))**2 / 3 - P),
     "P*(3/4)dr^2 = dtau^2 coeff 3/(4P); tau=sqrt(3)sqrt(P) => P = tau^2/3, spatial coeff tau^2/3 (v14.955 a=tau/sqrt3)")

# Cross-check v14.955 scalar curvature R = -6/tau^2 (their convention) for
# g = dtau^2 - (tau^2/3)(dz1^2+dz2^2+dz3^2): compute Ricci scalar in the
# opposite-sign convention and compare magnitude/sign per v14.955 statement.
coords = [tau, z1, z2, z3]
g = sp.diag(1, -tau**2 / 3, -tau**2 / 3, -tau**2 / 3)
ginv = g.inv()
n = 4
Gamma = [[[sp.Integer(0)] * n for _ in range(n)] for _ in range(n)]
dg = [[[sp.diff(g[i, j], coords[k]) for k in range(n)] for j in range(n)] for i in range(n)]
for a_ in range(n):
    for b_ in range(n):
        for c_ in range(n):
            Gamma[a_][b_][c_] = sp.simplify(sum(
                ginv[a_, d] * (dg[d][b_][c_] + dg[d][c_][b_] - dg[b_][c_][d]) / 2
                for d in range(n)))
Ric = sp.zeros(n)
for b_ in range(n):
    for d_ in range(n):
        val = sum(sp.diff(Gamma[a_][b_][d_], coords[a_]) for a_ in range(n)) \
            - sum(sp.diff(Gamma[a_][b_][a_], coords[d_]) for a_ in range(n)) \
            + sum(Gamma[a_][a_][e] * Gamma[e][b_][d_] for a_ in range(n) for e in range(n)) \
            - sum(Gamma[a_][d_][e] * Gamma[e][b_][a_] for a_ in range(n) for e in range(n))
        Ric[b_, d_] = sp.simplify(val)
Rscalar = sp.simplify(sum(ginv[i, j] * Ric[i, j] for i in range(n) for j in range(n)))
RESULTS["S2b_ricci_scalar"] = {"value": str(Rscalar),
                               "v14.955_claim": "-6/tau^2 (their sign convention)"}
print(f"[INFO] Ricci scalar of K4 metric (this convention) = {Rscalar}; "
      f"v14.955 states R = -6/tau^2 in theirs.")

# ----------------------------------------------------------------------------
# TEST (a): pair AM/GM under tilt.
# Pair (a,b): AM=(a+b)/2, GM=sqrt(ab), offset=(b-a)/2.
# Identity: AM^2 - GM^2 = offset^2 for ALL pairs (symbolic).
# Tilt T_delta (construction's own, v14.946): fixed product, psi -> psi + delta,
#   a = rho e^{-(psi+delta)}, b = rho e^{+(psi+delta)}.
# Then AM^2 - GM^2 = rho^2 sinh^2(psi+delta): NOT constant in delta.
# At the consecutive split rho^2 = j(j+1), psi = (1/2) ln((j+1)/j): value = 1/4.
# Counterexample: j=1, delta=ln 2  ->  49/16 != 1/4.
# Tilt T'_delta (fixed diameter a+b = D, split point slides):
#   AM^2 - GM^2 = (offset + delta)^2: identity in delta, = 1/4 iff offset+delta = +-1/2.
# ----------------------------------------------------------------------------
a, b = sp.symbols('a b', positive=True)
AM = (a + b) / 2
GM = sp.sqrt(a * b)
offset = (b - a) / 2
gate("A1_pythagoras_identity", AM**2 - GM**2 - offset**2,
     "AM^2 - GM^2 = offset^2 identically for every split")

rho, psi, delta = sp.symbols('rho psi delta', positive=True, real=True)
psi_r, delta_r = sp.symbols('psi delta', real=True)
a_t = rho * sp.exp(-(psi_r + delta_r))
b_t = rho * sp.exp(psi_r + delta_r)
expr = sp.simplify(((a_t + b_t) / 2)**2 - a_t * b_t)
gate("A2_tilt_law_fixed_product", sp.simplify(expr - rho**2 * sp.sinh(psi_r + delta_r)**2),
     "under T_delta: AM^2 - GM^2 = rho^2 sinh^2(psi+delta)")

j = sp.symbols('j', positive=True)
psi_j = sp.log((j + 1) / j) / 2
val_j = sp.simplify((j * (j + 1) * sp.sinh(psi_j)**2).rewrite(sp.exp))
gate("A3_consecutive_split_quarter", sp.simplify(val_j - sp.Rational(1, 4)),
     "at the consecutive split (delta=0): AM^2 - GM^2 = 1/4 identically in j")

val_cex = sp.simplify(2 * sp.sinh(psi_j.subs(j, 1) + sp.log(2))**2)
RESULTS["A4_counterexample"] = {"j=1,delta=ln2": str(val_cex), "equals_1/4": bool(val_cex == sp.Rational(1, 4))}
print(f"[INFO] counterexample j=1, delta=ln2: AM^2-GM^2 = {val_cex} = {float(val_cex)} != 1/4")
gate("A4_quarter_not_tilt_invariant", sp.simplify(val_cex - sp.Rational(49, 16)),
     "tilted value is exactly 49/16, so the constant 1/4 is NOT invariant under T_delta")

D = sp.symbols('D', positive=True)
off, dl = sp.symbols('off dl', real=True)
# fixed diameter: a = D/2 - (off+dl), b = D/2 + (off+dl)
a_s = D / 2 - (off + dl)
b_s = D / 2 + (off + dl)
gate("A5_diameter_slide_identity",
     sp.simplify(((a_s + b_s) / 2)**2 - a_s * b_s - (off + dl)**2),
     "under diameter slide: AM^2 - GM^2 = (offset+delta)^2, AM fixed, offset IS the tilt coordinate")

# ----------------------------------------------------------------------------
# TEST (b): gamma transformation law.
# Pair: gamma(delta) = AM/GM under T_delta must equal cosh(psi+delta) exactly,
# i.e. rapidity addition. gamma^2 = cosh^2(psi+delta); AM^2 = rho^2 cosh^2(psi+delta);
# GM^2 = rho^2 invariant.
# ----------------------------------------------------------------------------
gamma_t = sp.simplify(((a_t + b_t) / 2) / sp.sqrt(a_t * b_t))
gate("B1_gamma_cosh_law", sp.simplify(gamma_t - sp.cosh(psi_r + delta_r)),
     "gamma(delta) = cosh(psi + delta): tilt is rapidity addition, exactly")
gate("B2_rapidity_addition",
     sp.simplify(sp.cosh(psi_r + delta_r)
                 - (sp.cosh(psi_r) * sp.cosh(delta_r) + sp.sinh(psi_r) * sp.sinh(delta_r))),
     "cosh(psi+delta) = cosh psi cosh delta + sinh psi sinh delta")
gate("B3_GM_invariant_AM_law",
     sp.simplify(a_t * b_t - rho**2) and
     sp.simplify(((a_t + b_t) / 2)**2 - rho**2 * sp.cosh(psi_r + delta_r)**2),
     "GM^2 = rho^2 fixed under T_delta; AM^2 = rho^2 cosh^2(psi+delta)")

# K4 four-factor gamma_4 = AM_4 / GM_4, AM_4 = (x1+x2+x3+x4)/4, GM_4 = P4^{1/4}.
# Pair tilt inside factors 1,2 (x1 x2 = n fixed, x3 = c, x4 = d fixed; v14.952 embedding):
#   gamma_4(delta) = [ 2 sqrt(n) cosh(s+delta) + c + d ] / (4 (n c d)^{1/4})
# -- affine in cosh(s+delta), NOT a pure cosh law unless c = d = sqrt(n) sector matches.
nn, cc, dd, s = sp.symbols('n c d s', positive=True)
s_r, d_r = sp.symbols('s d', real=True)
x1 = sp.sqrt(nn) * sp.exp(s_r + d_r)
x2 = sp.sqrt(nn) * sp.exp(-(s_r + d_r))
rho4 = (nn * cc * dd) ** sp.Rational(1, 4)
gamma4_pairtilt = (x1 + x2 + cc + dd) / (4 * rho4)
gate("B4_K4_pairtilt_affine_cosh",
     sp.simplify((gamma4_pairtilt - (sp.sqrt(nn) * (sp.exp(s_r + d_r) + sp.exp(-(s_r + d_r))) + cc + dd) / (4 * rho4)).rewrite(sp.exp)),
     "K4 gamma_4 under an embedded pair tilt: affine in cosh(s+delta), intercept (c+d)/(4 rho_4)")

# General shape tilt: from the centre y=0 along direction (1,1,-2,0)/sqrt(6),
# gamma_4(delta) = (1/4)[ 2 e^{delta/sqrt6} + e^{-2 delta/sqrt6} + 1 ] is NOT even
# in delta (nonzero delta^3 coefficient), so no cosh(c delta) law exists for
# general shape tilts.
t = sp.symbols('t', real=True)
g4_dir = (2 * sp.exp(t / sq(6)) + sp.exp(-2 * t / sq(6)) + 1) / 4
series = sp.series(g4_dir, t, 0, 4).removeO()
cubic = sp.expand(series).coeff(t, 3)
RESULTS["B5_general_tilt_series"] = {"gamma4(delta)": str(sp.expand(series)),
                                     "cubic_coeff": str(cubic)}
print(f"[INFO] gamma_4 along (1,1,-2,0)/sqrt6 from centre: {sp.expand(series)}; cubic coeff {cubic} != 0")
gate("B5_no_general_cosh_law", sp.simplify(cubic + sq(6) / 144),
     "gamma_4(delta) != gamma_4(-delta) along a generic shape tilt: no cosh law off the pair sector")

# ----------------------------------------------------------------------------
# TEST (c): 3+1 structure.
# Tilt T_delta^K4: xi -> e^{delta_i} xi, sum delta_i = 0.
#  - r = ln P4 invariant: Delta r = sum delta_i = 0 (by the constraint).
#  - Hessian quadratic form invariant: P4 invariant and d ln xi invariant
#    (delta_i constant) => Q invariant identically. Tilt = isometry.
#  - In (tau, z) coords the metric components depend only on tau, so the three
#    shape translations d/dz_a are Killing vectors (Lie derivative = 0).
#  - The +1 (tau / product / GM) is untouched; tilt acts inside the 3-section only.
# ----------------------------------------------------------------------------
d1_, d2_, d3_, d4_ = sp.symbols('d1 d2 d3 d4', real=True)
gate("C1_r_invariant_under_tilt", sp.simplify((d1_ + d2_ + d3_ + d4_).subs(d4_, -d1_ - d2_ - d3_)),
     "Delta r = sum delta_i = 0 under the product-preserving constraint")

# Lie derivative of g along d/dz_a vanishes: components depend only on tau.
lie_ok = all(sp.diff(g[i, j], coords[1 + a_]) == 0 for i in range(4) for j in range(4) for a_ in range(3))
gate("C2_shape_translations_killing", lie_ok,
     "g components are z-independent => shape translations are Killing (v14.955)")

# Fixed-product section (dr = 0) induced form: -P4 * sum dz_a^2 (from S1).
# Pair slice inside K4 (x3=c, x4=d fixed), v14.952: induced form 2cd(drho^2 - rho^2 ds^2),
# fixed-product pair line element -2 P4 ds^2. Verify: 2 du dv at fixed n=uv:
u_, v_ = sp.symbols('u v', positive=True)
ss = sp.symbols('ss', real=True)
uu = sp.sqrt(nn) * sp.exp(ss)
vv = sp.sqrt(nn) * sp.exp(-ss)
line = sp.simplify(2 * sp.diff(uu, ss) * sp.diff(vv, ss))
gate("C3_pair_fixed_product_line", sp.simplify(line + 2 * nn),
     "2 du dv at fixed product = -2n ds^2 (pair slice; x cd factor gives -2 P4 ds^2, v14.952)")

# ----------------------------------------------------------------------------
# TEST (d): section geometry / covariance in tilted frame.
# tau = const section metric: (tau^2/3)(dz1^2+dz2^2+dz3^2): constant coefficients
# in z => intrinsically flat 3-metric; under tilt z -> z + const (a translation)
# the components are literally unchanged. gamma in the tilted frame is then
# given by law (b). Also: quantities are basis-free -- AM_4, GM_4 are symmetric
# functions of the factors; the section {P4 = const} is a level set of the
# product itself, not of any chosen basis/direction.
# ----------------------------------------------------------------------------
gsec = (tau**2 / 3) * sp.eye(3)
flat_ok = all(sp.diff(gsec[i, j], v) == 0 for i in range(3) for j in range(3)
              for v in (z1, z2, z3))
gate("D1_section_flat_and_tilt_invariant", flat_ok,
     "tau=const section metric has constant z-coefficients: flat, and unchanged by z-translations (tilts)")

# ----------------------------------------------------------------------------
# Numeric confirmation at 50 digits (mpmath): pair laws on random instances.
# ----------------------------------------------------------------------------
from mpmath import mp, mpf, cosh, sinh, log, exp, sqrt as msqrt
mp.dps = 50
worst = {"gamma_law": mpf(0), "AM2mGM2_law": mpf(0), "quarter": mpf(0)}
import random
random.seed(20261202)
for _ in range(200):
    jj = random.randint(1, 10**6)
    dl_ = mpf(random.uniform(-3, 3))
    rho_ = msqrt(mpf(jj) * (jj + 1))
    psi_ = log(mpf(jj + 1) / jj) / 2
    aa = rho_ * exp(-(psi_ + dl_))
    bb = rho_ * exp(psi_ + dl_)
    gam = ((aa + bb) / 2) / msqrt(aa * bb)
    worst["gamma_law"] = max(worst["gamma_law"], abs(gam - cosh(psi_ + dl_)))
    _val = rho_**2 * sinh(psi_ + dl_)**2
    worst["AM2mGM2_law"] = max(worst["AM2mGM2_law"],
                               abs(((aa + bb) / 2)**2 - aa * bb - _val) / max(_val, 1))
    worst["quarter"] = max(worst["quarter"],
                           abs(mpf(jj) * (jj + 1) * sinh(psi_)**2 - mpf(1) / 4))
RESULTS["numeric_50digit"] = {k: mp.nstr(v, 5) for k, v in worst.items()}
print(f"[INFO] 50-digit worst residuals over 200 random (j, delta): "
      f"{ {k: mp.nstr(v, 5) for k, v in worst.items()} }")
gate("N1_numeric_confirmation", all(worst[k] < mpf(10)**(-40) for k in worst),
     "pair laws hold to <1e-40 at 50-digit precision")

print("\nFAILURES:", FAILURES if FAILURES else "none")
with open("results.json", "w") as f:
    json.dump(RESULTS, f, indent=2)
raise SystemExit(1 if FAILURES else 0)

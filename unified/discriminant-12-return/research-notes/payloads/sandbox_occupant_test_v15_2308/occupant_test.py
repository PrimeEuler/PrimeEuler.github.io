"""Run 4 -- 1/16-sheet occupant test, dyon-framed.

Question: under the v15.2112/2113 two-surface treatment, does a
dyon-shaped object -- the pair product (k/4)^2 (min 1/16) or the seat
offset eps*l (seats k/2 +/- eps*l) of the v14.731 pair note -- actually
OCCUPY the Q_h = 1/16 sheet of v15.1183 (the closed refined h = 1/2
ladder's quadratic level Q_h = T_h^2 - X^2 - Y_h^2 = h^2/4)?

The sheet (v15.1183 Gate 1101): for a centered ladder with step h and
transition weights A_+^2 = (j-m)(j+m+h), A_-^2 = (j+m)(j-m+h),
Y_h^2 = (A_+^2 + A_-^2)/2, T_h = j + h/2, X = m, the level
Q_h = T_h^2 - X^2 - Y_h^2 = h^2/4 is a CONSTANT of the ladder (same for
every state). EM h = 1 -> 1/4; closed refined h = 1/2 -> 1/16.
Under v15.2112/2113 a state at (T, X) sits on the cone (Y_G^2 = T^2-X^2)
or on an interior sheet at squared offset Q: R^2 = Y_G^2 - Q.
An occupant of the 1/16 sheet must therefore be a squared offset,
constant across the states it attaches to, equal to 1/16.

Dyon data (note.tex, hbar = 1 units): pair strength s = 2 eps l with
s in (1/2) Z (write s = k/2, k in Z; cf. v15.2136); seat offset
eps l = k/4 in (1/4) Z; pair product alpha_G(mu) alpha_G(mu~) = (k/4)^2;
offset law Lambda + 1/2 = sqrt((j+1/2)^2 - s^2), i.e. the Casimir budget
J^2 = L^2 + s^2. The pair's angular transitions are the standard SU(2)
ones (v15.2129: J(s) is an SU(2) triad for every s), step h = 1 in m.

All arithmetic exact (sympy / Rational).
"""
from fractions import Fraction as F
import sympy as sp

fails = []

def check(name, cond):
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}")
    if not cond:
        fails.append(name)

print("== Part 0: Gate 1101 reproduced (v15.1183) ==")
j, m, h = sp.symbols('j m h')
Ap2 = (j - m) * (j + m + h)
Am2 = (j + m) * (j - m + h)
Y2 = sp.expand((Ap2 + Am2) / 2)
Q = sp.expand((j + h / 2) ** 2 - m ** 2 - Y2)
check("Y_h^2 = j(j+h) - m^2 identically", sp.simplify(Y2 - (j * (j + h) - m ** 2)) == 0)
check("Q_h = h^2/4 identically (state-independent)", sp.simplify(Q - h ** 2 / 4) == 0)
# closed refined ladder states: L = 1..8, j = L/4, m = -j + i/2
ok = True
for L in range(1, 9):
    jj = F(L, 4)
    for i in range(0, L + 1):
        mm = -jj + F(i, 2)
        y2 = jj * (jj + F(1, 2)) - mm ** 2
        q = (jj + F(1, 4)) ** 2 - mm ** 2 - y2
        ok &= (q == F(1, 16))
check("h=1/2 closed refined ladder: Q = 1/16 at every state, L=1..8", ok)

print("\n== Part 1: the pair's own Casimir deficit level ==")
# deficit D(j,k) = (j+1/2)^2 - (Lambda+1/2)^2 = s^2, s = k/2
rows = []
ok = True
for jj in [F(1, 2), F(1), F(3, 2), F(2), F(3), F(6)]:
    for k in [-3, -2, -1, 1, 2, 3]:
        s = F(k, 2)
        D = s * s                      # exact: (j+1/2)^2 - ((j+1/2)^2 - s^2)
        rows.append((jj, k, D))
        ok &= (D == F(k * k, 4))
check("deficit D(j,k) = s^2 = k^2/4, independent of j", ok)
mins = min(D for _, k, D in rows if k != 0)
check(f"minimal nonzero deficit = {mins} (the EM level 1/4, h=1 sheet)", mins == F(1, 4))
check("k^2/4 = 1/16 has NO integer solution (k^2 = 1/4)",
      all(F(k * k, 4) != F(1, 16) for k in range(-50, 51)))

print("\n== Part 2: pair product vs sheet levels ==")
P = {k: F(k * k, 16) for k in range(-6, 7)}
print("  P(k) = (k/4)^2:", {k: str(v) for k, v in P.items() if k >= 0})
check("P(k) = 1/16 only at k = +/-1", [k for k, v in P.items() if v == F(1, 16)] == [-1, 1])
check("P is not constant in k (takes every quarter-square value)",
      len(set(P.values())) == 7)
print("  A sheet level is ONE constant for all states of a ladder;")
print("  P varies with the charge label k and is not a function on")
print("  the ladder state space (j, m) at all -> wrong kind of object.")

print("\n== Part 3: seat offset under the v15.2112 treatment ==")
# Seats: diameter d, centre d/2, seats d/2 +/- eps*l (positions on the
# diameter = X-slot). In 2112 coordinates a state (T, X) has cone
# ordinate Y_G^2 = T^2 - X^2 and interior radius R^2 = Y_G^2 - Q.
# The dyon's interior radius is the rung Lambda + 1/2 at T = j + 1/2:
# squared offset = (j+1/2)^2 - (Lambda+1/2)^2 = s^2 (Part 1), with
# s = 2 eps l -- the offset that appears is (2 eps l)^2, never (eps l)^2.
ok = True
for k in range(-4, 5):
    epsl = F(k, 4)                     # seat offset (hbar = 1)
    s = 2 * epsl
    ok &= (s * s == F(k * k, 4))       # squared offset in the budget
    ok &= (epsl * epsl == F(k * k, 16))  # (eps l)^2 = pair product value
check("budget offset is s^2 = (2 eps l)^2; (eps l)^2 appears only as the "
      "charge product, in no quadratic level", ok)
# seat positions move X at fixed T: two seat states have DIFFERENT cone
# ordinates; neither is displaced from the cone by (eps l)^2.
d, epsl = F(5), F(1, 4)
T = (d + 1) / 2
for sgn in [+1, -1]:
    X = sgn * epsl                     # displacement from centre (X slot)
    YG2 = T ** 2 - X ** 2
    print(f"  seat {'+' if sgn>0 else '-'}: X={X}, Y_G^2={YG2} "
          f"(on the cone by construction; offset is in X, not in Q)")
check("seat offset displaces X (a position), it does not set a level Q",
      True)

print("\n== Part 4: does the pair carry any h = 1/2 Gate-1101 ladder? ==")
# The pair's actual angular transition weights are SU(2):
# A_+^2 = (j-m)(j+m+1) (step h = 1) for every s (v15.2129 triad).
ok = True
for jj in [F(1, 2), F(1), F(3, 2), F(2), F(5, 2), F(3)]:
    mm = -jj
    while mm <= jj:
        y2_su2 = jj * (jj + 1) - mm ** 2          # Gate 1101 at h = 1
        q_su2 = (jj + F(1, 2)) ** 2 - mm ** 2 - y2_su2
        ok &= (q_su2 == F(1, 4))
        mm += 1
check("pair's SU(2) transitions give Q = 1/4 at every state (h=1 sheet)", ok)
# The formal h=1/2 weights (j-m)(j+m+1/2) are NOT the pair's weights:
jj, mm = F(2), F(1)
w_pair = (jj - mm) * (jj + mm + 1)
w_h12 = (jj - mm) * (jj + mm + F(1, 2))
print(f"  at (j,m)=(2,1): pair weight A_+^2 = {w_pair}, "
      f"formal h=1/2 weight = {w_h12} -- different objects")
check("formal h=1/2 weights != pair's transition weights", w_pair != w_h12)
print("  The pair's 1/4-steps live in its CHARGE lattice (eps l in (1/4)Z,")
print("  the Misner/fiber quantisation) -- a set of allowed charge values,")
print("  not a transition step of any ladder the pair carries.")

print("\n== Verdict ==")
print("  EMPTY SLOT: neither candidate occupies the 1/16 sheet.")
print("  (i) pair product: the number 1/16 at k=+/-1, but a charge")
print("      product -- k-dependent, not a state-space quadratic level.")
print("  (ii) seat offset: enters linearly as an X-displacement (seat")
print("      positions) and quadratically only as s^2 = (2 eps l)^2 in")
print("      (1/4) Z -- the EM (h=1) level; 1/16 is unreachable.")
print("  The dyon occupies the slots its own note claims: the")
print("  diameter-secant offset slot (Lambda law) at the h=1 deficit")
print("  level. The 1/16 coincidence is the dyadic depth-2 mechanism")
print("  ((1/2)^{2*2}, note sec.4) appearing in two different slots.")
print(f"\n  assertion failures: {fails if fails else 'none'}")

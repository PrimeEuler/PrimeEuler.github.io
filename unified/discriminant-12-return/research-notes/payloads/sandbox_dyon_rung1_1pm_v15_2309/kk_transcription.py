"""Run 5, part 2 -- gravity: what transcribes, what obstructs.

(A) The KK sector transcription [D, conditional]. In the Rung 4b
Kaluza-Klein formulation (cross-checked in v15.2132 Task B), the
m--l cross interaction at 1PM runs through the KK photon: the KK
gauge field A^KK = g_{mu 5} sector, whose electric-type source is the
fiber momentum eps (the pair's electric member) and whose
magnetic-type source is the KK monopole (NUT) charge l, with the
fibration form omega = 2 l cos(theta) dphi -- fiber weight 2
(v15.2132: nabla x omega = nabla V forces a = 2l in the GH core;
fiber period T_tau = 8 pi l from smoothness). The KK photon sector is
an ordinary U(1) gauge sector, so part 1's computation applies
verbatim with the substitution
    e -> eps,   g -> l_eff with the monopole potential carrying the
    fiber weight: A_phi^{KK} = (2l)(1 - cos theta) pattern, i.e. the
    effective magnetic coupling in the string phase is 2l.
The two-dyon string phase in the KK sector is therefore
    Phi_str^KK = -2 pi (eps1 (2 l2) - eps2 (2 l1)) * W,
and amplitude-level string independence in this sector is
    eps1 l2 - eps2 l1 in (1/4) Z   -- Input 1's QUARTER lattice,
obtained at amplitude level, with the quarter traced to the fiber
weight 2 exactly as in the charge-level derivation. Consistency: the
diagonal products eps_i l_i in (1/4) Z are Input 1 itself (v14.731 /
v15.2132 Input 1 REPRODUCED); the amplitude condition constrains the
antisymmetric cross combination, which the charge-level condition
alone does not fix -- it is the genuinely amplitude-level content.

(B) The obstruction, faced directly [literature + scope]. The full
Rung 1 deliverable as posed in EFT_PATH.md was the 1PM amplitude from
a two-potential (Zwanziger-pattern) LINEARIZED GRAVITY action:
h coupled to m, a dual potential h~ coupled to l, with the Misner
string as h~'s Dirac string. That action does not exist as a local
covariant functional: the dual graviton is not a gauge field of
Zwanziger type -- its covariant formulations (Henneaux-Teitelboim
prepotentials; Curtright mixed-symmetry field) do not admit a
minimal worldline coupling for l of the form the transcription
needs, and published linearized-gravity dyon amplitudes carry
specific duality-breaking terms that a would-be two-potential
worldline action must reproduce or explain; this run does neither.
The KK route evades the obstruction only by leaving 4D two-potential
language: the 'dual potential' there is the KK photon, an ordinary
vector, and the pure tensor (h, h~) cross sector has no KK-photon
analogue computed here.

Status bookkeeping (exact):
  em_amplitude_string_independence   = DERIVED (part 1)
  kk_sector_amplitude_condition      = DERIVED, conditional on the
                                       Rung 4b KK formulation
  full_1PM_two_dyon_amplitude        = NOT DERIVED
  two_potential_gravity_action       = OBSTRUCTED (no local covariant
                                       Zwanziger-type dual action)
  rung1_1PM                          = PARTIAL
"""
from fractions import Fraction as F

fails = []
def check(name, cond):
    print(f"  [{'PASS' if cond else 'FAIL'}] {name}")
    if not cond:
        fails.append(name)

print("== KK-sector amplitude condition: arithmetic ==")
# Factor bookkeeping: the EM template (part 1) gives, for a monopole
# potential A_phi = g (1 - cos theta), the condition e g in (1/2) Z.
# The KK monopole potential carries the fiber weight 2,
# A_phi^KK ~ (2l)(1 - cos theta), so the substitution is
# e -> eps, g -> 2l, and the condition reads
#   eps (2l) in (1/2) Z   <=>   eps l in (1/4) Z,
# cross form: eps1 (2 l2) - eps2 (2 l1) in (1/2) Z
#          <=> eps1 l2 - eps2 l1 in (1/4) Z.
# The script checks the lattice arithmetic of the stated condition.
ok = True
for q1 in range(-4, 5):
    for q2 in range(-4, 5):
        # eps_i l_j / hbar = q/4 points on the quarter lattice
        cross = F(q1, 4) - F(q2, 4)          # eps1 l2 - eps2 l1 sample
        ok &= (cross * 4).denominator == 1   # in (1/4) Z
check("quarter-lattice points give cross combination in (1/4)Z", ok)
# and the EM half would be the answer WITHOUT the fiber weight 2:
ok = all((F(q, 2) * 2).denominator == 1 for q in range(-4, 5))
check("sanity: EM template factor (eg in (1/2)Z) arithmetic consistent", ok)
print(f"\n  assertion failures: {fails if fails else 'none'}")
print("  rung1_1PM = PARTIAL (see module docstring / RESULTS.md)")

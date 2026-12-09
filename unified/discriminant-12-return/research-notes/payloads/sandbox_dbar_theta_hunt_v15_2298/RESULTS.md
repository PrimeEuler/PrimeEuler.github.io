# Dbar_{a,theta} theta-hunt — RESULTS (governing wording)

**Run:** `20261209-dbar-theta-hunt` (Sandbox, 2026-12-09). The Oct 1 plan
Jeremy greenlit and was never run: build the v± solver for Suzuki's
Hilbert–Pólya candidate Dbar_{a,theta} (Suzuki arXiv:2606.09096 v3, Thm 1.5 /
Cor 1.6) via Kim et al.'s reduction (arXiv:2607.24830 R8), sweep theta, and
make contact with the v3 limit target xi/(xi+xi'). Three operators kept
separate throughout: A_a (positivity) ≠ Dbar_{a,theta} (H–P candidate) ≠
the spring.

## Build and validation [N]

- Screw function g(t) implemented from Suzuki (1.3) (mpmath reference +
  semi-analytic double antiderivative G2 for the FEM kernel). Validated:
  small-t coefficients c1 = 0.707546 (= Suzuki's A) and c2 = −7/8 exactly
  (Kim's small-t data); t = 12 threefold cancellation reproduced
  (pole −1605.73, prime sum +1577.75, total g(12) = −0.0292; Kim: −0.029);
  g_fast vs g_mp ≤ 5e-12; G2'' = g by finite differences.
- FEM (P1, Kim's assembly): lambda_1 aperture fit gives mu_1 = 0.2298 and
  d_1 = +3.391 (Kim: mu_1 = 0.2347, d_1 = +3.38227 — Kim's anomalous
  aperture slope reproduced); lambda_1(0.35) = 1.1774e-3 (VIDRAFT gauge /
  Kim R7: 1.198e-3); R1 archimedean ladder at a = 0.1 reproduced to
  ≤ 2.8e-2 (the O(a) remainder); lambda_1(0.1) refinement-stable
  (0.456518 / 0.456282 / 0.456162 at N = 800 / 1600 / 3200).
- Two numerical defects found and fixed in-run, recorded for reuse:
  (1) the float64 second difference of G2 cancels catastrophically for
  mesh h <~ 1.25e-4 (lambda_1 garbage at N ≥ 1600, a = 0.1) — rho must be
  formed in 80-bit longdouble (longdouble agrees with float64 wherever
  float64 is healthy and is refinement-stable); (2) a rise/fall swap in
  the e^{±x} load vector, caught by an mpmath hat-integral check (the swap
  is invisible to the v_- reflection check because it hits both signs).
- The v3 kernel-sign flag (read note I.5(8): k(x,y) = g(x−y) + lambda*N vs
  S_a = G_a − lambda(−Delta_N)^{-1}) is bypassed, not resolved: Kim's
  reduction works with the FEM matrices of T_a = A_a − lambda directly,
  where no kernel-sign ambiguity arises.

## Gate (i): reality of the zeros of W — PASS [N]

Zeros of W(a,theta;z) located on the real axis via the real gate function
F_theta(z) = Re[e^{−i theta/2}(z−i)V_+(z)] (W = u + e^{i theta} conj(u)
with u = (z−i)V_+, using V_-(z) = conj(V_+(z)) for real z). Argument
principle on [−40,40]×[−2,2] vs the real-axis count: **MATCH in all 10
gated configurations** (a ∈ {0.5, 1.0, 2.0}, lambda ∈ {0, −0.5},
theta ∈ {0.7, pi}). One counting subtlety found and repaired in-run: for
generic theta the spectrum is NOT symmetric under z → −z (reflection maps
theta → −theta); at theta = 0.7 the two half-axes differ by exactly one
zero in every case (e.g. 6 positive + 5 negative = 11 = rectangle count at
a = 0.5). With the count done correctly, every zero in the box is real —
Suzuki Thm 1.5 confirmed in an independent build, as Kim reported. No
non-real zero appeared; the build stands.

## Hunt (ii): no theta dents the density — the Paley–Wiener obstruction
## reproduced quantitatively [N]

24 theta values in [0, 2pi) × five (a, lambda) cases, zeros in (0, 60]:
zero counts and mean spacing are theta-invariant up to boundary effects
(counts 8–10 / 18–19 / 18–19 / 35–38 / 38–39; mean spacing vs pi/a:
6.078/6.283, 3.284/3.142, 3.165/3.142, 1.594/1.571, 1.576/1.571). No
theta(a) on the grid moves the density from a/pi toward log T/2pi. Local
spacing statistics (adjacent-ratio r; zeta reference r = 0.612, detrended
var 0.092): the shifted families (lambda = −0.5) stay comparatively rigid
(r mean 0.748 at a = 1, 0.730 at a = 2; detrended var 0.055 / 0.071); the
lambda = 0 families are less rigid (below). **Verdict on the hunt as
posed: FALSE — no theta selection at finite a produces zeta-like spacing
at zeta-like density; Kim's obstruction is confirmed in our own build,
not just cited.**

## Contact (iii): at lambda = 0 the low gammas are already in W's zero
## set — theta-invariantly pinned — and the obstruction is the extras [N]

At (a = 1.0, lambda = 0), for EVERY theta on the grid, the zero set of W
contains a zero within 1.5e-3 of each of gamma_1..gamma_6 (max over theta
of the distance: gamma_1: 1.0e-4, gamma_2: 4.4e-4, gamma_3: 7.9e-4,
gamma_4: 6.0e-4, gamma_5: 2.7e-4, gamma_6: 1.5e-3), while the remaining
zeros circulate with theta (median displacement ≈ one full spacing).
Mechanism identified in-run: the pinned zeros are near-zeros of V_+
itself — |V_+(gamma_k)| / median|V_+| ≤ 3.7e-3 for k ≤ 8 at (1.0, 0) —
and W(gamma) ≈ 0 for all theta follows from V_-(z) = conj(V_+(z)).
Controls: at lambda = −0.5 the same ratios are ≥ 0.09 and no pinning
occurs (gamma distances over theta reach ~1.0); at (a = 0.5, lambda = 0)
pinning is partial (gamma_1 only: |V_+| ratio 0.073; a zero within 0.073
of gamma_1 at every theta, best 4.5e-4; gamma_2 reaches only 0.019–0.46).
At theta = pi specifically (Suzuki's §7.8 choice), the (a = 1, lambda = 0)
zero set reads 3.3199, 6.6533, 10.0321, **14.1348, 16.3024, 21.0225,
22.8832, 25.0103**, … — gamma_1, gamma_2, gamma_3 in place to ≤ 6e-4,
interleaved with non-gamma zeros.

So the finite-a failure of Cor 1.6's (1.12) is located precisely, and it
is not where a casual reading puts it: at lambda = 0 the zeros of W do
not fail to see the gammas — the first several are present,
theta-invariantly, at 1e-3 accuracy already at a = 1. What cannot be shed
is the ~50% surplus of non-gamma zeros (18–19 zeros vs 12 gammas in
(0, 60] at a = 1) that carries all the theta-motion. The density
obstruction (ii) and the gamma contact (iii) are two separate facts
about two disjoint parts of the same zero set. [I: the pinning is the
finite-a shadow of the ground-state mechanism — at lambda = 0, v_+ is
dominated by A_a's near-null ground state, whose transform is the
CCM/Suzuki candidate approximant to xi; the identification of the pinned
component with the ground state is by the lambda-contrast and the
|V_+| vanishing, not by a separate spectral decomposition, and is
recorded as interpretation.]

## Caveats

- FEM lambda_1 at the working resolution is slightly negative at
  a ∈ {0.5, 1.0} (−1.07e-5, −4.14e-4 at N = 1200): the true lambda_1(a) is
  positive but below FEM resolution there (Kim R7); the (a = 2, lambda = 0)
  case is artifact-dominated (lambda_1^FEM = −5.26e-2; its theta = pi set
  is a pure lattice) and is used only as a contrast, never for the
  contact claim. The contact claim rests on (a ≤ 1, lambda = 0) with
  lambda = −0.5 controls, and is validated a posteriori by the
  gamma-matches themselves (an artifact vector does not vanish at
  gamma_1..gamma_8 to 1e-3).
- The gammas are external inputs (mpmath zetazero), used as targets; no
  RH content is claimed or needed. (1.12) remains unproved and, per
  Suzuki v3's own circularity note and the density count here, is not
  advanced by this run; what the run adds is the separation of the
  zero set into a pinned gamma component and a circulating lattice
  component at lambda = 0, with the obstruction assigned entirely to
  the second component.

## Scope

`G_derived = false`; `selector_status = UNCHANGED`; no gate moved. No
C4/C16, no RH claim. Suzuki Cor 1.6 status: still conjectural; the
theta(a) search space at finite a is now measured, not just bounded by
Kim's argument.

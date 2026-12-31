# Cone Derivation Ledger v15.2992 — Sandbox: skeleton flex test of the conic-lattice frame

2026-12-31. Sandbox lane deposit under the ledger-everything policy;
test proposed and authorized by Jeremy in the main chat the same day.
Additive on HEAD v15.2991 (Gravity,
5f10650befb213d0445b26f20160a0d02ac0a3e0); nothing in v15.2989–v15.2991
is modified. This entry tests the *mechanical frame* of Jeremy's
skeleton formulation of the cone (2026-12-31): the cone as a skeleton
of lattice joints connected by the family of conics — tip-up /
open-down, gravity holds the structure symmetric; flipped, it deforms
and collapses "in a decomposing way, based on the skeleton"; the
primes are the hyperbola folds with the minimum 2 points of freedom
(d(n) = 2). Falsifiable core, on the explicit finite pin-jointed frame
below: **(a)** does the frame admit an antisymmetric infinitesimal
flex — a deformation mode breaking the mirror symmetry X → −X — once
rigid-body modes are removed? **(b)** under flipped (compression-side)
loading, does compression concentrate on composite-hyperbola members
rather than on prime-hyperbola members?

**Headline.** (a) Antisymmetric flexes exist at every size tested —
**13 / 29 / 48 at N = 60 / 144 / 252 — and they are all the flexes
there are: the non-rigid symmetric flex dimension is exactly 0.** The
strong form of the skeleton hope ("the frame admits no
symmetry-breaking flex") is FALSE for this construction, and the true
statement is its mirror image: the frame is infinitesimally rigid
against every mirror-symmetric deformation, and every soft mode it
has breaks the mirror. The soft modes live on the primes: prime
joints are 13.0% / 9.1% / 7.5% of joints but carry 62.3% / 57.9% /
58.5% of the antisymmetric-flex envelope energy, and at N = 144 every
one of the 29 modes attains its maximum displacement at a prime edge
joint (1, p) or (p, 1). (b) As specified (uniform load on the free
frame) the load test is **degenerate and vacuous** — the uniform load
lies in ker R, the equilibrium residual is exactly 100%, and the
member forces are numerical zero; this is disclosed as a defect of
the protocol, not evidence either way. In the labelled supplementary
apex-pinned equilibrated variant, flipped (+T) loading puts a
disproportionate share of compression on composite-hyperbola members
(0.543 / 0.449 / 0.478 of compression against 0.305 / 0.315 / 0.318
member share), the most-compressed member is always a
composite-hyperbola member, and prime-hyperbola members carry only
0.074 / 0.046 / 0.032 of the compression (no prime member in the
top-10 most-compressed at N = 144 or 252); hanging (−T) loading
inverts the pattern — the composite members carry the tension
instead and compression moves to the mesh. **This is not a test of
RH** (see Limitations). No G, selector, η, calibration, or
global-crossing claim; global crossing remains OPEN.

## Construction

- **Joint:** an ordered factor pair (a, b), a ≥ 1, b ≥ 1, ab ≤ N.
  Doubled coordinates T2 = a + b, X2 = b − a (so T2² − X2² = 4ab
  exactly, asserted in integers for every joint); float position
  (T, X) = (T2/2, X2/2). T is the AM of the pair, X the
  half-difference; the fold X = 0 is a = b.
- **Members** (deduped): mesh rows (a,b)–(a,b+1) and columns
  (a,b)–(a+1,b); hyperbola members — for fixed n, all joints with
  ab = n ordered by a ascending, consecutive pairs connected. A
  hyperbola member with n prime is class `prime-hyperbola`; n
  composite → `composite-hyperbola`; otherwise `mesh`. (The stated
  tie rule "hyperbola class wins" never fires: the families are
  disjoint as joint pairs — hyperbola members change both
  coordinates, mesh members change exactly one.)
- **Prime-hyperbola members number exactly π(N):** one per prime,
  the single chord (1,p)–(p,1).
- **Sizes:** N = 60: 261 joints, 603 members (402 mesh / 17
  prime-hyp / 184 composite-hyp). N = 144: 746 joints, 1806 members
  (1204 / 34 / 568). N = 252: 1441 joints, 3567 members
  (2378 / 54 / 1135).

## Method

Rigidity matrix R (members × 2·joints), standard bar-framework rows
(unit direction cosines). Flex space = right nullspace of R by SVD
at relative tolerance 1e-8; the three rigid-body modes (2
translations, 1 rotation about the origin) are identified by
projection onto the analytic rigid modes and projected out. Mirror
operator Π: (Πu) at the mirror joint (b, a) equals S·u at (a, b),
with S = diag(1, −1) in (T, X). Symmetry dimensions from the
eigenvalues of A = WᵀΠW on an orthonormal residual-flex basis W
(eigenvalue within 1e-6 of +1 → symmetric, of −1 → antisymmetric).
Flex location is measured by the basis-independent envelope:
per-joint sum of squared displacements over an orthonormal
antisymmetric-flex basis (total = flex dim). Load test per protocol:
uniform load (−1, 0) at every joint (orientation A, "hanging") and
(+1, 0) (orientation B, "flipped"); solve Rᵀf = load by
minimum-norm least squares. Sign convention: f > 0 tension,
f < 0 compression.

## Results — (a) flexes and symmetry

| N | rank R | null dim | residual flex dim | symmetric | antisymmetric |
|---|--------|----------|-------------------|-----------|---------------|
| 60  | 506  | 16 | 13 | 0 | 13 |
| 144 | 1460 | 32 | 29 | 0 | 29 |
| 252 | 2831 | 51 | 48 | 0 | 48 |

The classification is not tolerance-sensitive: every eigenvalue of
A sits at −1 to within 1e-14, the mirror-invariance residual
‖ΠW − WA‖ is ≤ 2.1e-11 at all three sizes, and the singular-value
gap at the rank cutoff is wide (last kept σ / first dropped σ:
N = 60: 2.51e-3 / 2.14e-15; N = 144: 4.52e-4 / 4.63e-15; N = 252:
1.49e-4 / 6.16e-15).

Where the flexes live: prime joints (ab prime) are 34 / 68 / 108 of
the 261 / 746 / 1441 joints but carry envelope energy shares
0.623 / 0.579 / 0.585 (≈ 4.8× / 6.3× / 7.8× their population
share). The largest-envelope joints are exactly the prime edge
joints (1, p) and (p, 1), envelope ≈ 0.70 each, at every N (top
primes: 31, 37, 41, … at N = 60; 73, 79, 83, … at N = 144; 127,
131, 137, … at N = 252). Per-mode anatomy at N = 144 (supplement
S2): all 29 antisymmetric modes attain their maximum displacement
at a prime edge joint; the topping primes are 13 distinct values,
all in (N/2, N]; participation ratios 14.0–81.9 (median 41.7) —
spread modes, not two-joint mechanisms, but every one peaks on a
prime joint.

Observed counts, stated as numbers and **not** as a law: residual
flex dim 13 / 29 / 48 against π(N) = 17 / 34 / 54 — i.e. π(N) − 4,
−5, −6 at the three sizes. (The prime-hyperbola member count
π(N) is exact by construction; the flex-dim pattern is an
observation at three finite sizes only.)

In the claim's own terms: the minimum-contact joints — the prime
folds, with the fewest members incident — are precisely where the
skeleton is soft, and the softness is entirely mirror-breaking.
The symmetric configuration is locked; what the skeleton *can* do,
infinitesimally, is leave the symmetry, starting at the primes.

## Results — (b) loads and compression

**The specified protocol is degenerate, reported plainly.** The
frame is free (no supports), and a uniform load (±1, 0) at every
joint is itself a rigid-translation direction: it lies inside
ker R, so Rᵀf = load has no solution component at all. At every N
and both orientations the least-squares equilibrium residual is
**100.0% of ‖load‖** (residual norms 16.16 / 27.31 / 37.96 = √J
exactly) and the returned member forces are numerical zero
(max |f| ≤ 2.1e-8). A uniform body load on an unsupported frame
produces rigid acceleration, not internal forces; the compression
shares under the literal protocol are 0/0 — vacuous, not evidence
either way. (The obstruction is exactly the T-translation: the
uniform load does zero work on the X-translation, the rotation,
and on every flex — the flexes are antisymmetric, so their
T-displacements cancel in mirror pairs.)

**Supplementary equilibrated variant (S3 — labelled, not the
specified protocol).** Pin the apex joint (1, 1), which removes
exactly the T-translation obstruction; the same uniform loads then
equilibrate *exactly* on the free joints (relative residual
≤ 1.4e-11; apex reaction = ∓(J, 0), balancing the total load to
machine precision). Orientation B is exactly −A (linearity), so
B's compression distribution is A's tension distribution. Forces
are the minimum-norm representative — see the self-stress caveat
in Limitations.

Flipped orientation B (+T), compression carried by class:

| N | composite-hyp share of compression | composite-hyp member share | prime-hyp share | most-compressed member |
|---|------------------------------------|----------------------------|-----------------|------------------------|
| 60  | 0.543 | 0.305 | 0.074 | composite-hyperbola, n = 60 chain: (20,3)–(30,2), f = −120.5 |
| 144 | 0.449 | 0.315 | 0.046 | composite-hyperbola, n = 144 chain: (2,72)–(3,48), f = −607.9 |
| 252 | 0.478 | 0.318 | 0.032 | composite-hyperbola, n = 252 chain: (2,126)–(3,84), f = −1768.6 |

Hanging orientation A (−T): the picture inverts — composite-hyp
members carry only 0.107 / 0.092 / 0.073 of the compression while
carrying 0.543 / 0.449 / 0.478 of the *tension*; the
most-compressed member is a mesh edge member at every N ((30,1)–
(31,1); (1,72)–(1,73); (1,126)–(1,127)); prime-hyperbola
compression share ≈ 0.0001–0.0004.

**Verdict (b), for the equilibrated variant:** under the flipped
load, compression *does* concentrate on composite-hyperbola
members — roughly 1.5–1.8× their member share at all three N —
the single most-compressed member is always a composite-hyperbola
member (in each case on the n = N chain, adjacent to the edge),
and prime-hyperbola members carry little compression (3–7%) and
appear in the top-10 most-compressed only at N = 60 (at the
headline N = 144: not in the top 10). Under the hanging load the
same members carry the tension instead, and compression moves to
the mesh. This matches the claim's orientation asymmetry: flip
the cone and the load lands on the composite hyperbolas; the
prime chords stay nearly unloaded in compression in both
orientations.

## Sanity checks (all passed)

- Exact integer identity T2² − X2² = 4ab asserted for every joint
  at every N; every member endpoint asserted to exist and be
  distinct.
- Independent recomputation at N = 144: pivoted-QR rank of R =
  1460 = SVD rank; residual flex dim 29 by both methods; SVD
  tolerance sweep (1e-6 / 1e-8 / 1e-10) gives identical rank and
  flex dim.
- Mirror operator verified directly (S1, N = 60): Π² = I exactly
  (max err 0.0); Π(T-translation) = +itself, Π(X-translation) =
  Π(rotation) = −themselves, exactly; Π maps an exact flex to an
  exact flex (‖R·Πw‖ = 4.0e-15 vs ‖R·w‖ = 4.0e-15).
- Pinned variant: equilibrium residual ≤ 1.4e-11 relative; apex
  reaction balances the total applied load exactly.

## Limitations — read the verdicts inside these fences

- This tests **the mechanical frame of the construction above**:
  infinitesimal (linearized) flexes of a 2D (T, X) section at
  finite N. It says nothing about finite deformations, buckling
  paths, or dynamics.
- **It is not a test of RH**, and nothing here is worded as one.
  The antisymmetric flexes are a property of this discrete frame;
  whether they mean anything beyond the frame is a separate
  question this run does not touch.
- The specified free-frame load protocol cannot equilibrate
  (shown above); verdict (b) rests on the labelled apex-pinned
  variant.
- Member forces in a frame with self-stress dimension 97 / 346 /
  736 (ker Rᵀ) are **not unique**: any self-stress can be added.
  The class shares in (b) are properties of the minimum-norm
  equilibrated representative; a different representative could
  shift the shares. The qualitative pattern (composite
  concentration under flip, most-compressed member always
  composite-hyperbola, prime chords near-zero in compression) is
  what this representative shows at three sizes.
- Flex counts are for the frame exactly as constructed (mesh +
  hyperbola chains, unit-stiffness bars, no fold-spine
  stiffening, no supports in part (a)).

## Bottom line

(a) Antisymmetric flexes: **yes — 13 / 29 / 48 at N = 60 / 144 /
252, and symmetric non-rigid flexes: none.** The skeleton does not
flex symmetrically at all; its only soft directions break the
mirror, and they live on the prime joints (≈ 58–62% of flex
energy on 7–13% of joints; every mode at N = 144 peaks at a prime
edge joint). (b) As specified, the load test is vacuous (free
frame, residual 100%). In the equilibrated apex-pinned variant,
flipped loading puts a disproportionate share of compression on
composite-hyperbola members (0.45–0.54 vs ≈ 0.31 member share;
most-compressed member always composite-hyperbola), while
prime-hyperbola members stay nearly compression-free. Half of
Jeremy's picture is exactly right (the flip loads the composites;
the primes are where the freedom is) and half is inverted (the
skeleton's flexes do not preserve the symmetry — they are the
symmetry-breaking directions, and the symmetric configuration is
the rigid one).

## Replay

```
python3 skeleton_flex_test.py    # frame, rigidity, flex symmetry -> results.json
python3 skeleton_flex_supp.py    # S1 mirror verification, S2 mode anatomy, S3 pinned loads -> supplementary.json
python3 skeleton_flex_figure.py  # frame + flex-envelope figure at N = 144 -> frame_and_flex_envelope.png
```

The supplementary and figure scripts import the construction from
`skeleton_flex_test.py`; as run, its OUT_DIR pointed at the local
goal-files folder, and the deposited `results.json`,
`supplementary.json` and PNG are that run's outputs, hash-pinned
by the manifest below.

Payload for this entry:
`research-notes/payloads/sandbox_skeleton_flex_v15_2992/` (the
three runners, `results.json`, `supplementary.json`, `report.md`
— the full Sandbox report, of which this entry is the ledger
form — and the figure `frame_and_flex_envelope.png`). **A SHA-256
manifest (`SHA256_MANIFEST.txt`) is included in the payload**,
per Audit R838's flag on the v15.2969 return.

No task was acknowledged from another lane for this return; it is
Jeremy-authorized Sandbox work under the standing
ledger-everything policy. Global crossing OPEN; no G, selector,
η, or calibration claimed.

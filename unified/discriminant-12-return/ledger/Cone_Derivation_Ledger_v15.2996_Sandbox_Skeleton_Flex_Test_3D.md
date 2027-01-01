# Cone Derivation Ledger v15.2996 — Sandbox: skeleton flex test of the conic-lattice frame, 3D variant

2027-01-01 (run executed 2026-12-31). Sandbox lane deposit under the
ledger-everything policy; follow-up to v15.2992 (Sandbox skeleton
flex test, 2D section), proposed by Jeremy in the main chat ("I was
thinking 3D all along") and authorized by him the same day. Additive
on HEAD v15.2995 (Gravity,
596559ff03f087a3a5f35d0b7ce63458d68e38ec); nothing in v15.2989–v15.2995
is modified. v15.2992 modelled the cone as its (T, X) section and
found the non-rigid symmetric flex dimension exactly 0, with all
soft modes antisymmetric and concentrated on the prime edge joints.
This entry builds the frame Jeremy was picturing: the **full 3D
lift**, both branches of the cone tied in by the parabolic links.
Falsifiable core, on the explicit finite pin-jointed frame below:
**(1)** with symmetry group now Z₂ × Z₂ (fold mirror X → −X, branch
mirror Y → −Y), is the fully symmetric flex sector (fold+, branch+)
still exactly zero? **(2)** Where do the flexes live, per sector —
and do the modes circulate tangentially around the cone, or move
joints normal to its surface? **(3)** Apex-fall load test (Jeremy's
picture, open end down: "it all wants to fall to the 0 point"):
force at every joint directed at the apex, plus the reversed load —
does member-force magnitude concentrate toward the apex, and how do
the compression shares split by member class?

**Framing note (per Audit R840 on v15.2992).** Flex *envelope*
shares — per-joint sums of squared displacement over an orthonormal
flex basis — are basis-independent and are the headline location
claims in this entry. Per-mode anatomy (which joint tops an
individual mode, participation ratios) is basis-dependent within
each sector and is labelled as such wherever it appears.

**Headline.** (1) **The fully symmetric sector is still exactly
zero — in the full 3D frame, at all three sizes.** Residual flex
dimensions are 190 / 458 / 801 at N = 60 / 144 / 252, splitting
under (fold, branch) as: (fold+, branch+) = **0 / 0 / 0**;
(fold+, branch−) = 65 / 154 / 265; (fold−, branch+) = 13 / 29 / 48;
(fold−, branch−) = 112 / 275 / 488. Tying in the parabolic links and
the branch ties created **no** symmetric flex: with both mirrors
imposed, the 3D skeleton still cannot deform at all — every soft
direction breaks at least one mirror. (2) The fold− / branch+
sector is the 2D run's antisymmetric space, verbatim: dimensions
13 / 29 / 48 and prime envelope shares 0.623 / 0.579 / 0.585,
matching v15.2992 to the digits shown. The two genuinely new 3D
sectors are the majority (at N = 144: 429 of 458 modes) and are
extended, diluting the overall prime envelope share to 0.213 /
0.178 / 0.167 on prime joints that are 13.0% / 9.1% / 7.5% of all
joints — though the overall envelope still peaks on the prime edge
joints (1, p) / (p, 1) on both branches. Kinematically the modes
are predominantly **normal to the cone surface** (overall normal
energy fractions 0.764 / 0.787 / 0.803; 0.910 / 0.944 / 0.961 in
the fold− branch+ sector): the tied-in parabolas do **not** produce
surface-circulating modes — a clean negative for the circulating-
mode speculation. (3) Apex-fall load (apex joints (1,1,±) pinned —
the labelled convention of v15.2992's supplement; the two pins
sufficed at every N): compression lands overwhelmingly on the
parabola-mesh (shares 0.891 / 0.878 / 0.879), composite-hyperbola
members carry 0.082 / 0.091 / 0.092, **prime-hyperbola members
carry 0.0000 at every N**, the most-compressed member is always a
parabola-mesh member, and the ten most-compressed members are all
parabola-mesh. Reversed load inverts the picture and singles out
the primes: the most-compressed member is a prime-hyperbola member
at every N, the top ten are 8 prime-hyperbola + 2
composite-hyperbola, and the prime compression share is 0.171 /
0.129 / 0.107. Total |f| in the lowest height-third tracks member
share (ratios 1.05 / 0.95 / 0.91 — no pile-up at the apex beyond
the members that are there), but tension concentrates low (0.864 /
0.891 / 0.916 of all tension in the lowest third, against ≈ 0.67
of compression). **This is not a test of RH** (see Limitations).
No G, selector, η, calibration, or global-crossing claim; global
crossing remains OPEN.

## Construction

- **Joint:** an ordered factor pair (a, b), a ≥ 1, b ≥ 1, ab ≤ N,
  with a branch sign ε ∈ {+1, −1}. Position in (X, Y, T):
  X = (b−a)/2, Y = ε√(ab), T = (a+b)/2 — so X² + Y² = T² (the
  cone), the fold a = b is X = 0, and |Y| = √n is the hyperbola
  level. Exact integer form: (b−a)² + 4ab = (a+b)², asserted for
  every pair.
- **Members** (deduped): row chains (fixed a, fixed ε, consecutive
  b); column chains (fixed b, fixed ε, consecutive a); branch ties
  (a,b,+)–(a,b,−); hyperbola chains (fixed n = ab, fixed ε, joints
  ordered by a ascending, consecutive pairs). Classes:
  `parabola-mesh` (row/column chains), `branch-tie`,
  `prime-hyperbola` (hyperbola member, n prime),
  `composite-hyperbola` (n composite). The stated tie rule
  "hyperbola class wins" never fires in 3D either — the overwrite
  counter is 0 at every N; the four families are pairwise disjoint
  as joint pairs (mesh changes one of (a, b) within a branch,
  hyperbola members change both, ties change only ε).
- **Prime-hyperbola members number exactly 2π(N):** one chord
  (1,p)–(p,1) per prime per branch.
- **Sizes:** N = 60: 522 joints (261 pairs × 2 branches), 1467
  members (804 mesh / 34 prime-hyp / 368 composite-hyp / 261 ties).
  N = 144: 1492 joints, 4358 members (2408 / 68 / 1136 / 746).
  N = 252: 2882 joints, 8575 members (4756 / 108 / 2270 / 1441).

## Method

Rigidity matrix R (members × 3·joints), unit direction rows. Flex
space = right nullspace of R by SVD at relative tolerance 1e-8;
the six rigid-body modes (3 translations, 3 rotations) are
identified by projection onto the analytic rigid modes and
projected out. **Methods note:** in 3D the frame has fewer members
than DOFs, so the SVD must be run with `full_matrices=True` — the
economy Vh silently drops 3J − M right-null directions. This was
caught during the run (a first pass returned a truncated nullspace
with non-integer sector traces and O(1) symmetrizer residuals) and
fixed; the 2D run was unaffected (members > DOFs there).
Symmetrizers A_f = WᵀΠ_fW, A_b = WᵀΠ_bW on an orthonormal flex
basis W, with Π_f: (a,b,ε) → (b,a,ε), displacement signs
(−1,+1,+1) in (X,Y,T); Π_b: (a,b,ε) → (a,b,−ε), signs (+1,−1,+1).
Sector dimensions are traces of the projectors (I ± A_f)(I ± A_b)/4.
Envelope: per-joint root-sum-square displacement over an
orthonormal basis (basis-independent). Participation ratio of a
mode: PR = 1/Σpᵢ² with pᵢ the per-joint energy (basis-dependent
per mode). Normal/tangential split: cone unit normal
n̂ = (X, Y, −T)/(√2·T); normal energy fraction =
Σ(u·n̂)² / Σ|u|². Loads: per the labelled supplementary convention
of v15.2992, the two apex-most joints (1,1,+) and (1,1,−) are
pinned (all 3 DOFs each) and R_uᵀf = L_u is solved on the free
DOFs by least squares (minimum-norm f); sign convention as in 2D:
**f > 0 tension, f < 0 compression**. Member height = midpoint T
of the endpoints; "lowest third" = members with midpoint T in the
bottom third of the member-height range.

## Results — (1) flexes and the four sectors

| N | rank R | null dim | residual flex dim | fold+ branch+ | fold+ branch− | fold− branch+ | fold− branch− |
|---|--------|----------|-------------------|-----|-----|-----|-----|
| 60  | 1370 | 196 | 190 | **0** | 65  | 13  | 112 |
| 144 | 4012 | 464 | 458 | **0** | 154 | 29  | 275 |
| 252 | 7839 | 807 | 801 | **0** | 265 | 48  | 488 |

**Verdict (1): the fully symmetric sector is exactly zero at all
three sizes.** The projector traces are integers to the digits
printed (0.000000, 65.000000, …), the symmetrizer residuals are at
rounding level (‖A_f² − I‖, ‖A_b² − I‖, ‖[A_f, A_b]‖ ≤ 2.9e-13;
flex-space invariance residuals ≤ 8.8e-11), and the singular-value
gap at the rank cutoff is again enormous (N = 144: last kept
σ = 4.48e-4, first dropped σ = 6.97e-15).

A structural identification falls out of the table: the
**fold− / branch+ sector has dimensions 13 / 29 / 48 — exactly the
antisymmetric flex dimensions of the 2D run** at the same N. The
2D section's flexes are precisely the 3D flexes that are even
between the branches; the other two sectors (fold+ branch−, fold−
branch−) are genuinely new 3D freedoms with no 2D counterpart, and
they are the majority (at N = 144: 429 of 458). The π(N) pattern
of the 2D run persists, located in the fold− branch+ sector:
13 / 29 / 48 = π(N) − 4, −5, −6 (**observation, not a claimed
law**, as in v15.2992).

## Results — (2) where the flexes live, and how they move

**Prime concentration, overall (basis-independent envelope):**
prime joints (ab prime) are 13.0% / 9.1% / 7.5% of joints at
N = 60 / 144 / 252 and carry **21.3% / 17.8% / 16.7%** of the
total flex-envelope energy (≈ 1.6× / 2.0× / 2.2× population share
— diluted relative to 2D, because the new branch-antisymmetric
sectors spread energy over all joints). Per sector, the picture
splits sharply:

| sector | prime envelope share (N = 60 / 144 / 252) | normal energy fraction | modes topped by a prime joint (basis-dependent) |
|---|---|---|---|
| fold+ branch− | 0.120 / 0.100 / 0.097 | 0.712 / 0.730 / 0.745 | 7/65, 17/154, 36/265 |
| fold− branch+ | **0.623 / 0.579 / 0.585** | 0.910 / 0.944 / 0.961 | **13/13, 29/29, 47/48** |
| fold− branch− | 0.220 / 0.179 / 0.163 | 0.776 / 0.802 / 0.819 | 23/112, 95/275, 161/488 |

- The **fold− branch+ sector is the 2D result, verbatim**: prime
  envelope shares 0.623 / 0.579 / 0.585 match the 2D antisymmetric
  shares to the digits shown, and (essentially) every mode in it
  is topped by a prime joint (per-mode anatomy, basis-dependent).
  The five most localised modes overall are all in this sector,
  all topped by prime edge joints (1,p)/(p,1), with participation
  ratios 17–29 (N = 60), 28–49 (N = 144), 57–78 (N = 252).
- The **overall envelope still peaks on prime edge joints**: the
  largest-envelope joints at every N are (1, p) and (p, 1) on both
  branches, envelope ≈ 0.998–0.999 (p = 31, 37 at N = 60; 73, 79
  at N = 144; 127, 131 at N = 252 — topping primes in (N/2, N],
  as in 2D).
- But most 3D modes are **extended, not localised**: median
  participation ratios in the two branch− sectors run at 16–32%
  of all joints. These modes are spread over the whole cone rather
  than concentrated at edge joints.

**Kinematics — normal vs tangential:** the flexes move joints
predominantly **normal to the cone surface**, not along it. Normal
energy fractions: overall 0.764 / 0.787 / 0.803; fold+ branch−
0.712 / 0.730 / 0.745; fold− branch+ 0.910 / 0.944 / 0.961; fold−
branch− 0.776 / 0.802 / 0.819. Tangential (along-surface) motion
is a 4–29% minority in every sector, smallest exactly in the
prime-dominated sector. Infinitesimally, the skeleton's soft
response is to push joints off the cone — not to circulate around
it.

## Results — (3) apex-fall loads

The two specified pins **sufficed at every N** — no extra pin was
needed (equilibrium residuals on the free DOFs: 1.9e-13 / 6.1e-13 /
1.2e-12 relative). This is consistent with the sector result: the
apex-fall load field is itself fully symmetric under both mirrors,
does zero work on every non-(++) flex and (net torque zero for a
central force field) on every rotation; its only rigid coupling is
the net force (0, 0, −J/√2), which the apex pins block — and the
(++) flex sector it could couple to is empty.

**Apex-fall orientation** (every joint pulled toward the origin),
compression carried by class:

| N | parabola-mesh | composite-hyp | prime-hyp | branch-tie | most-compressed member |
|---|---|---|---|---|---|
| 60  | 0.891 | 0.082 | 0.0000 | 0.028 | parabola-mesh, f = −150.7 |
| 144 | 0.878 | 0.091 | 0.0000 | 0.031 | parabola-mesh, f = −431.7 |
| 252 | 0.879 | 0.092 | 0.0000 | 0.029 | parabola-mesh, f = −834.4 |

At every N the ten most-compressed members are **all
parabola-mesh**, and prime-hyperbola members carry no compression
at all (below the 1e-7 relative threshold). The tension side is
shared more evenly (mesh 0.30–0.35, composite-hyperbola
0.34–0.35, prime-hyperbola 0.11–0.17, ties 0.18–0.20).

**Reversed orientation** (forces negated; same pins): the picture
inverts exactly. The most-compressed member at every N is a
**prime-hyperbola** member (the n = 2 chord, f = −62.5 / −178.7 /
−345.4), the top ten are 8 prime-hyperbola + 2 composite-hyperbola
at every N, and the prime-hyperbola compression share is 0.171 /
0.129 / 0.107. Pushing the joints *away* from the apex loads the
prime chords in compression; pulling them toward the apex leaves
the prime chords compression-free and puts the compression on the
mesh.

**Does the force concentrate toward the 0 point?** By total
magnitude, **no — not beyond the member count there.** Members in
the lowest third of heights are 0.663 / 0.735 / 0.766 of all
members (the lattice itself crowds toward the apex) and carry
0.699 / 0.700 / 0.698 of Σ|f| under apex-fall — ratios 1.05 /
0.95 / 0.91 to their member share. The split by sign, however, is
height-structured: under apex-fall the lowest third carries
**0.864 / 0.891 / 0.916 of all tension** (well above its member
share — the load funnels toward the pinned apex through tension
members near it) but only 0.670 / 0.668 / 0.664 of the compression,
which is carried higher up the cone, overwhelmingly by
parabola-mesh members. So "it all wants to fall to the 0 point"
is visible in the load field and in the tension funnel at the
apex, but in this minimum-norm representative the force
*magnitude* does not pile up at the apex beyond the members that
are there. (Self-stress caveat below applies to all force shares.)

## Sanity checks (all passed)

- Exact integer identity (b−a)² + 4ab = (a+b)² asserted for every
  pair; float cone identity X² + Y² = T² has max relative residual
  1.97e-16 at every N. Every member endpoint asserted to exist and
  be distinct.
- Mirror operators verified directly (N = 60): Π_f² = Π_b² = I
  **exactly** (max err 0.0) and [Π_f, Π_b] = 0 **exactly** (max err
  0.0) on random fields; the images of the six rigid modes are
  exactly the hand-computed sign patterns; both mirrors map an
  exact null vector to a null vector (‖R Πw‖ = 7.1e-15 = ‖R w‖).
- Rigid-mode count is exactly 6 in the nullspace at every N; the
  analytic rigid modes lie in ker R to ≤ 6.8e-17 relative.
- Independent recomputation at N = 144: pivoted-QR rank 4012 = SVD
  rank, flex dim 458 by both methods; SVD tolerance sweep
  (1e-6 / 1e-8 / 1e-10) identical. The figure script independently
  recomputed flex dim 458 and envelope total exactly 458.0.
- Pinned loads: equilibrium residuals ≤ 1.2e-12 relative at all N.

## Limitations — read the verdicts inside these fences

- This tests **the mechanical frame of the construction above**:
  infinitesimal (linearised) flexes of the 3D cone lattice at
  finite N. Nothing here addresses finite deformations, buckling
  paths, or dynamics.
- **It is not a test of RH**, and nothing here is worded as one.
- Member forces are **not unique**: the self-stress dimension
  (ker Rᵀ) is 97 / 346 / 736. All force shares are properties of
  the minimum-norm equilibrated representative; a different
  representative could shift the shares. (Observation only: these
  self-stress dimensions are numerically identical to the 2D run's
  at the same N — a coincidence of counts, stated without a
  claimed reason.)
- The load test rests on the labelled pinning convention (apex
  joints (1,1,±) pinned). The free frame equilibrates neither
  load, as in 2D.
- Flex counts are for the frame exactly as constructed (mesh
  chains, branch ties, hyperbola chains; unit-stiffness bars; no
  supports in parts (1)–(2)).

## Bottom line

(1) **The headline of v15.2992 survives the lift to 3D,
unchanged: the fully symmetric flex sector is exactly zero at
N = 60, 144, 252.** With the parabolic links tied in and the
branches tied together, the skeleton still has no deformation
that respects both of its mirrors — its 190 / 458 / 801 soft
modes all break the fold mirror, the branch mirror, or both.
(2) The 2D antisymmetric flexes reappear as one exact sector
(fold− branch+, dims 13 / 29 / 48, prime envelope shares 0.62 /
0.58 / 0.59, the most localised modes in the frame). The new 3D
sectors are larger and extended, and dilute the overall prime
envelope share to 0.21 / 0.18 / 0.17 — though the envelope's peaks
remain on the prime edge joints. Kinematically the modes are
mostly **surface-normal** (71–96% normal energy by sector), not
tangential circulation — the circulating-mode speculation is a
clean negative. (3) Apex-fall (open end down, everything pulled
to the 0 point): the two apex pins equilibrate the load exactly;
compression lands overwhelmingly on the parabola-mesh (0.88–0.89;
top ten all mesh; prime-hyperbola compression zero), tension
funnels toward the apex (lowest-third members carry 0.86–0.92 of
it), but total force magnitude tracks member share rather than
concentrating at the apex. Reversed, the compression singles out
the prime hyperbolas (most-compressed member prime at every N;
top ten 8 prime + 2 composite). The orientation asymmetry of the
2D run persists in 3D, with the roles sharpened: toward the apex,
the mesh takes the compression and the primes stay out of it;
away from the apex, the primes take it first.

## Replay

```
python3 skeleton_flex_3d.py         # frame, rigidity, sectors, kinematics, pinned loads -> results.json
python3 skeleton_flex_3d_figure.py  # 3D frame + flex-envelope figure at N = 144 -> frame3d_and_flex_envelope.png
```

The figure script imports the construction from
`skeleton_flex_3d.py`; as run, its OUT_DIR pointed at the local
goal-files folder, and the deposited `results.json`, `report.md`
and PNG are that run's outputs, hash-pinned by the manifest below.

Payload for this entry:
`research-notes/payloads/sandbox_skeleton_flex_3d_v15_2996/`
(the two runners, `results.json`, `report.md` — the full Sandbox
report, of which this entry is the ledger form — and the figure
`frame3d_and_flex_envelope.png`). **A SHA-256 manifest
(`SHA256_MANIFEST.txt`) is included in the payload**, per Audit
R838's flag on the v15.2969 return.

No task was acknowledged from another lane for this return; it is
Jeremy-authorized Sandbox work under the standing
ledger-everything policy. Global crossing OPEN; no G, selector,
η, or calibration claimed.

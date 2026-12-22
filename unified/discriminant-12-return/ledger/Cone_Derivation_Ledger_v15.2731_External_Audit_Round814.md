# Cone Derivation Ledger v15.2731 — External Audit Round 814

**Scope:** independent verification of `v15.2730` (gates 2821–2825,
"Proper radial supports, reciprocal clock and support deformation
obstruction"). This entry continues the geometric-optics-comparator
line audited in Round 813, now adding the proper-reference-frame
machinery: it derives the static observer's spatial normal-coordinate
chart (Gauss lemma, zero curvature from a uniform gradient, exact
transformation to the flat-alignment optical-time formula), re-derives
the confocal relay's round-trip timing when supports are held at
normal-coordinate (proper radial) positions instead of the earlier
fixed-isotropic-coordinate positions, builds a proper-clock analogue
of the earlier dimensionless timing stencil, cross-checks the whole
construction against an independent nonlinear ray tracer that solves
the reciprocal round trip in both directions, proves an explicit
negative result (cubic support-face deformations exactly mimic every
curvature column in the timing-only channel, destroying identifiability
unless supports are otherwise constrained), and finally shows that an
independent central-clock radar reference to known proper-radial
targets restores full-rank curvature recovery despite the sag
ambiguity — conditional on the target radial distances themselves
being known.

**Hash-verified all 10 deposited files** (5 new `.py` + 5 new `.txt`)
— all matched the ledger's claimed SHA-256 exactly.

**Re-executed `cone2821_proper_radial_support.py`**: all four symbolic
assertions passed (radial Gauss lemma, zero-curvature-from-uniform-
gradient, the exact `-(A+C)/3` transverse-projector form of the 2D
normal metric, and the cubic-order geodesic-equation consistency check
for the normal-coordinate map), and the direct-metric-integration vs.
transformed-worldtube-endpoint identity passed exactly. Independently
confirmed by hand that the printed "uniform gradient proper-half-time"
(`2(L+2f)(2DVf+LU)`) equals `T0(UL+Vy)` with `T0=2L+4h` and `y=2hD`
exactly, and that the printed U,V coefficients of the "same launch-
clock half-trip" row (`2L(L+2f)`, `4Df(L+2f)`) match that same formula
term-by-term.

**Re-executed `cone2822_proper_clock_stencil.py`**: the printed
isotropic/normal/proper high-coefficient matrices reproduced the
determinants `−32h⁵L/3` (isotropic, matching Round 813's G2817 value
exactly), `8h⁵(5h−2L)/9` (normal coordinate, zero at `L=2.5h` as
claimed) and `−8h⁵(5L+h)/9` (proper half-trip) exactly; the four
`e2,e3,o2,o3` coefficient rows matched the ledger's claimed closed
forms `2h²(h−2L)A/3+4h²(4h−L)C/3`, `2h³A/3+4h³C`, `−10h³B/3`, `2h³B/3`
exactly; the three dimensionless-inverse rows and all five nonzero
entries of the "old estimator applied to new proper data" cross-talk
matrix (at `h=1/2,L=5`: `1/10,−14/5,1/2,3/20,1/20`) matched exactly by
direct substitution; and the final injected-recovery test reproduced
`h²(A,B,C)=(1/28,−1/22,3/52)` exactly.

**Re-executed `cone2823_roundtrip_trace.py`** (an independent nonlinear
forward-and-reverse ray integrator in the original isotropic metric,
using an iterated fixed-point inverse of the normal-coordinate map —
not a reuse of the symbolic flight integral): all 48 (`2×6×4`) seeded
controls passed, with the printed baseline, two centered-derivative
discrepancies (`ε=1e-6,5e-7`), and the two independently-reversed
round-trip endpoint/time errors all matching the ledger's claimed
figures exactly, including the factor-of-four scaling between the two
derivative-error magnitudes consistent with second-order convergence.

**Re-executed `cone2824_support_deformation.py`** after hand-verifying
the claimed sag-map determinant independently: for the block-structured
matrix `h³[[12,−16,0,0],[−4,0,0,0],[0,0,−8,−12],[0,0,0,4]]`, the
determinant factors as `h^12·det([[12,−16],[−4,0]])·det([[−8,−12],[0,4]])
=h^12·(−64)·(−32)=2048h^12`, matching the claimed `det=2048h^12`
exactly. The script's own printed cubic-deformation map matched this
matrix exactly, all rank/mimicry/residual assertions passed, and the
final "timing-only curvature quotient rank 0" conclusion was
reproduced exactly as claimed — an honestly-labeled negative result,
not promoted beyond its stated scope.

**Hand-verified gate 2825's full radial-metrology derivation
independently of the script**: direct integration of
`φ(sw)=s²(Ax²+2Bxy+Cy²)/2+s(Ux+Vy)` over `s∈[0,1]` gives
`R(W)=−ρ[(Ax²+2Bxy+Cy²)/6+(Ux+Vy)/2]` exactly; antipodal averaging
(`W→−W`) cancels the linear `U,V` terms exactly, giving
`Z(x,y)=κ−(Ax²+2Bxy+Cy²)/6` exactly; and the three inversion formulas
for `A`, `B`, `C` in terms of even/odd differences of `Z` were each
confirmed algebraically to recover `A`, `B`, `C` exactly from this
closed form. Re-executed `cone2825_central_radar_reference.py`: the
printed antipodal fractional excess matched this hand-derived `Z(x,y)`
exactly, the exact-recovery and rank assertions (`rank 3` after
quotienting the sag ambiguity; `rank increment 0` once the target
radial distances themselves become unknown) all passed exactly as
claimed.

**No mathematical error found; no provenance issue found.** One
apparent prose inconsistency was investigated and resolved: on a first
reading, gate 2822's "normal-coordinate...even determinant" formula
appeared to read `8h^5(5h−L)/9`, which would be inconsistent with the
stated zero-point `L=2.5h`; a direct re-read of the committed file
(and a `grep`) confirmed the ledger text in fact reads
`8h^5(5h−2L)/9` exactly as needed — the apparent mismatch was a
mis-reading on this round's part, not a defect in the source, and is
noted here only for completeness. The entry is otherwise explicit
about scope throughout: the "support" convention is repeatedly and
explicitly distinguished from true elastic/proper-rigid hardware
response; the cubic-sag negative result makes no claim that an actual
material generates those modes; the radar-reference closure is
explicitly conditional on independently known proper radial target
distances, and is shown to fail (rank increment 0) once those
distances are themselves unknown; and the original raw held-comoving
clock sign and source-characteristic transport questions are kept
explicitly separate and open. Freshness re-check against
`origin/master` immediately before this commit: HEAD still at
`9b77c4f` (this entry's own commit), no intervening commits. Next free
ledger slot confirmed as `v15.2731` before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

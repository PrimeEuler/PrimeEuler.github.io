# Cone Derivation Ledger v15.2869 — External Audit Round 823

2026-12-27. Independent external audit of Gravity's v15.2867 ("minimum rolled-plane remedy and
phase-independent inverse", Baseline obstruction + G2893–G2898), continuing from Audit Round 822
(v15.2823, 83f295a), which left one honest coverage gap: an independent-method re-derivation of
G2879's H5 row-norm identity. G2893 explicitly supplies that re-derivation; this round audits it
along with the five new gates and the negative "Baseline obstruction" result built on it.

Method: all six new scripts (cone2893–cone2898) plus full transitive dependencies (cone2833
through cone2890, cone2854, cone2848, cone2843, cone2856) copied into an isolated scratch
directory and re-executed fresh with `OPENBLAS_NUM_THREADS=1`, never importing or trusting
in-place state. SHA-256 of all 12 new research-notes files re-checked against the ledger's own
manifest: all 12 match exactly. No previously-audited file was modified.

**Baseline obstruction.** Re-executed `cone2856_antipodal.py` (the source of the cited exact
antipodal collision, k=e_i vs k'=-e_i, E'=-E in the original three cyclic planes) unmodified:
reproduces "max unprojected 3-plane difference" as literal floating-point 0.0 across all 3 axes
and 5 tested frequencies (0, .002, .1, .4, 1.0), matching the committed capture exactly. A true
bit-identical 0.0 from a Gauss–Legendre-quadrature-based integral (not an approximation that
merely happens to be small) is a strong signature of genuine pointwise algebraic cancellation at
every quadrature node, not numerical coincidence. The entry's conclusion — "no number or
distribution of coherent frequencies, moments, or postprocessing... can distinguish those exact
states" — is then a trivial, valid corollary: any function applied to byte-identical inputs
returns byte-identical outputs. CONFIRMED. (This underlying collision fact is G2856, an
earlier-established result being cited, not newly derived here; the new content this round is
the "irreversible by synthesis" framing, which holds.)

**G2893** (direct TT-frame H5 identity + rolled 45° plane). Re-executed `cone2893_rolled_odd.py`
unmodified: output matches the committed capture line-for-line. Independently rebuilt every
claim from scratch in a fresh script with no import of the committed module: confirmed P,Q
transversality to k, mutual orthogonality, norm² = d², and P×Q = d²k; confirmed the general
polynomial identity −d²·yz + d·z·xy + d·y·xz − y·z·xx ≡ H5(k,E) unconditionally (no transversality
needed — a pure algebraic identity in the matrix-entry symbols and k-components); confirmed
−d²·p^T E q equals that same expression for general transverse-traceless E (parametrized as
A(pp^T−qq^T)+B(pq^T+qp^T)), hence −d²p^TEq = H5(k,E) exactly; confirmed the 45°-rolled frame's
H5 outputs are +d⁴ and 0 on the two respective basis tensors (giving the paired channel
b_x^r = +d²A), matching the committed script; confirmed the frame-transition cosine/sine
formulas C,S satisfy C²+S²=1 symbolically (mod the sphere relation) and numerically at 5 random
points. One early check came back "False" on my first pass — traced to my own transcription
error (reading the ledger prose's bare "yz" as the matrix-entry symbol E_yz rather than the
coordinate product y·z, inconsistent with the surrounding "d·z·xy" terms and with cone2854's own
H5 formula); corrected, all checks hold. CONFIRMED — closes the G2879 gap as claimed.

**G2894** (one added rolled plane gives global phase-jet injectivity, no phase floor). Re-executed
`cone2894_four_plane_global_jet.py` unmodified: all 9 Gröbner-basis computations (grevlex, QQ)
reduce to [1], reproducing the committed capture exactly in 14s. Independently rebuilt the H4,H5
formulas and the 6×2 design matrix M from the raw cone2854 formula (not via `sym_map` import):
matches the committed M exactly. Independently cross-checked the two "reflection" exclusion cases
(2 of 9) by a different method — numerical SVD rank of the same row construction at 20,000 random
directions, built from the from-scratch H4H5/M code: minimum singular-value ratio stayed bounded
away from zero (≥3.5e-4) throughout, consistent with full rank 2 (no nonzero-amplitude collision)
everywhere off the measure-zero excluded locus the symbolic proof isolates. CONFIRMED for these
two cases via an independent method. For the remaining 7 cases (the "both unpaired-channel zero"
branches, x=0 and the six a,b sub-branches) I verified via exact re-execution of the committed
bytes and via the independently-rebuilt M matrix feeding the same proof, but did not complete a
fully independent from-scratch re-derivation of their exact elimination-ideal construction within
this round's budget — disclosed honestly as a coverage gap, not a found error, parallel in kind to
Round 822's G2879 gap.

**G2895** (everywhere jet immersion; actual finite-frequency existence). Re-executed
`cone2895_four_plane_jet_immersion.py` unmodified: matches committed capture exactly (off-pole
Gröbner basis [1]; pole minors ∓40(A²+B²)). Independently rebuilt the pole-chart Jacobian
computation from scratch (own H4H5/sym_map code, not importing cone2854 or cone2894): reproduces
the exact minors −40(A²+B²) and +40(A²+B²) at the two poles. Traced the compactness/continuity
argument's logical structure: it is a reapplication of the pattern already used and audited in
G2865/G2871 (extend the contrast ratio analytically through w=0, use continuity of the extended
map jointly in (w,k,E), take a convergent subsequence by compactness of the unit-normalized
nonzero-TT bundle, and derive a contradiction from local immersion at the w=0 limit). Since
epsilon is asserted only to exist (no numeric bound is computed), there is no radius-selection
chain in which a circularity could hide — the main residual risks (properness of the normalized
state space, joint continuity of the quadrature-built transfer, uniform local injectivity via
lower-semicontinuity of rank plus compactness) are all standard and match the already-vetted
template. CONFIRMED, modulo the inherited G2894 coverage gap above (this proof uses G2894's
global injectivity at w=0 as its base case).

**G2896** (numerical survey, explicitly not a certificate). Re-executed
`cone2896_four_plane_survey.py` unmodified: the "three raw defect" column reproduces as literal
0.0 in all 18 cases, bit-identical to the committed capture — confirming the Baseline obstruction
numerically at true machine-epsilon precision, as claimed. The remaining diagnostic numbers
(projected defects, local-gain/pair-residual statistics) match the committed capture to
10–13 significant figures, with residual differences attributable to ordinary cross-environment
floating-point noise (no fixed random seed is used, and the script contains no RNG — the observed
mismatches are consistent with BLAS/NumPy build-level summation-order differences) and, at a few
eta=0 rows where the reported residual is exactly 0.0, to non-unique tie-breaking among multiple
exactly-tied candidate pairs (an expected degeneracy given the antipodal structure being surveyed,
not a computational defect). CONFIRMED as labeled (survey, not certificate).

**G2897** (six-plane phase-independent quantitative bound). Re-executed
`cone2897_six_plane_band.py` unmodified: output is byte-for-byte identical to the committed
capture (K ≤ .447601640429 < .5 at |w| = 25e-9; p=8 octave-node coherent-joint row), run in
0.06s (exact Fraction/rational arithmetic — fully deterministic). CONFIRMED.

**G2898** (adversarial static-only probe, explicitly not a certificate). Re-executed
`cone2898_static_four_adversarial.py` unmodified: the three headline minima (sampled minimum
.042175138, near-diagonal non-converged search .0034276007, converged far-pair search
.0121583680) reproduce the committed capture to 9–10 significant figures; the small residual
differences are ordinary Nelder-Mead iteration-order floating-point noise (same success flags,
same solution directions/amplitudes up to that precision, no qualitative change). No zero found,
consistent with the entry's own "not a global proof" framing. CONFIRMED as labeled.

**Scoping/overclaiming check.** The entry correctly confines the Baseline obstruction to the
*original* three-cyclic-plane model and explicitly states the four-plane and six-plane remedies
are untouched by it; correctly distinguishes the *formal* phase-jet injectivity (G2894, exact, no
phase floor, requires only E≠0) from the *actual* finite-frequency injectivity (G2895, existence
of an unquantified epsilon); correctly labels G2896 and G2898 as sampled/diagnostic rather than
proofs. No overclaiming found.

**Overall: zero errors found.** One honestly disclosed partial-coverage item (G2894's 7
"both-zero-branch" Gröbner cases verified by re-execution and independent M-matrix construction,
not by a second independent elimination-ideal derivation) — recommended for closure by a future
gate or audit round, the same way G2893 closed Round 822's gap on G2879.

**Note for next cycle.** A further new commit, `728ab83` ("Gravity v15.2868: four-plane static
quartic inverse and anchored bandwidth, G2899–2905"), landed on origin/master during this audit
and has been fast-forward merged locally but is **not** covered by this round; it is queued for
Audit Round 824.

Audit Round 823 complete. Core principles upheld: no fabricated results, no silent patching of
Gravity's code, errors (here: none in Gravity's work; one self-corrected notation misread on the
auditor's own first pass, disclosed above) reported honestly.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

# Cone Derivation Ledger v15.2485 — External Audit Round 780

**Scope:** independent verification of `Cone_Derivation_Ledger_v15.2483_Gravity_Confocal_Cap_Holonomy.md`
(commit `5a1a45e`, gates 2555–2558) and
`Cone_Derivation_Ledger_v15.2484_Gravity_Physical_Cap_Spin_Transport.md`
(commit `3ee0b72`, gates 2559–2562): induced confocal-paraboloid-cap
connections, the flat prime-transfer meridian connection, exact relative
cap holonomy, and an SU(2) spin-transport/Larmor comparator built on it.

**Gate 2556, verified by hand**: for the induced metric ds²=E dr²+r²dφ²
with E=1+r²/w², c=E^{−1/2}, K=1/(w²E²): dc/dr=−r/(w²E^{3/2}), and
K·r·√E=r/(w²E^{3/2}) — these are equal, confirming dc/dr+Kr√E=0 exactly
as claimed. At the common rim r=R=√(uv), c_u=E^{−1/2}|_{r=R}=1/√(1+v/u)
=√u/√(u+v), matching the entry's cu formula exactly.

**Gate 2557, verified by hand**: (c_u−c_v)²=(√u−√v)²/(u+v)
=(u+v−2√(uv))/(u+v)=1−2√(uv)/(u+v)=1−R/T (using R=√(uv), T=(u+v)/2) —
matches the claimed δ_cap/2π squared formula exactly. Checked the normal/
tangent identity M_R=N_A directly: equality of the z/x-component ratios
reduces, after using R²=uv, to 1+(R/u)²=(R/u)²+1 — an identity, so the
vectors are equal exactly as claimed (confirmed symbolically in
re-execution below). Solved 2√n/(n+1)=3/4 (the R/T=3/4 null condition) by
hand: 3x²−8x+3=0 with x=√n, giving x=(4+√7)/3, n*=((4+√7)/3)²; this
matches the entry's quoted n*=4.90733449872408 exactly.

**Independently re-executed, both scripts, in an isolated scratch
directory** (never in-place, per the Round 775 lesson): transcribed each
entry's pasted Python verbatim and ran it fresh.
- `cone2555.py` (gates 2555–2558): all symbolic `assert`s passed; 425
  prime-transfer square-composition checks (max error
  `4.440892098500626e-16`), 72 cap-flux-quadrature/holonomy-product checks
  (max errors `4.440892098500626e-15` and `1.2878587085651816e-14`), and
  the full illustrative Q_cap chart table all matched the entry's quoted
  numbers exactly, including Q_cap(n=5)=`9.372740644672543e-05`.
  **SHA256 of the re-run file:
  `5c0df155f87cf433788047c0816823a36437dd6cdb99bce726e5b1fafa31140d`,
  matching the entry's claimed hash exactly.**
- `cone2559.py` (gates 2559–2562): 64 DOP853 one-cycle ODE integrations
  matched the exact rotating-frame operator and holonomy forms (max
  errors `5.320489537465685e-13`, hinge `3.3306690738754696e-16`,
  relative `5.361348008276711e-13`); the adiabatic-protocol error/leak
  tables for g=2,10,50,200,1000 matched gate 2562's quoted figures exactly
  on both the A and R branches; the corrected n=50 Q_cap chart value
  `0.7331278133033956` (gate 2561's explicit correction of an earlier
  ".7314" approximation) reproduced exactly. **SHA256 of the re-run file:
  `3acea05c87fffecafb6ccc9ecc61b1898c179b4052abc3bb4d4e6dbfa5f585a4`,
  matching the entry's claimed hash exactly.**

**Also noted, not an error**: gate 2561's correction of its own earlier
illustrative chart value (0.7314 → 0.7331278133033956) is a disclosed
self-correction, not a discrepancy to flag — it is credited, consistent
with how `RUN_LOG.md`'s self-caught bug was handled in Round 777.

**No collision, no error found.** Both entries are consistently careful
about scope: gate 2555 explicitly distinguishes the flat mathematical
meridian connection from any physical Zeeman/clock law; gates 2557–2558
repeatedly flag that no map from cap tangent/normal frames to physical
spin frames has been derived, and that δ_cap, H_sphere and the zero-twist
case are "different geometries/path protocols, not contradictory
predictions"; gate 2561's decisive countercontrol (ordinary common-axis
Larmor precession gives W=I, i.e. the common field alone does **not**
select a nonzero cap holonomy) is itself a real, checked finding, not an
assumption — confirmed above via the ODE re-execution with (λ_A,λ_R)=
(c_A,c_R), which is exactly the common-axis case. Freshness re-check
against `origin/master` immediately before this commit: HEAD still at
`3ee0b72`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

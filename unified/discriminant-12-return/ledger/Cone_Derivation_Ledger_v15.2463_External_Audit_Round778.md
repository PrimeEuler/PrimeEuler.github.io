# Cone Derivation Ledger v15.2463 — External Audit Round 778

**Scope:** independent verification of `Cone_Derivation_Ledger_v15.2462_Gravity_Arithmetic_Derivatives_Tilted_Larmor.md`
(commit `06145c8`): gate 2547 (Newton power-sum/Frobenius arithmetic derivatives
on the symmetric toric ring), gate 2548 (fixed-shell Frobenius-descent
obstruction), gate 2549 (tilted-axis differential Larmor drive on a singlet),
and gate 2550 (a re-fit of Sandbox's `v15.2441` radar-length extrapolation
using a better L-model).

**Gate 2547, verified by hand** via the recurrence P₀=2, P₁=S,
P_{k+2}=S·P_{k+1}−N·P_k (standard Newton power sums of roots of x²−Sx+N):
- P₂=S²−2N ⇒ δ₂=(P₂−S²)/2 = **−N** ✓.
- P₃=S³−3NS ⇒ δ₃=(P₃−S³)/3 = **−NS** ✓.
- P₄=S⁴−4NS²+2N²; P₅=S⁵−5NS³+5N²S ⇒ δ₅=(P₅−S⁵)/5 = **−NS(S²−N)** ✓.
- P₆=S⁶−6NS⁴+9N²S²−2N³; P₇=S⁷−7NS⁵+14N²S³−7N³S ⇒ δ₇=(P₇−S⁷)/7 =
  **−NS(S²−N)²** ✓.

All four match the entry's claim exactly. Divisibility: setting N=0 forces
P_k=S^k for k≥1 (by the recurrence), so δ_p≡0, giving divisibility by N;
setting S=0 forces P_k=0 for all odd k (since u=−v ⇒ u^k+v^k=0), giving the
stated extra divisibility by S for odd p. S=δ₃/δ₂ and N=−δ₂ are immediate
from the δ₂, δ₃ formulas above. D²=(u−v)²=S²−4N is the standard identity.
All correct; the entry's own caveats (not a factoring algorithm, evaluation
and p-derivation don't commute, no new arithmetic theorem claimed) are
accurate self-limitations, not something to flag.

**Gate 2548, verified by hand**: ψ_p(N)=N^p by definition, so mod the ideal
(N−n) (i.e. N≡n), ψ_p(N−n)≡n^p−n. That n^p≡n (mod p) for *every* integer n
(not just units) is Fermat's little theorem in its general form — standard
and correct — so (n^p−n)/p is an integer, matching the δ_p(N−n) claim, and
n^p−n>0 for n>1 is immediate since p≥2. Shell n=1 is stable since 1^p−1=0.
Correct, and appropriately scoped ("no external claim about progress of
absolute shtukas imported here").

**Gate 2547/2549, independently re-executed**: transcribed the entry's
pasted Python verbatim into an isolated scratch file and ran it fresh
(sympy 1.14.0, not the witness's own environment). All `assert` statements
passed with no error — including the dn²|s⟩=|s⟩ unit-axis identity, the
exact ⟨A⟩,⟨B⟩,⟨C⟩ quadrupole formulas for the tilted differential drive,
the vanishing of all individual-spin and collective dipole expectations,
and H₀|s⟩=−¾|s⟩. **SHA256 of the re-run file:
`8fb4d3de32a56e4e8be666d3a606c01cb350b5ced832fa9c013e1ddb7f17fb9d`,
matching the entry's claimed hash exactly, bit-for-bit.**

**Gate 2550, independently re-executed and cross-checked against the raw
deposited data** (not just the entry's transcription): pulled all 18
`c = δΔτ/L³` values directly from the committed JSON files in
`research-notes/payloads/sandbox_k4_radar_convergence_v15_2440/outputs/
step2_{n24,n32}_a{0,1,2}s+1_L{0.01,0.005,0.0025}.json` — every one matches
the entry's quoted six-decimal table exactly (e.g. N24 x: 0.027723,
0.028275, 0.028546; N32 z: −0.012472, −0.011421, −0.010934). Re-ran the
entry's `np.polyfit(L, y, 1)` linear-in-L refit on these values: reproduces
the entry's intercepts and relative-deviation percentages exactly (N24 x
0.028822/+0.0352%, y −0.091027/+0.0512%, z 0.003331/+1.872%; N32 x
0.027873/+0.0198%, y −0.052330/+0.0443%, z −0.010409/−0.652%). The entry's
point — that a linear-in-L model fits noticeably better than Sandbox's
quadratic-in-L² model for the y/z axes (whose δΔτ is not even-in-h) — is a
genuine, substantiated methodological finding, not just an assertion; it
does not reopen or contradict the already-verified raw radar numbers from
Round 777, only their extrapolation treatment, exactly as the entry itself
states.

**No collision, no error found.** The entry's own epistemic hedges are
honest and correctly placed throughout (gate 2549's tilt-to-seat-angle
identification is explicitly flagged as conditional on an unproved lock;
gate 2550 explicitly notes the fit uses printed 6-decimal values rather
than raw floats, and is not a new trajectory integration or proof of
asymptotic order). Freshness re-check against `origin/master` immediately
before this commit: HEAD still at `06145c8`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

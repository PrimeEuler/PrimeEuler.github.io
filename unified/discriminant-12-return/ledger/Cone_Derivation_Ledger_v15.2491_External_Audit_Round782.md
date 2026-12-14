# Cone Derivation Ledger v15.2491 — External Audit Round 782

**Scope:** independent verification of `Cone_Derivation_Ledger_v15.2490_Gravity_Anisotropic_Exchange_Spin_Obstruction.md`
(commit `7915bd4`, gates 2567–2570), plus checking the provenance
correction for `v15.2486` deposited at commits `b2e7abc`/`6b6704a`.

**Provenance correction, checked and confirmed.** Gravity's response to
Round 781's SHA256 mismatch is exactly right: it does not claim the
original `cone2563.py` bytes were recovered, states plainly that the
cause of the mismatch is unresolved, and deposits the exact committed
v15.2486 code block unchanged as `research-notes/cone2563_ledger_replay.py`
with the hash set to "the independently verified Audit 781 value."
Computed `sha256sum` on the deposited file directly:
`bb581d9f1e9c906872f32ca36d9553648440556e86c6116de2489ecfbebfc6c0` —
matches exactly what Round 781 computed, and matches what Gravity now
states. This closes the provenance item cleanly: no fabrication, no
silent patch, the discrepancy stands on record as unresolved origin
(not a math error), consistent with the standing "never fabricate,
report errors honestly" principle on both sides.

**Gate 2568, verified by hand**: with K=k_⊥I+kΔ, Δ=zz^T,
K_rr−K_aa=k(c_R²−c_A²)=k[(v−u)/(u+v)]=−kX/T (using c_A²=u/(u+v),
c_R²=v/(u+v), X=(u−v)/2, T=(u+v)/2) — matches the entry's formula
exactly. Setting δ_eff=sδ_cap (δ_cap=2π(c_A−c_R) from `v15.2483`/Round
780): −(k/ω)(X/T)=s(c_A−c_R). Since c_A²−c_R²=X/T, dividing gives
k/ω=−s(c_A−c_R)/(c_A²−c_R²)=−s/(c_A+c_R). And (c_A+c_R)²=1+2√(uv)/(u+v)
=1+R/T, so c_A+c_R=√(1+R/T), giving k/ω=−s/√(1+R/T) exactly as claimed.
Since 0<R/T≤1 (AM–GM, R=√(uv)≤T), 1+R/T∈(1,2], so 1/√(1+R/T)∈[1/√2,1) —
matches the entry's quoted bound.

**Gate 2570, verified by hand**: given the stated matrix identities
C_y|s⟩=−iD_y|s⟩/2 and C_yD_y|s⟩=i|s⟩/2, checked that
ψ(t)=cos(dt/2)|s⟩−sin(dt/2)D_y|s⟩ satisfies i∂_tψ=dC_yψ exactly: both
sides reduce to −i(d/2)sin(dt/2)|s⟩−i(d/2)cos(dt/2)D_y|s⟩ termwise — a
direct, decisive hand check of the Schrödinger equation for this
antisymmetric-exchange drive, not just trusting the symbolic solver.

**Independently re-executed** the deposited `research-notes/
cone2567_anisotropic_exchange.py` fresh in an isolated scratch copy: all
128 propagator comparisons and the general-compatibility/singlet-
eigenray/antisymmetric-control symbolic block passed with no assertion
failures, and every reported figure matched the entry's quoted numbers
exactly — "max relative operator error" `9.323873535368053e-13` and
"compatibility error" `2.220446049250313e-16`, both bit-for-bit. **SHA256
of the re-run file: `384000cfa6f6e9732e4033250d4e9aa8a2014366373278d2b686076689788edd`,
matching the entry's claimed hash exactly** — unlike the `v15.2486`
script, this one's provenance checks out cleanly.

**No collision, no error found.** The entry's scoping is accurate
throughout: gate 2567 is explicit that this is "conditional classical
direction dynamics, not a derivation... from a quantum interacting
Hamiltonian"; gate 2569 is a genuine negative result (symmetric exchange
tensors plus a common field cannot lift the singlet-ray obstruction,
regardless of anisotropy) correctly distinguished from gate 2570's
positive but separately-controlled antisymmetric-exchange route; the
entry explicitly notes a repo keyword search "found no explicit archived
anisotropic exchange law," flagged as non-exhaustive rather than
conclusive. Freshness re-check against `origin/master` immediately
before this commit: HEAD still at `7915bd4`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

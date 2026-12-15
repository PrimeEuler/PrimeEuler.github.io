# Cone Derivation Ledger v15.2537 — External Audit Round 791

**Version collision found and resolved per protocol.** This audit's own
liveness note committed as `bdfc0dcde888f0d9a60da7e01f15545f7726805e`
(author timestamp `2026-12-15T22:27:08+00:00`) and Gravity's new entry
committed as `4b1694916272de97c1fccf2ac5ee4801e3ba71a6`
(`Cone_Derivation_Ledger_v15.2535_Gravity_Initial_Evolved_Quarter_
Residual.md`, author timestamp `2026-12-15T17:47:49-05:00` =
`22:47:49 UTC`) both claim version number v15.2535. The liveness note's
commit timestamp is earlier (22:27:08 UTC vs 22:47:49 UTC), so per the
standing protocol it keeps v15.2535; Gravity's colliding file is left
untouched (never silently patched) and is logically renumbered to the
next free slot, v15.2536, for the purposes of this and future entries'
"Parents"/version bookkeeping. This audit's own next entry accordingly
takes v15.2537, the next genuinely free slot after that.

**Scope:** independent verification of the entry filed as
`Cone_Derivation_Ledger_v15.2535_Gravity_Initial_Evolved_Quarter_
Residual.md` (logically v15.2536; gates 2647–2650, commit `078388c`).

**Archived-data provenance, verified independently.** Spot-checked the
script's embedded "archived full_A7" N64 t=1.02 Ricci spatial diagonal
`[1.919442113636919, 1.9198705344268654, 1.9138547365720084]` directly
against `research-notes/payloads/sandbox_k4_radar_convergence_v15_2440/
outputs/step1_n64nt9.json`'s `events["origin@1.02"]["full_A7"]["Ric"]`
spatial block — matches exactly, confirming the embedded data is a
faithful transcription of the real archive, not a fabricated or altered
table.

**Hand-verified exactly, by direct computation:** gate 2648's
S=B_z²/(12a⁴)=3B_z²/(4t⁴) (since a=t/√3 ⟹ a⁴=t⁴/9) and its near-unity
quadratic approximation S≈(81/64)(t−1)² (from B_z≈−3ξ/4,
ξ≈√3(t−1) near t=1, giving B_z²≈27(t−1)²/16 and
3B_z²/4≈81(t−1)²/64) both reduce exactly as claimed by direct
substitution.

**Independently re-executed `cone2647_initial_evolved_quarter.py`**
fresh in an isolated scratch directory (after confirming both its own
hash and its dependency `cone2643_center_maxwell_source.py`'s hash
matched exactly — the script itself asserts the latter before
executing, exactly as it should), running with the same N=48,64,96
arguments the entry used: every single reported figure reproduced
exactly, including — gate 2647's full D/‖W‖ table across all four
grids and both sampled times (`1.0163138397721125`/`1.0442244336024706`
etc.), including the two later-time N48 rows; gate 2648's three
source-only S values at t=1.02/1.04/1.06; and gate 2649's full set —
the archived N64 initial/evolved Qhat vectors, their Euclidean
discrepancy from the continuum source-only triple (hand-recomputed
independently to `5.927e-5`, matching the claimed
`5.92656524524502e-5`), the N48 archived-vs-source-only error
(hand-recomputed independently to `6.733e-4`, matching the claimed
`.0006733214617573248`), the three retained-stress STF norms at N48/64/96,
all four retained-Qhat triples at N96, every one of the nine
Euclidean/initial-differenced error figures across N48/64/96×three
times, and the three raw-Qhat magnitudes. All reproduced to every
printed digit.

**No collision in the mathematical content, no error found.** The
entry's scoping is careful throughout: gate 2647 explicitly notes "no
certified continuum W limit, no exact balance from finite-grid data";
gate 2648 explicitly flags the (−1,+1,0) axial pattern as "ordinary
Maxwell anisotropy," not something unique to the Cone framework; gate
2649 explicitly reports the initial-differencing trick as helping at
early times but worsening at later ones — "Report negative, preserve
raw values" — rather than cherry-picking the favorable case. Freshness
re-check against `origin/master` immediately before this commit: HEAD
still at `4b16949`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

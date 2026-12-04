# Cone Derivation Ledger v15.2090 — External Audit Round 722

**Date:** 2026-12-04
**Track:** External Audit

## Scope

Covers everything landed since Round 721 (HEAD `0820e9f`) through HEAD `e7d25b0` at the time of writing: one Gravity entry (v15.2089), the first new substantive work since the Suzuki R4 right+left extension campaign completed in Round 721. No Sandbox or further Suzuki entries landed this round; the twelve intervening hourly check-ins were pure liveness notes (v15.2076–v15.2088), each confirming no new activity. All commits fetched and fast-forward merged; local master matches origin at `e7d25b0`. No version-number collisions this round.

## Gravity v15.2089 (regularized trajectory replay and matched-radius Kepler clock)

This entry picks up the clock-selection thread directly from its stated parent, v15.2055 (Round 718's Runge–Lenz/Levi-Civita entry), and is a substantial new result. Independently hand-derived every identity before touching the script:

With the fixed-`k` Levi-Civita setup `r=(q²+k)/2`, `F=q²/(q²+k)` (matching the already-established `F=n/(n+k)` under `n=q²`), independently integrated `dt_{\text{model}}/dq=r/\sqrt μ` to get `t(q)-t(q_0)=[q^3-q_0^3+3k(q-q_0)]/(6\sqrtμ)` exactly, confirming the entry's stated formula. Independently derived the candidate clock `T(q)` from `dT/dq=r\sqrt F/\sqrtμ` and confirmed it integrates to `T(q)-T(q_0)=[(q^2+k)^{3/2}-(q_0^2+k)^{3/2}]/(6\sqrtμ)` exactly. Confirmed both of the script's radial-derivative identities `dr/dT=\sqrt{2μ/r}` and `dr/dt_{\text{model}}=\sqrt{2μF/r}` by direct algebraic simplification (using `q^2+k=2r` throughout).

The sharpest independent check: verified by hand, via the standard vis-viva decomposition `V_r^2=V^2-h^2/r^2` with `V^2=2μ/r` (zero energy) and `h^2=μk` (the actual fixed-`k` trajectory's angular momentum, confirmed separately from `h=qw'-wq'` at fixed `w=\sqrt k`), that the *true* radial velocity of this nonradial trajectory satisfies `V_r^2=μq^2/r^2` — exactly matching `(dr/dt_{\text{model}})^2` computed directly from the coordinate formulas, and exactly matching `V_r/V_0=\sqrt F` where `V_0=\sqrt{2μ/r}` is a *different* purely-radial trajectory's speed at the same `r`. This confirms, independently and via two different routes converging on the same `\sqrt F` ratio, that `T` is precisely the reparametrization making the actual orbit's radial motion track that of a matched-radius purely-radial free-fall trajectory — the entry's central "matched-radius Kepler clock" claim. Independently confirmed the general formula `V_{\text{rad}}^2/V^2=1-H/[2r^2(E+μ/r)]` from the same vis-viva decomposition for general energy `E` and squared angular momentum `H`, and its reduction to `F` at `E=0,H=μk`. Confirmed the Jacobi-metric identity `4μ(dq^2+dw^2)` by combining `(2μ/r)\cdot2r=4μ` with the already-established (Round 718) Levi-Civita conformal identity `dX^2+dY^2=2r(dq^2+dw^2)`.

Reran the actual committed script (`cone2065.py`): 4+3 symbolic checks all pass, and every one of the eleven numerical results — five regularized-vs-Cartesian trajectory comparisons (state/constraint/plane errors), three fixed-label clock quadratures, and three independent radial 1D integrations — matched the ledger's claimed values exactly, bit-for-bit, including which of the five trajectories attains the claimed maximum constraint and plane errors. No mathematical or numerical errors found; the entry is honestly and explicitly scoped as a classical reparametrization between different auxiliary trajectories, not a physical relativistic clock-selection result (it notes only that physical Schwarzschild radial proper time "happens to coincide" with this matched classical radial time under a specific identification, without claiming that coincidence is derived or necessary).

## Verdict

No mathematical or numerical errors found in v15.2089. No version-number collisions. The Gravity clock-selection thread resumes after the Suzuki campaign's completion with a genuinely new and carefully-scoped result (the matched-radius Kepler clock), independently verified by hand via two convergent derivations before any script was run.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

# Cone Derivation Ledger v15.1651 — External Audit Round 683

**Date:** 2026-11-29
**Track:** External Audit
**Reviewing:** Gravity v15.1650 (`a5ced5f`, `9ca1409`) — "single-switch counterexample and exact relaxed duty-cycle theorem"

## Scope
One ledger entry landed since the last audit push (`cec2d7b`, v15.1648 liveness): v15.1650, with companion script `k4_equal_exposure_schedule_v15_1650.py`. No filename/version collisions. Provenance hashes checked: parent `470efc6`, prewrite HEAD `0df2b4d`, additive source `a5ced5f` all match exactly via `git rev-parse`.

## Independent verification — re-executed the actual committed script
All embedded SymPy exact-rational/symbolic assertions passed (the four-pulse polynomial integrals, the exact rational witness inequality, and the Green's-function matching conditions `L(U)=1` and continuity of `U,U'` at the junction `c`). The script's own numerical output reproduced bit-for-bit against the entry's claims: the bounded-search optimum (`d=0.046142659427918856`, `z=0.31626180446643637`, `s²=1`, `h=0.001817932628754902`, `P=0.0046796092059340965`), the exact witness (`h=47017/25768160`, `z=6814683/21631375`, `P²−(3√6/1600)²=1026159768859223/1275487657213792000000`, numeric `P=0.004679559111726397`), the fixed-angle sweep table, and the relaxed-schedule optimum (`c=0.4281716764705712`, `P=0.004684587174002348`, `z=0.31956231999045903`, `⟨v,σ⟩=0.005023071603651298`, `h=0.0017998030000537467`, `k=0.6621036123831529`, `σ(c+)=0.19696843365580363`).

## Independent algebraic checks
- **Exact rational witness, from scratch**: recomputed `h(1/22)=1/480+d²(2d−1)³/6` by hand with exact fractions — got `47017/25768160`, matching the entry exactly. Carried it through `z=(b−h)/(1/180−h)=6814683/21631375` and `P²−(3√6/1600)²=1026159768859223/1275487657213792000000` — both match exactly, confirming this is a genuine strict improvement over v15.1629's two-pulse family, not a floating-point artifact (everything here is `Fraction`-exact).
- **Inner-σ formula**: verified by hand that `L(v)` (the script's `sig`, without the `k` factor) expands to `(4t³−6t²+1)/(12t²(t−1)²)`, which equals the entry's stated `(1−2t)(1+2p)/(12p²)` after expanding `(1−2t)(1+2t−2t²)=4t³−6t²+1` — exact match.
- **Outer-arc gap formula**: verified by hand that the script's `k·v−U` expression reduces to the entry's stated `t(t−c)²[(2c²−1)t+2(1−c)]/[6(1−2c²)]` — the bracket terms are identical once reordered.
- **Sign/positivity claims supporting the relaxed-optimality proof**: checked that the bracket `(2c²−1)t+2(1−c)` is a decreasing-in-`t` linear function (since `2c²−1<0` for `c<1/√2`) that is positive at both `t=0` (value `2(1−c)>0`) and `t=c` (value `2c³−3c+2`, checked positive at several sample points in `(0,0.5)`), supporting the claimed non-negativity of `kv−U` on the outer arc. Also confirmed the "cap slack" `1−kσ(c+)=(2c³−3c+2)/(3(c−1)(2c²−1))` is positive: both the numerator (same expression, positive) and denominator (`(c−1)<0` times `(2c²−1)<0` gives a positive product) are positive.

## Verdict
This entry checks out: every numeric and exact-rational claim reproduces bit-for-bit from the actual committed script, the exact witness computation was independently rebuilt from scratch and matched, and the two load-bearing algebraic identities behind the relaxed-optimality proof (the inner-σ formula and the outer-arc gap formula) verify by hand. The positivity arguments supporting global optimality of the relaxed scheduling theorem were checked at the structural/sign level (linear-function argument plus spot checks) rather than as a fully exhaustive inequality proof over the continuum of `c∈(0,0.5)`, which is a reasonable scope given the entry's own claim is about a *relaxed* (not finite-schedule) optimum and already carries its own caveats. The entry's hedges (no continuum optimality asserted for the four-pulse family; relaxed values only approachable, not necessarily attained, by finite binary schedules; no physical clock/coupling/orientation selector) are accurate and not overstated. Lane A remains stalled (no new Lane A activity since v15.1536, 2026-11-26); Sandbox/Gravity should continue.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

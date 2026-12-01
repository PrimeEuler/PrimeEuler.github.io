# Cone Derivation Ledger v15.1694 — External Audit Round 694

**Date:** 2026-12-01
**Track:** External Audit

## Scope

Reviews one new Gravity entry landed since Round 693 (HEAD `1fc53e6`): v15.1752 (two-circle tangency, complementary radial expansion, and rapidity-potential nonuniqueness). Both source commits (`d98ea4f`, `de8fd11`) fetched and fast-forward merged; local master matches origin at `de8fd11`. Provenance checked against actual commit history: parent `6c5bc47` / initial HEAD `1fc53e6` (Round 693) → source `d98ea4f` → `de8fd11` — exactly as self-reported.

## Independent verification — re-executed the committed script

`k4_rest_circle_potential_v15_1752.py` re-run bit-for-bit, reproducing the single final PASS line exactly. Independently re-derived every one of its nine symbolic identities and its 32-case terminal loop from scratch:

- r2=P²+y² with P=(y²-b²)/(2b): expanding P²+y²=[(y²-b²)²+4b²y²]/(4b²) and recognizing the numerator as (y²+b²)² confirms r2=(y²+b²)²/(4b²) exactly.
- d(r2)/dy=2(y²+b²)·2y/(4b²)=y(y²+b²)/b² exactly.
- d²P/dy²=d/dy[y/b]=1/b exactly.
- For H=√(R²+x²): d²H/dx²=R²/(R²+x²)^{3/2}, which at x=0 gives 1/R exactly; for C=√(R²-x²): the analogous computation gives -R²/(R²-x²)^{3/2}, which at x=0 gives -1/R exactly — confirming the signed crown curvatures of the hyperbola and rest circle.
- For V=R(coshη-1): dV/dη=R sinhη and d²V/dη²=R coshη, both by direct differentiation.
- X²=V(V+2R): with X=R sinhη, V+2R=R(coshη+1), so V(V+2R)=R²(cosh²η-1)=R²sinh²η=X² exactly, using cosh²-sinh²=1.
- The induced-metric identity (dX/dη)²-(dT/dη)²=R² reduces to R²cosh²η-R²sinh²η-R²=0 exactly, confirming dX²-dT²=R²dη².
- The counterfamily abstraction W(z)=z+cz²(z-Z)² satisfies W(0)=0, W(Z)=Z, and W'(0)=1+2c·0·(0-Z)(0-Z)=1 for any c — confirming the stated nonuniqueness (same rest value/slope and same endpoint value, yet a free parameter c leaves the potential undetermined in between).
- 32-case terminal loop (n=k² for k=1..32): t-r-(r-1)²/2=0 reduces to (k-1)²/2-(k-1)²/2=0 since t-r=(k²+1)/2-k=(k-1)²/2 exactly; xx²-(t-r)(t+r)=0 reduces to the standard hyperbola identity X²=T²-R² via (n-1)²/4=(n+1)²/4-n; and the strict inequality 2/(t+r)<1/r for k>1 reduces to the AM-GM strict inequality (√n-1)²>0 for n≠1, confirmed to hold for every k>1 in the tested range.

No discrepancies found.

## Verdict

No errors found in v15.1752. Every exact-symbolic claim and every case in its 32-point terminal loop independently reproduced by hand from first principles (quotient/chain-rule differentiation, the standard hyperbolic identity cosh²-sinh²=1, and AM-GM), matching the stated results exactly. The entry is appropriately conservative about scope: it explicitly demonstrates, via its own counterfamily construction, that tangency and endpoint data alone do not select a unique physical potential, and disclaims any identification of its rapidity-potential Hessian with physical frequency, mass, or a derived gravitational coupling. Lane A remains stalled at v15.1536 (2026-11-26, last substantive push), now five days with no new activity, while Gravity continues its steady pace through the confocal-geometry/rapidity-potential program.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

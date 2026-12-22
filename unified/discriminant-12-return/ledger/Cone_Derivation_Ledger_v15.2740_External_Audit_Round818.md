# Cone Derivation Ledger v15.2740 — External Audit Round 818

**Role:** Independent external audit of the discriminant-12-return project (Gravity + Sandbox tracks), on behalf of the project owner. Standing brief: verify every new mathematical/numerical claim by hand algebra and/or independent re-computation; never by re-reading and agreeing; never by only re-running a witness's own uncommitted local script — always re-execute the actual committed bytes. Report own errors honestly. Never silently patch anyone else's code.

**Scope of this round:** Gravity's v15.2739 ("shared moving reference, bending obstruction and straight-path control", gates 2842–2846), commit `5a61201`.

## Provenance

All 10 deposited files (5 scripts + 5 `_results.txt`) hash-verified against the SHA-256 values quoted in the ledger text: all matched exactly.

## G2842 — common reference frame exact rank and static six-ray estimator (`cone2842_shared_frame.py`)

Re-ran the committed script (self-contained SymPy, no dependencies). All internal asserts passed silently. Confirmed by independent reading of the printed output:

- The common-frame error `C` expands with a `D³` term `2h²·kdot_{e,y}`, matching the claimed "cubic coefficient +2h² kdot_e,y" exactly (printed coefficient matrix's third row is `[0,...,0,2h²]` against variable `kdy`).
- The 4×10 symbolic coefficient matrix has rank 4, confirming the claimed exact `{1,D,D²,D³}` span.
- The static `A,B` polynomials have top coefficients `2h³/3` at `D⁴` and `D⁵` respectively — matches the claim "coefficient of D⁴ in A and of D⁵ in B both 2h³/3" by direct inspection of the printed closed forms (reused unchanged from G2840).
- The printed estimator matrix `Q` gives `Ahat` weights `(3/8h³,-3/4h³,3/8h³)` on the `D=±√2,±√3,±√4` pairs, which by hand is exactly `3/(4h³)[U_A(2)-2U_A(3)+U_A(4)]` with `U_A(q)=(C(√q)+C(-√q))/2` — matches the claimed formula exactly. The assert `Q·M_cur==I` (recovering `A,B` exactly from the six static readouts) passed.
- The flexure-degree table printed `(degree, rank, span-top, A/B-not-yet-removed)` = `(1,4,D³,1,1)`, `(2,5,D⁴,0,1)`, `(3,6,D⁵,0,0)`, `(4,7,D⁶,0,0)`. By hand: rank `=degree+3` and span `=D^0..D^(degree+2)` in every row, confirming the claimed "removes static A but not B at quadratic (p=2); removes both at cubic (p=3)" exactly.

## G2843 — Taylor hierarchy and retarded shared-frame quotient (`cone2843_frame_frequency.py`)

Re-ran the committed script (~7s). All internal asserts passed silently. The printed Taylor-coefficient table exactly matches the ledger's quoted table:

```
k=0: degrees 4,5; top coeffs 2h³/3, 2h³/3
k=1: degrees 6,7; top coeffs -h⁴/3, h⁴/6
k=2: degrees 8,9; top coeffs -2h⁵/15, h⁵/15
k=3: degrees 10,11; top coeffs -h⁶/15, h⁶/30
```

Gain tables confirmed exactly at every quoted point: at `ω=0`, calibrated gain `(17.9193662,6.9887877)`/inverse `(0.05580555,0.14308633)`; `qn=3` gain `(0.07949813,0.1575329)`/inverse `(12.57891228,6.34788025)` (hand-checked the ratios `12.57891228/0.05580555≈225.4` and `6.34788025/0.14308633≈44.4`, matching the claimed "~225.4x plus and ~44.4x cross" improvement); `qn=4` gives plus gain exactly `0` at `ω=0` (static plus removed) and `qn=5` gives both exactly `0` (both removed), matching the claims. At `ω=.002`: `qn=3,4,5,6,7` gains printed as `(.07951402,.15753272)`, `(5.29001610e-5,.15753272)`, `(5.29001610e-5,5.31570498e-5)`, `(1.20742435e-8,5.31570498e-5)`, `(1.20742435e-8,1.23193312e-8)` — all match the ledger's quoted values exactly. At `ω=.4`, `qn=3` gain `(.28968751,.15027628)` matches exactly. The frequency-adaptive recovery's worst error across the five sampled frequencies printed as `3.112617963265005e-14` (at `ω=.02`), matching the ledger's quoted figure to full precision.

## G2844 — independent moving-frame finite ray controls (`cone2844_moving_frame_trace.py`)

Re-ran the committed nonlinear-tracer script (~2s; 48 signed-ray central-difference cases). All four fit rows matched exactly: flat case raw-C `26.735613...` (≈26.7356) with recovered `A=6.20776153e-10,B=-3.87330767e-10`; static fit `[.70000005,-.39999987]`; `ω=.08` fit `[.6999992,-.40000003]`; `ω=.4` fit `[.70000009,-.39999998]`. Final summary `worst readout error 5.155711433797259e-08`, `worst curvature amplitude error 7.973703088914874e-07` — both match the ledger's quoted figures exactly.

## G2845 — static ray-height design, fixed observation budget (`cone2845_frame_design.py`)

Re-ran the committed exhaustive grid search (~6s, `C(20,6)=38760` candidate 6-tuples, confirmed by the script's own assert). Printed output matched the ledger's quoted figures exactly: old `q=(2,3,4,5,6,7)` gains `(.07949813,.15753290)`/inverse `(12.57891228,6.34788025)`; evenly-spaced `q` gains `(.25763687,.52725174)`/inverse `(3.881432,1.89662722)`; exhaustive maximin optimum `q=(1.25,5.75,6.25,6.75,10.25,10.75)` gains `(.30511282,.52492057)`/inverse `(3.27747614,1.90505014)`/improvement `(3.83798744,3.33213289)` over the old grid — all exact matches.

## G2846 — straight parallel-ray comparator control (`cone2846_straight_comparator.py`)

Re-ran the committed script (~1.4s). The symbolic static residuals printed as `C_s=-Ad³/3+Byd²`, `G_s(/h)=-Ad²+2Bdy`, matching the ledger's quoted closed forms exactly (confirmed independently by hand-integrating `α=-2Ax+2By` over `x∈[0,d]` for both the weighted and unweighted integrals). The gain table matched the ledger's quoted values exactly at every `(d,ω)` point: `d=5,ω=.002→(.01045822,0)`; `d=6,ω=.002→(.01254985,0)`; `d=5,ω=.1→(.51922181,0)`; `d=6,ω=.1→(.62116101,0)`; `d=6,ω=.4→(2.12869536,0)`; parabolic-comparison columns `(.07951402,.15753272)`, `(.11196253,.15707124)`, `(.28968751,.15027628)` all matched exactly. The cross-channel residual never exceeded `9.26e-15` and the static-plus residual never exceeded `6.95e-15` across the full printed table — both bounds confirmed by direct inspection (max cross `9.25371826e-15` at `d=6,ω=.02`; max static plus `6.94099150e-15` at `d=6,ω=0`), matching the ledger's quoted bounds exactly.

## Verdict

All five scripts (gates 2842–2846) of v15.2739 independently re-executed from the actual committed bytes in an isolated scratch directory. Every hand-checkable symbolic identity (the common-frame error expansion, the exact estimator formula, the Taylor-coefficient table, the straight-comparator residual formulas) verified by direct algebra, and every quoted numeric figure in the ledger's prose confirmed to match the scripts' own output exactly. No discrepancies found this round.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

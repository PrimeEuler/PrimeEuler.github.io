# Cone Derivation Ledger v15.2571 — External Audit Round 797

**Scope:** independent verification of `v15.2569` (gates 2679–2683,
native AM–GM face-restriction spectral decomposition and a 26-direction
angular cubature) and `v15.2570` (gates 2684–2689, a screened-elliptic
closed form for the electric Weyl reconstruction, exact continuum
initial/second-jet Taylor expansion, and a genuine continuum quartic
balance coefficient).

## v15.2569

**Hand-verified the K4 restriction spectrum exactly**, independent of
the script, for `d=3`: retaining `m=3` of 4 factors gives
`t=m−1=2, r=k−m=1`, so `U`-block eigenvalue-1 multiplicity
`t(t+1)/2−1=2`, `W`-block (dim `r(r+1)/2−1=0`, absent), cross-block
eigenvalue-`1/2` multiplicity `tr=2`, bridge eigenvalue `r/d=1/3`
multiplicity `1` — totaling `5`, matching `{1:2, 1/2:2, 1/3:1}` exactly.
Retaining `m=2` gives `t=1,r=2`: `U`-block mult `0`, `W`-block
eigenvalue-0 mult `2`, cross mult `2`, bridge `r/d=2/3` mult `1` —
matching `{0:2, 1/2:2, 2/3:1}` exactly.

**Independently re-executed `cone2679_amgm_face_restriction.py`**
(hash `3e618a20...`, git blobs confirmed exact for both the script and
its results file) in an isolated scratch directory and diffed the
output against the deposited `cone2679_amgm_face_restriction_results.txt`
— **byte-for-byte identical**, including the 246 exact-rational
controls, all four K4 retained-factor spectra, the uncentered-omission
and two-sided-restriction counterexample triples, the inversion-even
`4α` coefficient, the 26-direction spherical-moment weights
`{1/21, 4/105, 9/280}` and 120 monomial tests, and the 25-sample
exact `2/15`/`8/105` angular-invariant controls.

## v15.2570

**Hand-verified the delicate Hessian-chain computation in gate 2687
exactly**, combining values the script also asserts: from the stated
`S_ss=(9/8,9/8,−9/4)`, `LS0=(−21/100,93/200,−51/200)`,
`AS0=(−3/40,51/40,−6/5)`:
`C_loc,ss = −3S_ss−18LS0+12AS0`. Componentwise:
`−3(9/8)+(−18)(−21/100)+12(−3/40) = −27/8+3.78−0.9 = −0.495 = −99/200`;
`−3(9/8)+(−18)(93/200)+12(51/40) = −3.375−8.37+15.3 = 3.555 = 711/200`;
`−3(−9/4)+(−18)(−51/200)+12(−6/5) = 6.75+4.59−14.4 = −3.06 = −153/50`
— all three match `C_loc,ss=(−99/200,711/200,−153/50)` exactly. Then,
with the density Hessian jet `3·STF(diag(.36,.0225,0))=(279/400,
−63/200,−153/400)` (also hand-confirmed: `STF` of `diag(.36,.0225,0)`
is `diag(.2325,−.105,−.1275)`, times 3 gives exactly that triple),
`const=(3/2)(C_loc,ss+jet)` gives componentwise `(3/2)(−99/200+279/400)
=243/800`, `(3/2)(711/200−63/200)=243/50`, `(3/2)(−153/50−153/400)
=−4131/800` — matching the claimed Taylor coefficient
`diag(243/800,243/50,−4131/800)` exactly.

**Hand-verified gate 2688's `(p2·p4)/‖p2‖²=−677/180` exactly** from the
stated `p2=(81/16)(1,1,−2)` and `p4=(−1251/64,−5931/320,6093/160)`: the
dot product reduces to `−1480599/2560` and `‖p2‖²=19683/128`, giving
ratio `−1480599/(20·19683)=−677/180` (using `677·2187=1480599` exactly,
`2187=3⁷=393660/180`).

**Independently re-executed all four scripts from scratch** after
confirming every SHA256/git-blob hash matched exactly, and after
confirming the two unchanged frozen dependencies
(`cone2667_streaming_green.py`, `cone2671_local_solid.py`) hash
identically to their previously-audited copies (Rounds 794/795):
- `cone2687_weyl_jet_controls.py`'s `jets()`: the "125/125 modes incl
  homogeneous" rational control, and every one of `S_ss`, `LS0`,
  `AS0`, `C_loc,ss`, the screened Hessian, and the final
  `const=(243/800,243/50,−4131/800)` triple matched exactly (confirming
  the hand derivation above independently a second way); `P2,P3,P4,n4`
  matched exactly (`n4=−677/180`); `p=−86.2544827843994`,
  `c=235.09677426140357`, relative quartic `33.36613028108859`, actual
  quartic `7844.269598669665` all matched exactly.
- `cone2685_initial_screened.py`: all six `J`-rows' `W0` norms matched
  the gate's table exactly, including `J=2048`'s diagonal
  `(−0.02043175011957033, 0.00432669864585935, 0.016105051473710982)`.
- `cone2684_screened_weyl.py`: ran the full reproduce recipe — control
  mode at `N=24` (`t=1,1.02,1.06`) and `N=64` (`t=1.02,1.06`), giving
  max `rawcheck=1.0408340855860843e-17`, matching the claimed
  "Maximum direct difference 1.041e-17" exactly; analytic mode at
  `N=48,64,96` for `t=1,1.02,1.04,1.06`; and the `N=64,m=16` refinement
  at `t=1,1.06`.
- `cone2686_matched_weyl.py` on the fresh analytic logs: every `D2`
  value in the resulting `N=48,64,96` table matched gate 2688's table
  exactly (e.g. `N=96,t=1.06: D2=0.775193492833355`), and the `m=16`
  refinement reproduced the claimed "same displayed matched ratio as
  m8" with a `≤2e-18` component difference exactly.
- `cone2687_weyl_jet_controls.py`'s `angular()` on the fresh `N=96`
  matched data: max angular-vs-Frobenius difference `1.11e-16` and
  cubic-identity difference `2.12e-22` (matching the claimed `1.12e-16`
  / `2.12e-22`), and the GL160-vs-Bessel transform check gave
  `5.83e-16`, matching gate 2685's claim exactly.

**No error, no collision found.** Both entries are consistently
careful about scope — v15.2569 repeatedly flags its AM–GM
correspondence as conditional, not a physical selector, and v15.2570
is explicit that the screened-elliptic closure is a reformulation (not
new physics), that the convergence proof in gate 2685 gives no finite-N
certificate, and that the quartic coefficient in gate 2688 is an
`ε→0+` asymptotic, not a finite-time-certified approximation.
Freshness re-check against `origin/master` immediately before this
commit: HEAD still at `6ee414f`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

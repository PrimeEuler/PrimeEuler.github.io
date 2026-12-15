# Cone Derivation Ledger v15.2499 — External Audit Round 784

**Scope:** independent verification of `v15.2497_Gravity_Optical_Gyro_
Cross_Calibration.md` (gates 2587–2590, commit `6f74a63`) and
`v15.2498_Gravity_Full_Ray_Gyro_Cross_Filter.md` (gates 2591–2594, commit
`5756a1b`): the exact optical/gyroscope reconstruction-matrix identity,
a frozen-curvature vs. full-geodesic optical comparator, and an exact
temporal cross-filtering identity replacing simple moment-matching.

**Gate 2587, verified by hand** from M_ik=B_ki+ε_ikj Ric_0j/2 (established
in `v15.2494`/Round 783), Q_k=B_ab/3, P_k=−Ric_0k/6 (established
`v15.2531`-era optical identities): for cyclic (a,b,k), ε_abk=+1 so
M_ab=B_ba+Ric_0k/2=3Q_k+(−6P_k)/2=3(Q_k−P_k); ε_bak=−1 so
M_ba=B_ab−Ric_0k/2=3(Q_k+P_k) — both match exactly. For the diagonal,
using B traceless: X_z−X_y=[B_yy+B_zz−2B_xx]/6=−B_xx/2 (since
B_yy+B_zz=−B_xx), giving M_xx=B_xx=−2(X_z−X_y) exactly as claimed.

**Gate 2589, verified by hand**: the second central moment of
w_o(s)=6s(1−s) about s=1/2, computed directly via substitution u=s−1/2
(w_o=3/2−6u²), is ∫_{−1/2}^{1/2}u²(3/2−6u²)du=3/2·(1/12)−6·(1/80)=1/20,
matching μ_o=1/20 exactly. For w_g(s)=2sin²(πs)=1−cos(2πs), the same
substitution plus the standard antiderivative of u²cos(ku) gives
∫u²cos(2πu)du=−1/(2π²) over the same interval, so
μ_g=1/12−1/(2π²) exactly as claimed. L/D=√(μ_g/μ_o)=√(5/3−10/π²); numeric
check: 5/3−10/π²=1.666667−1.013212=0.653455, √0.653455=0.808366, matching
the entry's quoted `0.8083655300934651` exactly.

**Independently re-executed both new scripts**, following each entry's
own stated reproduction recipe (copying the already-audited parent
scripts `cone2583_straight_excursion_fw.py` and
`cone2587_optical_gyro_calibration.py` to the sibling filenames
`cone2583.py`/`cone2587.py` the new scripts import, and confirming their
own internal parent-hash assertions pass):
- `cone2587_optical_gyro_calibration.py`: the 100-seed random-calibration
  max error, all four frozen-optical L-value matrix/closure errors, the
  extrapolated optical/gyro/cross-mismatch figures, the matched
  L/D=0.8083655300934651, both fourth moments, and all four time-window
  matched differences all reproduced exactly, matching the entry's
  quoted numbers digit-for-digit. **SHA256
  `dca5db173ccf33cacd376f46135961b8e6665ded05ff24a7662f9a6ad45e93c9`
  matches exactly.**
- `cone2591_full_ray_gyro.py`: all four full-ray L-value error/closure
  pairs, the curvature finite-difference error, the max null/screen
  residual over 24 ray checks, both optical Richardson-extrapolation
  errors, the full-optical-vs-gyro mismatch, and the 36 cross-window
  control comparisons all reproduced exactly. **SHA256
  `d820ffeefe1cef81d2678c4542306b209d9e74f868c23cffeff7a2107d1ea395`
  matches exactly.**

**No collision, no error found.** Both entries are careful about scope
throughout: gate 2588 explicitly distinguishes a frozen-curvature Jacobi
solve from true null-geodesic transport, and gate 2592 confirms by
direct re-run that "raw optical error is larger than frozen comparator,
so freezing curvature was not innocuous at finite L" — a genuine,
checked finding rather than an assumption; gate 2592 also correctly
notes that full spatial inversion (not just x→−x) is the actual isometry
making the even-in-length expansion valid, clarifying rather than
glossing over a subtlety in the earlier frozen-curvature version. Gate
2593's cross-filter identity is explicitly flagged as "a quadrature
consistency control of a mathematical identity, NOT numerical evidence
of an exact equality of finite metric experiments." Freshness re-check
against `origin/master` immediately before this commit: HEAD still at
`d286712`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

# Cone Derivation Ledger v15.2702 — External Audit Round 807

**Scope:** independent verification of `v15.2699` (gates 2774–2779,
"Complete linear curvature reconstruction, finite affine shear and
comoving clock functional") and `v15.2700` (gates 2780–2783,
"Fermi-calibrated supported/free clocks: continuum differential and
hinge readout"). Together these: reconstruct the full linear Riemann
tensor directly from the ADM/metric-jet formalism and cross-check it
against the independently corrected electric Weyl tensor; prove exact
frozen-source trace/Ricci STF closure identities; bound all-band
trace/mixed-curvature continuity using the odd parity of `M` under full
spatial inversion; give a finite first-order affine Jacobi
optical/timelike tidal detector with sign-certified `S` at two anchor
times; define a finite held-comoving mirror-clock functional (with an
honestly disclosed sign flip at the finest sampled band, left
unresolved); bound the coarse clock tail; introduce an "equal initial
proper-distance" protocol using exact Milne-to-Fermi radial pullback
coordinates, with supported/free mirror variants; derive directed
continuum clock-signal bounds; combine the finite clock and finite
optical reconstructions into a conditional sign certificate for `S`;
and sharpen that certificate with an exact Jensen/concavity improvement
of the spatial modulus envelope.

**Hash-verified all 40 deposited files** (20 new `.py` + 20 new `.txt`
across both entries) — all matched the ledger's claimed SHA-256 exactly.

**Verified both archived git-object citations in gate 2774's text.**
`git cat-file -t 36a2f27b573ab269cff8c48bc89ba9793aea7361` returns
`commit`, and `git ls-tree -r` on that commit confirms the exact cited
path
`unified/discriminant-12-return/research-notes/payloads/sandbox_k4_radar_convergence_v15_2440/src/k4_common_full_metric_assembly_v15_1347.py`
exists there. `git log -1 --format="%H %s"` on
`a7925b3738ff32edf3676ea77d4a9701cc07355d` returns "Ledger v15.2543:
additive Weyl Laplacian correction and direct spectral evolution
(2667–2670)", matching the "corrected electric Weyl" citation exactly.

**Hand-derived gate 2775's homogeneous-mean trace identity
independently of the script.** For `u=(3/2)r0(t-1)/t²`, direct
differentiation gives `u_s=t·du/dt=(3/2)r0(2-t)/t²` and
`u_ss=t·d(u_s)/dt=(3/2)r0(t-4)/t²`, hence
`-3(u_ss+u_s)=-3·(3/2)r0·[(t-4)+(2-t)]/t²=-(9/2)r0·(-2)/t²=9r0/t²`,
matching the entry's claimed identity exactly.

**Independently re-executed all 10 deposited scripts from scratch**, in
an isolated scratch directory, with all required frozen dependencies
present and unmodified (including resolving the transitive dependency
chains `cone2778_comoving_clock → cone2684_screened_weyl →
cone2667_streaming_green` and `cone2781_fermi_sign → cone2724 →
cone2722_continuous_weyl → cone2717_refined_reference_tail`, neither of
which is a content defect — both are ordinary frozen-payload imports not
previously needed in this scratch tree):
- `cone2774_full_curvature.py`: 36 complex (72 real) SVT metric-jet
  trials gave max ADM-vs-direct Riemann error `2.929642751054232e-14`
  and max corrected-Weyl control error `7.944109290391274e-15`, matching
  the claimed `2.93e-14` and `7.95e-15` exactly under outward rounding.
- `cone2775_trace_source.py`: all SymPy exact assertions passed (scalar
  and vector momentum contractions, electric trace, spatial dual trace,
  scalar/vector/TT and homogeneous Ricci STF identities).
- `cone2776_mixed_modulus.py`: `trE=.601032`, `trE_s=19.591805`, `delta
  trH=6.210656`, `delta trH_s=78.265600`, mixed-`M`-norm upper
  `9.047161`, and the full radius table from `r=.002` down to `r=1e-8`
  all matched exactly, including the extra independently computed point
  `r=2e-7 → 4.2646814e-05` against the ledger's `.000042646814`.
- `cone2777_finite_linear_optics.py`: per-screen shear error
  `9.351273554132205e-05`, `B` Frobenius error `4.18037425e-05`,
  `S(1.06)>7.986134050165727e-05`, `S(1.085)<-4.5539651913224696e-05`,
  and the 36 Green-function controls (max bg/shear discrepancies
  `2.3592239273284576e-16`/`4.551914400963142e-14`) all matched exactly.
- `cone2778_comoving_clock.py`: manufactured-solution errors
  `[5.0790948266654645e-08, 1.269748238497126e-08,
  3.174036464215213e-09]` and the full `N=16,24,32,48` round-trip table
  matched exactly, independently reproducing the disclosed sign flip at
  `N=48` (`x-y=-5.00948767854e-09`, negative) exactly as flagged.
- `cone2779_clock_tail.py`: the full `J=7..255` tail-cap table matched
  exactly, including `J=23 → .003076831526` and `J=255 →
  .000015311218`.
- `cone2780_fermi_clock.py`: all SymPy exact coasting radial
  Milne-to-Fermi identities passed (`A-L³/3=0`, `C-L³=0`, `At/A-L=0`,
  `(At+Ct)/(A+C)-L/2=0`); 24 time-dependent supported/free mirror
  controls gave max fine-amplitude errors `[8.427574957337036e-11,
  3.3735374910248694e-10]` and max coarse errors
  `[1.0173034159857708e-10, 4.917931520354024e-09]`, matching the
  claimed `8.428e-11`/`3.374e-10` exactly.
- `cone2781_fermi_sign.py`: directed `‖B_s‖_F` upper bounds
  `.3987727579688418`/`.5386075817603901` matched the claimed
  `.398773`/`.538608` exactly under outward rounding, and the full
  directed `D_x-D_y` interval table at `t0=1.06,1.085` for both
  supported and free protocols matched exactly.
- `cone2782_clock_hinge.py`: the five-row `L`-sweep (`.001` down to
  `.00025`) reproduced the claimed `L=.0005` sign-certificate values
  (`5.4016e-5`, `-3.1398e-6`, `6.1616e-5`, `-1.7099e-5`) exactly under
  outward rounding, and independently confirmed the ledger's claim that
  the bound fails to certify both signs at `L=.00075,.001` ("paired sign
  certificate `False`") while succeeding at `L<=.0005`.
- `cone2783_weighted_clock.py`: the exact symbolic spatial second
  moments (`L²/10` supported, `11L²/40` free) were confirmed by SymPy,
  and all four rows of the entry's weighted-modulus table
  (`.00075`/`.0008` supported, `.0009`/`.001` free) matched the script's
  freshly computed values to every displayed digit, including the
  "inconclusive" row at `L=.0008` supported.

**No mathematical error found; no provenance issue found.** Two scope
limitations are disclosed by the author's own text, not audit findings:
(a) gate 2778/2779's held-comoving clock sign flips at the finest
sampled band and is explicitly left unresolved, not promoted; (b) gate
2780's text discloses an internal inverse-N ray-integration typo that
was corrected *before* the script was archived — the committed,
hash-verified script and its independently reproduced output are fully
correct, and this is the author's own "report own errors honestly"
practice, not a defect in the committed artifact. Both entries are
explicit about conditionality throughout: the `S`-sign certificates are
frozen-model first-order continuum enclosures, not finite-amplitude GR
or SI predictions; the equal-proper-distance protocol does not resolve
or identify with the earlier held-comoving sign; and no `G` or
dimensional calibration is claimed. Freshness re-check against
`origin/master` immediately before this commit: a new entry (`v15.2701`,
gates 2784–2793) landed during this verification and has been merged
fast-forward into the local tree but is **not** in scope for this
Round and will be audited separately. Next free ledger slot confirmed
as `v15.2702` before writing this entry.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

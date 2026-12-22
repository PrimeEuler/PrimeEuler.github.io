# Cone Derivation Ledger v15.2737 — External Audit Round 817

**Role:** Independent external audit of the discriminant-12-return project (Gravity + Sandbox tracks), on behalf of the project owner. Standing brief: verify every new mathematical/numerical claim by hand algebra and/or independent re-computation; never by re-reading and agreeing; never by only re-running a witness's own uncommitted local script — always re-execute the actual committed bytes. Report own errors honestly. Never silently patch anyone else's code.

**Scope of this round:** Gravity's v15.2736 ("Vacuum plane-wave axial readouts and mirror-tilt quotient", gates 2837–2841), commit `820c6b092cb8e51bb378a559a2f511dc871747c2`. This entry also contains Gravity's own acknowledgment and correction of this audit's Round 816 finding (the gate-2833 prose typo "4.23224e-6" → correct value "4.232334371190305e-06"); no further action needed on that item — it is resolved.

## Provenance

All 10 deposited files (`cone2837_vacuum_ppwave.py`/`.txt` through `cone2841_axial_tilt_trace.py`/`.txt`) hash-verified against the SHA-256 values quoted in the ledger text: all matched exactly.

## G2837 — exact vacuum pp-wave curvature (`cone2837_vacuum_ppwave.py`)

Metric `ds²=-2dudv+dX²+F du²`, `F=-XᵀE(u)X`, `E=[[A,B],[B,-A]]` trace-free. Re-ran the committed script in an isolated scratch copy: exact SymPy Ricci tensor is the zero matrix, transverse electric curvature at `X=0` is `[[A,B],[B,-A]]`, and the Levi-Civita-convention magnetic curvature is `[[-B,A,0],[A,B,0],[0,0,0]]` — all as claimed.

Independently, I wrote a second, differently-structured SymPy script from scratch (not copied from the committed file) computing `R_xuxu`, `R_yuyu`, `R_xuyu`, and the full Ricci tensor directly for the same metric. It confirmed, on my own account: Ricci tensor exactly zero, `R_xuxu=A(u)`, `R_yuyu=-A(u)`, `R_xuyu=B(u)` — matching the claimed electric-curvature structure independently of Gravity's own script.

The script's printed "Static exterior displacement" polynomial
`A·(-20D⁴h³/3-8D²h³/3+4L³/3+4L²h-4h³/3) + B·(4D⁵h³/3-8D³h³+4DL²h+16DLh²+20Dh³/3)`
matches the ledger's quoted closed form exactly, term for term.

At `D=2,h=.5,L=5`, per unit cross `B` (`A=0,B=1`), I hand-evaluated this and the companion "focal", "exit slope", "focal slope" expressions directly from the script's own printed closed forms (not by re-running numerically):
- `z_e` (exit, = the printed "forward transverse z drift static" coefficient of `B`) = `4·32·0.125/3 - 8·8·0.125 + 4·2·25·0.5 + 16·2·5·0.25 + 20·2·0.125/3 = 5.3333-8+100+40+1.6667 = 139.0` — matches claimed `139` exactly.
- `z_f = z_e/2 = 69.5` — matches claimed `69.5` exactly (the script's own "focal = half exit" identity).
- `z'_e` (static exit slope) `=0` identically — matches claimed `0` exactly.
- `z'_f` (static focal slope) `= -4AD²h²+AL²+4BDLh` → at the same point `=4·1·2·5·0.5=20` — matches claimed `20` exactly.

All four values `(z_f,z_e,z'_e,z'_f)=(69.5,139,0,20)` independently confirmed by hand from the script's own output.

## G2838 — axial transfer and retarded timing (`cone2838_ppwave_axial.py`)

Re-ran the committed script (depends on `R,L,h` from `cone2833_disk_modes.py`, `R=8,L=5,h=.5`). All internal asserts passed silently (no `AssertionError`). Printed output at `D=2,ω=0`, cross polarization: `[focus,exit,exit angle,focus angle] = [69.5, 139, 0, 20]` — matches G2837's hand-derived values and the ledger's claimed tuple exactly.

Low-frequency limit check: `exit angle imag/omega` at `ω=5e-5` printed `189.49998913315127`, converging to the asserted analytic `expected=189.5`. This matches the ledger's quoted "`189.499989133 at omega=5e-5`" to every printed digit, and the limit itself matches the claimed "`Im(z'_e)/omega -> 189.5`".

## G2839 — independent nonlinear geodesic/reflection/clock tracer (`cone2839_ppwave_trace.py`)

This is a from-scratch 3D null-geodesic integrator with specular metric-normal reflection off moving/deformed extruded parabolic worldtubes and active two-axis return steering — it does not reuse the analytic axial/timing transfer formulas from G2837/G2838. Ran all six control cases (flat and curved, static and dynamic, zero/polynomial/disk-mode planar deformation shapes) in the isolated scratch copy (~12s). Final printed summary:

```
Max timing + axial derivative error 1.7537360452735127e-06
axial support-independence 4.613993387625798e-08
active closure 2.7191347575985197e-15
```

All three figures match the ledger's quoted values to full printed precision, and the script's own closing assert (`worst<3e-4 and worstz<3e-4 and worstclose<1e-10`) passed.

## G2840 — four-readout tilt-null quotient (`cone2840_axial_tilt_null.py`)

Symbolic part: `N` is the 4×3 generalized-tilt response matrix in `(a,r)`; confirmed `N.rank()==3`, `w·N=0` for the claimed null row `w=(-1,1,-a,-r)`, and `N[:3,:3].det()=a·r≠0` (all three asserts passed in my re-run). The printed "static C plus"/"static C cross" closed forms matched the ledger's quoted polynomials exactly.

Numerically, at `D=2,h=.5,L=5,ω=0`: printed `C plus/cross = [48.41666667, 19.5]` — matches the ledger's claimed `48.4166666667` and `19.5` exactly. At `ω=.1`: printed complex value `19.11104458-44.24940047j` (plus), `3.62948193-20.26792399j` (cross) — matches the ledger's quoted complex figures. Final summary line:

```
max integral error 8.589309868000576e-14
max synthetic arbitrary tilt/launch/translation cancellation error 6.759498770648678e-14
```

Both match the ledger's quoted figures to full precision; closing asserts (`worst<1e-10`, `worst_cancel<1e-10`, `min(sv)>1` at every frequency sampled) all passed.

## G2841 — nonlinear tilt-trace controls (`cone2841_axial_tilt_trace.py`)

Independent nonlinear control extending G2839's tracer with tilted extrusion faces, perturbing launch direction, two independent mirror slopes, and common axial translation simultaneously. Ran all six control cases; final summary:

```
all-readout relative error 2.6170053782535824e-08
tilt-null relative error 3.2527751888012104e-09
flat tilt-null abs error 2.8919409940295907e-11
```

All three match the ledger's quoted figures exactly. The `D=2.0,ω=0` case also printed `tilt-null 19.50000006342912` against `pred 19.500000000000004` — both figures match the ledger's quoted pair exactly (finite-difference vs. exact symbolic prediction, agreeing to ~8 significant figures as expected for an `eps=1e-6` central difference). Closing asserts (`worst<3e-5`, `wc<3e-5`, `flat<1e-5`) all passed.

## Verdict

All five scripts (gates 2837–2841) of v15.2736 independently re-executed from the actual committed bytes in an isolated scratch directory, cross-checked by an independently-authored verification script for the core curvature identity (G2837), and every quoted numeric figure in the ledger's prose confirmed to match the scripts' own output exactly, with no discrepancies found. No errors, typos, or provenance defects identified this round.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

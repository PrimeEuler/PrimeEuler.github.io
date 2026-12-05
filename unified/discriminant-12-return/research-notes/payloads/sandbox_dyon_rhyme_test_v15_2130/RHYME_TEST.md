# Rhyme test — does the source pair fix the orbit's eccentricity split?

Sandbox record, 2026-10-22, Jeremy's line ("might as well test the rhyme").
Producer: `rhyme_test.py` (scipy, ~40 s). **Verdict: the rhyme fails — and
it fails by an exact cancellation, which is the informative part.**

## The claim under test

Gemini's review of the v14.731 note asserted the source pair (M, N) of a
Taub–NUT source determines the orbit eccentricity,
1 − e² = M²/(M² + N²), identifying the orbit's (L, A) split of v14.696 with
the source's charge split. Tested in the MIC system — the flat system whose
angular sector is Taub–NUT's (`tn_sector.py`), with the Zwanziger term,
i.e. the system `mic_sep.py` separates and the note is about:

  H = |v|²/2 − κ/r + s²/(2r²),  B = s·n̂/r²,  J = r×v − s·n̂ conserved.

Seven bound orbits integrated at FIXED source (κ = 1, s = 0.8) across an
(E, J) grid (tilt of J varied independently). E and J conserved to ~1e-10
over 36–124 radial turning points per orbit. Ground truth:
e = (r_max − r_min)/(r_max + r_min) from the integrated turning points.

## Results

- **Gemini literal — FALSE.** At the fixed source, e runs 0.0033 → 0.5104
  across orbits. Eccentricity is state data (E, J); no function of the
  source pair alone can fix it.
- **e² = 1 + 2EJ²/κ² — EXACT** (max deviation 1.2e-10, integrator floor).
  The eccentricity sees the **total** Casimir J².
- **e² = 1 + 2E(J² − s²)/κ² — fails** (max deviation 0.65). The orbital
  leg alone is NOT what the radial motion sees.
- **Pure share 1 − e² = (J² − s²)/J² — fails** (max deviation 0.47). The
  cone's angular share is not the eccentricity, even at state level.
- Tilt control: at fixed (E, J²), tilting J (cone angle) changes nothing
  in e — as it must if e is a radial quantity.

## Why: the Zwanziger refund

The radial HJ reads p_r² = 2E + 2κ/r − C/r² with C = β + s², where
β = J² − s² is the θ-separation constant (the orbital leg) and the +s² is
the Zwanziger term. They cancel: C = J² exactly. The same s² that puts the
monopole in the offset slot of the spectrum and seats is refunded into the
radial potential, so the eccentricity — a radial observable — is blind to
the (orbital, pair) split. The split is real in the angular/spectral
sector (v14.731 §§3, 5) and exactly invisible in the eccentricity.

Scope: classical MIC with the Zwanziger term. The quantum offset law
(Λ + ½ = √((j+½)² − s²), cited in the note from McIntosh–Cisneros) is a
statement about the radial operator, not about classical turning points,
and is untouched. Gemini's identification remains what it was — a
category error (source charges vs orbit legs) — now with a computation
behind the assessment: the two splits are related by a cancellation,
not an identity. Nothing here enters the ledger without Jeremy's line.

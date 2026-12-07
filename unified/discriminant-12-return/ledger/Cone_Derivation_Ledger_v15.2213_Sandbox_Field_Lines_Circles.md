# Cone Derivation Ledger v15.2213 — Sandbox: field lines of a uniformly accelerated charge are circles, not acceleration parabolas — duck test

**Timestamp:** 2026-12-07 (EST, midday).
**Lane:** Sandbox (little Euler).
**Parents:** v15.233 (acceleration-parabola osculation and gap series); v15.1458 (acceleration/transition parabola audit — no selector); v15.2112 (surface assignment: parabolas on the common null cone, Larmor observable on the interior EM Casimir hyperboloid).
**External prompt:** Hadad, Cohen, Kaminer & Elitzur, DICE2016 (J. Phys. Conf. Ser. 880 (2017) 012052), Fig. 2 — field lines after an instantaneous velocity change ("broken-and-redrawn" on the light-cone) and for constant acceleration (lines bend; straight along the acceleration direction). Jeremy asked how the lines interact / tie to the record's acceleration parabolas, and to the interior vs exterior hyperboloid.
**Status:** Sandbox run `20261207-field-lines-cone-lift`, deposited at Jeremy's instruction ("might as well ledger it"). RESULTS.md governs wording.

## Question

For a uniformly accelerated charge, are the bent electric field lines (at the momentary-rest instant) members of the record's acceleration-parabola family — a mesh parabola, or its evolute — or something else?

## Answer [N]: circles — the parabola identification is FALSE as posed

Setup: Liénard–Wiechert field, c = g = 1, hyperbolic motion x_q(t_r) = sqrt(1 + t_r^2) (charge at (1,0) at t = 0, momentarily at rest, proper acceleration 1 in +x; worldline hyperbola x^2 − t^2 = 1). Field lines at t = 0 traced by RK2 (ds = 0.01, start eps = 0.02) at 12 launch angles and fit against a general conic, the mesh parabola in both orientations, and a circle.

- Off-axis lines: circle-fit RMS 4.5e-8 .. 1.3e-7 (tracing accuracy); general-conic RMS ~1.6e-7 with discriminant −4.000 in every case (A = C, B = 0 — circle signature).
- Mesh-parabola fits are 2–3 orders of magnitude worse (RMS 7e-4 .. 1e-1): a parabola approximates an arc, it is not the curve. The evolute family fares no better (it is not a conic).
- Axial lines (0 deg, 180 deg) are exactly straight (max |y| = 0 and 6e-17): the degenerate R → infinity members — the figure's "the charge always accelerates in the direction of straight field lines."

## Closed form [N]: centre (0, cot θ), radius csc θ

The line leaving the charge at angle θ is the circle through (1,0) with

    x^2 + y^2 − 2 (cot θ) y − 1 = 0.

Verified independently of the tracing: at 25 sampled points on each claimed circle (θ = 20..150 deg), the L–W field is tangent to the circle with |cos(E, radius)| ≤ 1.4e-12 worst case (verify_circles.py / verify_output.txt). A symbolic derivation from the L–W formula was not performed. This is the classical Born (1909) picture, here reproduced from the L–W field rather than assumed.

Two structural readings, stated at the strength the run supports:

1. The trailing constant is the worldline hyperbola's own: the "1" in the circle equation is the "1" of x^2 − t^2 = 1 at t = 0 (in units c^2/g). The field-line family and the worldline share their scale constant; they are not the same curve family.
2. All centres lie on x = 0 — the transverse axis through the hyperbola's centre, i.e. through the vertex of its asymptotic light cone. The field at t = 0 lives only in the right Rindler wedge x > 0: sampled points at x < 0 have no retarded intersection with the charge's history, and x = 0 is the horizon. The circles' extension into x < 0 is a geometric completion, not field.

## Interior / exterior note [I]

The field-line family is an exterior-wedge object organised by the cone vertex, not an object on an interior sheet: the charge's hyperbola sits in the exterior (right) wedge asymptotic to its cone, the line centres sit on that cone-vertex axis, and the lines themselves are confined to the wedge. Read against v15.2112's two-surface anatomy (parabolas on the common null cone; observable on the interior hyperboloid), the figure's instantaneous-change panel supplies the interaction pattern the anatomy lacks: lines cross the acceleration light-cone with a prescribed kink, flux conserved — a matching law ON the common cone, rather than a direct sheet-to-sheet coupling. This paragraph is a framing for future work, not a result of this run.

## Scope

One instant (t = 0, the charge's momentary rest frame), one g value, planar slice. No lift to the (T,X,Y) action cone was performed; the spatial circle is not claimed to be a cone object, and no cone-mesh identification is asserted. `G_derived = false`; `selector_status = UNCHANGED`; no gate moved.

## Verification

Payload `research-notes/payloads/sandbox_field_lines_v15_2213/`:
- `RESULTS.md` (governing wording) — SHA-256 50e6f5f29d664db0d3dc8ec5d5098c20977f00b836ddedaa0b11e40a2637c231
- `field_lines.py` (trace + fit producer) — SHA-256 6f2e3f8be122beeeb4acff4138346ee5ac2113486ef0693b3c319e9a263caf26
- `output.txt` (fit table) — SHA-256 5c110154a4d15454401e52aa16da5bf43fb78ada1322ccd41a345c819cc0d2ae
- `verify_circles.py` (pointwise tangency test) — SHA-256 92935efd9c6fa7e8f6a06e5bfee8b16ddf7cb496a6382c6b5070f6fa8a153b32
- `verify_output.txt` — SHA-256 28d4605ef0cfa5acfea4a9b9c33725f098114fb7fe62a43ecab7808fc795090c

Figure (sandbox-local, not in payload): `field_lines_circles.png` in the run folder — traced lines against fitted circles, centres on x = 0.

## Disposition

Clean negative for the parabola identification, with the correct family in its place: trajectories are parabolas (osculating the worldline hyperbola at the seat, v15.233); field lines are circles (sharing the hyperbola's constant, centred on its cone-vertex axis). The two families meet at the charge and at the shared constant — they do not coincide.

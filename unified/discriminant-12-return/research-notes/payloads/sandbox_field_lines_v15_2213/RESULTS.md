# Field-line cone-lift duck test — 2026-12-07

Question (Jeremy): how do the electric field lines of an accelerated charge
(ResearchGate fig: instantaneous velocity change vs constant acceleration)
interact / tie in with our acceleration parabolas? And interior vs exterior
hyperboloid?

## Setup
- Lienard-Wiechert E field, c = g = 1, hyperbolic motion
  x_q(tr) = sqrt(1 + tr^2): at t = 0 the charge is at (1,0), momentarily
  at rest, proper acceleration 1 in +x. Worldline hyperbola x^2 - t^2 = 1.
- Field lines at t = 0 traced by RK2 (ds = 0.01, start eps = 0.02 from the
  charge) at 12 launch angles; each traced arc fit against: general conic,
  mesh parabola x = a y^2 + b y + c, parabola y = a x^2 + b x + c, circle.

## Verdict: CIRCLES, not parabolas — FALSE as posed for the parabola family
- Off-axis lines (30..330 deg excl. 0/180): circle-fit RMS 4.5e-8 .. 1.3e-7
  (at tracing accuracy); general-conic RMS ~1.6e-7 with discriminant
  -4.000 in every case (circle/ellipse signature, A = C, B = 0).
- Mesh-parabola fits are 2-3 orders worse: RMS 7e-4 .. 1e-1 depending on
  line/orientation — a parabola can approximate an arc, it is not the curve.
- Axial lines (0 and 180 deg) are exactly straight (max |y| = 0 and
  6e-17): the degenerate R -> infinity members, matching the figure's
  "charge accelerates in the direction of straight field lines."
- So the bent field line is NOT a mesh parabola and NOT its evolute.
  (This is the classical Born 1909 picture, here reproduced numerically
  from the L-W field rather than assumed.)

## Closed form — verified pointwise (verify_circles.py)
Fitted centres lie on x = 0 (90deg: (0, 0.011) R = 1.000; 60deg:
(0, 0.590) R = 1.161; 30deg: (0, 1.753) R = 2.018 — offsets are the
eps = 0.02 trace start). Claimed exact form: centre (0, cot theta),
radius csc theta, i.e. the circle through the charge (1,0) with
  x^2 + y^2 - 2 (cot theta) y - 1 = 0.
Direct test independent of the tracing: at 25 sampled points on each
claimed circle (theta = 20..150deg), the L-W field is tangent to the
circle, |cos(E, radius)| <= 1.4e-12 worst case (verify_output.txt).
So the closed form is verified numerically to root-solve accuracy;
a symbolic derivation from the L-W formula was not performed.
The "1" is the worldline hyperbola's own constant: x^2 - t^2 = 1 at t = 0.
Centres live on the transverse axis through the hyperbola's centre —
the vertex point of its asymptotic light cone.
Domain: the verification samples x > 0.05. Points at x < 0 at t = 0 have
no retarded intersection with the charge's history (the scan finds no
root): the field at t = 0 lives in the right Rindler wedge x > 0, and
x = 0 is its horizon. The circles' extension into x < 0 is a geometric
completion, not field.

## Interior / exterior reading
- The field-line family is an EXTERIOR-side object with its organising
  centres on the cone vertex's transverse axis: the circles are centred
  off the charge, on the axis of the asymptotic cone, not on any interior
  sheet. The charge's hyperbola itself sits in the exterior (right
  Rindler) wedge, asymptotic to the cone.
- This gives a concrete candidate for the missing interior/exterior
  interaction: not sheet-to-sheet coupling, but a matching/kink law ON
  the common cone (fig (a): lines cross the acceleration light-cone with
  a prescribed break, flux conserved). Here at t = 0 the analogue is
  that one circle family, parametrised by the single label cot theta,
  is organised by the cone vertex.
- Scope: numeric at one instant (t = 0, momentary rest frame of the
  charge), one g value; closed form verified pointwise to 1.4e-12 but
  not derived symbolically; no lift to the (T,X,Y) action cone
  performed — the spatial circle is not claimed to be a cone object.
  No G, no selector.

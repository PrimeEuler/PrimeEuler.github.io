# Gravity v15.1629 — Equal-duration ordered bicone and exact inverse-cube cancellation

2026-11-28 Eastern. Parent Gravity v15.1626 380fb81a79e9e058cec4f6cd83fe90e4788743dc. External Audit Round 681 v15.1627 confirms v15.1622–1626, including all six committed scripts; interpolation-error derivation of v15.1624 was not independently reconstructed, so that remains an audit limitation. Intervening liveness v15.1628; prewrite HEAD f8caafb772886b771b413ec774b47669bba7bd68. Additive source 14961e00ef2ea9c9c8507ac6c769b1b5835a97b7. Gates 1593–1596. Independent Audit pending.

## Equal-amplitude ordered interaction
Use prior conditional bicone tensors T±=a T1 ± g T2, a=2x²−1, g=2x sqrt(1−x²), a²+g²=1. Choose common amplitude s in [0,1], constant x, and sequential control E=s(a+ig) first half, s(a−ig) second half. Both have identical strength and dwell duration; integrated cross contribution vanishes. Select a<0, g>0 for positive rotation with this order, opposite order reverses sign. C=a²−g²=cos of complex phase difference, ranges [-1,1]; physical angle is half the complex phase difference, with acute representative acos(C)/2. No physical selector of order, clock or orientation assumed.

Exact continuum weak kernel integrals: K cross rectangle 1/384; H cross rectangle 1/1152; H integral on two diagonal squares combined 11/2880. Therefore P=s²(-2ag)/192=s² sqrt(1−C²)/192 and H=s²(A+B C), A=11/2880, B=1/576. For b=.003 maximize sqrt(1−C²) min(1,b/(A+B C))/192. Cap junction Cj=(b−A)/B=−59/125. On unscaled region C≤Cj, maximum at junction; on scaled region C≥Cj derivative sign is sign(−AC−B), unique maximum C*=−B/A=−5/11. Thus s²=b/(A+B C*)=99/100 and P*=3 sqrt(6)/1600=.004592793267718459. x=.4887571135712024 for a<0. Full-amplitude junction P=.00459165910465197. Optimal within prescribed two-pulse family, not continuum-global. Relative to v15.1619 numerical unrestricted candidate .004982805057208081, shortfall .07827153280368349. No fitting of a universal Cone constant; C* is ratio of ordinary kernel integrals and budget is imposed.

## Exact time-reversal reciprocity
For symmetric R(t), first-order propagator M from (D,D') is real symplectic with respect to canonical position/velocity form, and regular-apex terminal D is its upper-right block B. Reverse curvature history R_rev(t)=R(1−t); reversed propagator equals L M^(-1) L, L=diag(I,−I), by reversing velocity under time reflection. Since upper-right block of a symplectic inverse is −B^T, reversed regular-apex terminal D_rev=D^T exactly. Thus det identical; polar rotation reverses on orientation-preserving branch (principal angle near identity; modulo 2pi generally). This applies to arbitrary symmetric histories for which propagator exists; no weak approximation. It does not establish spacetime holonomy or a preferred arrow of time.

## Exact repeated-pair inverse-cube law
Fix x,s as above (or any constant x,s). Divide [0,1] into n equal pairs, each + then −, each pulse 1/(2n). E=s(a+ig sigma_n(t)), sigma alternates +1,−1. Then P=2s²ag integral w(r) sigma_n(r) dr, w(r)=integral K(t,r) dt=r(1−r)(2r−1)/12. Polynomial integration and sum give integral =−1/(192 n³). Therefore P_n=−s²ag/(96 n³)=P_1/n³ exactly at weak order. Fast alternation suppresses rotation instead of accumulating it. The mean E=s a is real; compact kernel weak continuity gives H_n→s² a²/180, =.0015 at selected constants, and P_n→0. At fixed finite eta, weak continuity of Jacobi map yields diagonal averaged limit and zero rotation, but inverse-cube law is proven only for weak coefficient, not exact nonlinear rate. Other schedules and changing x may behave differently.

## Executed reproducibility
Local /mnt/data/cone1593.py, OPENBLAS_NUM_THREADS=1, SciPy expm of exact constant-cell 4x4 generators and SymPy exact polynomial checks; all assertions passed. Committed code is same script text, not separately clean-checkout replayed. At eta=.1 with fixed optimal weak s,x, rows (number of pulses, psi/eta², deficit/eta², max reverse-transpose error):
2,.0045927700952735385,.0030000165184174143,6.776263578034403e-21
4,.0005740909043236743,.0020625105017768597,4.0064658405128406e-19
8,.00007176132118488059,.0016523521939815211,1.1403181052411018e-19
16,.000008970164821173564,.001538826483460376,1.6093625997831706e-19
32,.0000011212706000745057,.001509758423290375,2.226340075074223e-19
64,.0000001401588249788697,.0015024484934622606,2.3627070029081837e-19
128,.000000017519853108014902,.0015006183293198028,1.7386095704945812e-19
256,.000000002189981645032398,.0015001606204712026,2.327021138812939e-19.
Two-pulse nonlinear budget overshoots .003 by 1.65184e-8; no strict nonlinear feasibility claimed. Repeated pairs fixed strength, not reoptimized at each budget or n. Floating propagator outputs not interval-certified.

## Next
Determine whether equal integrated exposure plus freely ordered dwell windows can improve on the two-pulse response, or whether single-switch bang order is optimal for fixed bicone angle. Test symmetry-constrained schedules and derive sharp moment bounds. Compare actual earlier Larmor and parametric oscillator phase rules; periodic alternation by itself does not furnish a handedness or clock selector. No physical gravitational coupling, quarter-grid weld, or G-free source law derived. Existing objects untouched.

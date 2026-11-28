# Gravity v15.1619 — Switching trace alternatives and released phase matching

2026-11-28 Eastern. Parent Gravity v15.1595; Audit Round 679 v15.1596 confirmed v15.1593–1595 with one intermediate sign derivation not independently resolved. Intervening liveness entries through v15.1618. Prewrite HEAD 5e0e7d9909402669a7318bbd5e922df59acf0ae5; initial attempted version 1618 abandoned when HEAD moved. Additive source dfb0d0acc0ad3c958d1b2cbdcc0cdc5d0640611f. Gates 1566–1568, independent audit pending.

## Trace alignment and sign clarification
At a saturated/free switch c, assume one-sided essential traces e_out (unit modulus) and e_in (modulus rho strictly between 0 and 1), lambda>0. F(c)=F'(c)=0 and F''(c_out)=lambda p(c)(e_out-e_in) by v15.1594. Integrating twice gives F(t)/(t-c)^2 -> lambda p(c)(e_out-e_in)/2 on outer side. This limit nonzero since rho<1. F=mu E, mu>=0, hence limit is a strictly positive real multiple of e_out. Therefore e_in/e_out is real: +rho or -rho. Both are locally compatible with positivity of leading coefficient. Phase alignment or antipodal jump only, not proof of which occurs, nor existence of traces or switches.

For Audit 679's open sign step: with Q=-iK, K'''E=E, H'''E=(4t-2)E-p E', F'''=-i E-lambda[(4t-2)E-p E']. Setting F'''=0 yields lambda p E'=[lambda(4t-2)+i]E. Sign follows from Q=-iK, not +iK.

On analytical free arc F'''=0, so F polynomial degree <=2. Reflection conjugation of E and real symmetric H / reflection-odd real antisymmetric K gives F(1-t)=conj F(t). Thus F=q0+i q1(t-.5)+q2(t-.5)^2, qj real. Three real equations Re F(.5)=Re F(c)=Im F(c)=0 suffice for c<.5. No arbitrary matching phase needed; must still enforce outer stationarity and budget. 

## Executed collocation with phase matching removed
Local /mnt/data/cone1566.py, OPENBLAS_NUM_THREADS=1, adapted v15.1595 by replacing phase matching residual with redundant 1e4 Im F((c+.5)/2), for overdetermined least squares with original free polynomial constraints. Retained reflection symmetry, analytic free arc, bounds c .37-.44, A .5-.8, lambda 1.1-1.6, phase [-3,0], and prior N32 seed. Local version uses cone1559 dependency, committed equivalent uses repository dependency. Actual local script and output available. No independently initialized antipodal branch; bounds/seed favor aligned solution. 
n,c,A,lambda,P,H,max scaled residual,min sampled multiplier,max sampled free field,max sampled outer imaginary residual:
12,.4086419494641708,.6254515173099178,1.3431816326021708,.004982805006364076,.003,7.103692634125025e-12,8.962231644498155e-9,3.154509509028276e-15,3.023893276913939e-7
24,.40864841122694484,.6254477536692921,1.343187293444048,.004982805055597447,.003,7.077671781985373e-12,8.95754358647673e-9,3.1532380054447064e-15,3.8941753306730836e-8
48,.4086491640458123,.6254474729254145,1.3431877000000116,.004982805057208081,.003,7.068998164605489e-12,8.95591978428154e-9,3.154148697624958e-15,4.956094081298025e-9.
Phase mismatch (outer minus inner complex radians) -.02535431753465195/-.012741718337480223/-.006389215863614628; tends toward zero with doubling n, not proof of phase continuity. Extrapolated edge amplitude .6694015997088226/.6693910308133308/.6693899683559746. Sampled dual min eigenvalues 1.9536912038696386e-6/1.1529039472775585e-6/3.464609523098335e-7. Sampled upper values .004982805006363901/.0049828050555972715/.004982805057207907 slightly below split candidate P, roundoff/quadrature, not rigorous bounds or certificate. Exact polynomial property is analytic; numerical quadrature is not exact for nonpolynomial E. No global optimality, uniqueness, full nonlinear switch theorem or physical quarter-grid identification.

## Next
Seek continuum dual enclosure, test antipodal branch with broad phase bounds, budget variation and independent derivation of switch location. Existing objects untouched.

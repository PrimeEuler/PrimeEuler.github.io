# Gravity v15.1623 — Critical midpoint collapse of the free arc

Date 2026-11-28 Eastern. Parent Gravity v15.1622 bdfdbf28accc7bdada6c13383c4a6da276782b5f, prewrite HEAD same. No newer audit observed. Additive source 12b488439265d0b4353e02b678b7097744679331. Gates 1574–1577. Independent Audit pending.

## Three-arc continuation
Local cone1574.py imports cone1570.py; n=12, budget step .00005 near critical, same symmetry, bounds and released phase matching as v15.1622. Executed results (budget,c,A,lambda,P,free-side amplitude):
.0035,.46373257745306706,.7352576504878365,1.2571157467467844,.00563347035838976,.7430559680261231
.00355,.4709298319942002,.7482795436955877,1.247378073320235,.005696084334426171,.7533641269564072
.0036,.47873516472395294,.7619591120588285,1.2372312805520103,.005758201562888537,.7647230306986992
.00365,.48733396554813246,.7764559573684203,1.2265619326107844,.005819798923724685,.7774534422891143
.0037,.4970186535186333,.792007748090505,1.2152003876168482,.005880846355800112,.7920640687175152.
Positive sampled multipliers and Nystrom min eigenvalues throughout, scaled residual <=1.735e-14. At .0037 outer imaginary residual 8.1222e-9. At .00375 c hits .499, residual .0136977, H=.0037496693575, dual min eigenvalue -2.1119e-6; rejected. Approximate solutions only, not exact feasibility/continuum dual certification. Free arc narrows without amplitude matching.

## Saturated branch
Local cone1575.py solves exact-cell phase stationarity and budget by root with symmetry and unit amplitude; initial independent continuation fails or reaches wrong-sign lambda branch at finer grids. Preserve failures. Followup cone1576.py uses successful N64 b=.0038 branch, interpolates phase to higher N, solves at .0038 then decreases budget. N128/N256 minimum amplitude multipliers respectively:
b=.003710: -2.2699962297927873e-7/-1.2482685742519897e-7;
.003715:9.133310373861275e-8/3.385124754417483e-8;
.003720:4.141144519236853e-7/1.9519619365980418e-7;
.003750:1.4023874864454066e-6/3.5531470470924545e-7;
.003800:1.4318806592542495e-6/3.6252991685918037e-7.
Successful branch at .003715 and above has PSD dual to floating accuracy, at .003710 negative mu and eigenvalue. This brackets admissibility change of tracked finite-cell branch, not continuum critical budget theorem.

## Critical midpoint collocation
Under reflection conjugation with saturated E=e^(i alpha) on left half and midpoint E=1 gauge, F(.5)=-1/2 integral_0^.5 r(.5-r) sin(alpha) dr -lambda/4 integral_0^.5 r² cos(alpha) dr. Thus F(.5)=0 implies lambda=-2 integral r(.5-r)sin(alpha)/integral r²cos(alpha), if denominator nonzero. Necessary condition for proposed collapse under convergence to this branch, not proven sufficient. Solve outer phase stationarity and midpoint equation, rather than budget. Local cone1577.py: cubic spline on n intervals per half, endpoints phases -pi/2 and 0 imposed, 8-node Gaussian quadrature split at evaluation points, root, seed from .0037 three-arc branch. Outputs (n,b,P,lambda,A_lim,outer endpoint spline complex-phase derivative,free-law complex-phase derivative):
12,.0037140658968011077,.00589791573967394,1.2118456079854851,.7966203827475002,8.372204784761207,3.300750502903923
24,.0037140665042844543,.005897916475923991,1.211845433631522,.7966171004019705,8.364518706122553,3.3007509777985877
48,.0037140664621668263,.005897916424888275,1.211845499042011,.7966195319005401,8.395293834421608,3.3007507996374805
96,.003714066459975382,.005897916422232686,1.2118455023811214,.7966200503982488,8.42084326702136,3.3007507905426157.
All root success, max scaled residual <=6.838e-13, positive sampled mu and dual eigenvalues (n96 min mu 3.2946329354124296e-10, min dual 7.003140331536782e-9). Numerical quadrature and sampled operator, not interval or continuum certificate; last digits not certified. Outer spline phase derivative not settled under refinement.

## Limiting interior amplitude
At midpoint, G=F''-lambda p E. Regular second kernel derivative integrals give G(.5)=2 integral_0^.5 [r sin(alpha)-lambda r² cos(alpha)] dr (the local delta term in H'' is -p E and cancels in G). If a sequence of free arcs collapses with aligned phase and convergent G, then interior trace A_lim=-4 G(.5)/lambda, i.e. 8/lambda integral [lambda r² cos(alpha)-r sin(alpha)]. Evaluated in critical solve above; A_lim~.79662, so conditional limiting amplitude jump ~20.338%. Saturated-side F''(.5)=lambda(1-A_lim)/4>0 for these candidates. No rigorous branch convergence, trace or bifurcation proof; pointwise amplitude at a single midpoint has no effect on optical integrals. No physical phase transition asserted.

## Equivalence principle comparator (user observation)
Constant proper acceleration in Minkowski spacetime gives X=(c_light²/a)(cosh u-1), T=(c_light/a)sinh u, u=a tau/c_light. Local X=a T²/2+O(T^4). Formal normalized free-arc coordinate x=tanh u reproduces p=sech²(u)/4 and theta=u/lambda, but x is affine optical time recentered, not established physical beta. Uniform acceleration / Rindler frame alone has zero curvature; parallel-transported vacuum screen has D=tI and zero curvature-induced rotation and deficit. Any Cone weld must distinguish frame acceleration from genuine optical tidal curvature. This comparator is not a new derivation of gravity, nor a claim of equivalence of the two parabolas.

## Reproducibility and scope
Local scripts cone1574.py, cone1575.py, cone1576.py, cone1577.py and matching outputs executed separately; committed source consolidates them, changes dependency names, not separately replayed as a unit. Reflection symmetry, tracked aligned branch, spline/quadrature and seed restrictions retained. No proof of continuum PSD, critical uniqueness, topology, nonlinear critical budget or physical quarter-grid identification. Next derive rigorous continuum dual enclosure and branch stability, examine critical phase derivative, then physical tidal comparator with actual curvature. Existing certified objects untouched.

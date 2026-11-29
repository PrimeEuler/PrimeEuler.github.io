# Gravity v15.1654 — Finite-rate Larmor ramps and cubic achievable-gap theorem

Date 2026-11-29 Eastern. Parent v15.1653 d1c2585fc2d093d29d43a0857cce11889f73b314; prewrite HEAD same. Additive source b1491d4155dbc963667beac6f8ba81108bd6dada. Gates 1611–1614. Independent Audit pending.

## Finite-rate obstruction
Under conditional readout sigma=cos(phi), locally integrable phase frequency cannot produce the jump of v15.1652. For |phi'|<=M, transition between specified phase endpoints 0 and acos(sigma(c+)) requires duration >=acos(sigma(c+))/M (~1.37253/M in normalized time). This is not a universal lower bound on the duration of every approximation, since it may use different endpoints. All finite-M controls have sigma Lipschitz constant <=M. In fact, the larger class of all sigma with that Lipschitz bound, |sigma|<=1 and mean zero is compact in uniform norm by Arzela-Ascoli. Together with compact angle/common-amplitude parameters and continuous budget/objective, it has a maximum. The unique optimal effective variables of v15.1652 cannot belong to this class (saturated outer arcs and discontinuous nonzero differential jump); thus every fixed finite M has strictly positive gap from relaxed optimum. This proof is conditional on predecessor theorem, not a numerical estimate of gap.

## Numerical hybrid ramps
Retain center phase slope omega=4k, prior c,k; on left half phi=0 until l=d-[pi/2+omega(d-.5)]/M, phi=M(t-l) until d, then pi/2+omega(t-.5); right phi(t)=pi-phi(1-t). M>=4 in tests, choose d in [(pi/2-omega/2)/(M-omega),.5], ensures l>=0. All phase paths continuous, monotone and rate bounded by M. Retune angle/common amplitude using exact fixed-profile candidate formula of v15.1650; all selected s²=1. Optimize d by bounded scalar search plus endpoints, no global-in-d proof. Executed /mnt/data/cone1611.py (OPENBLAS_NUM_THREADS=1), solve_ivp rtol2e-12 atol2e-14 split at all boundaries. Rows M,d,l,P,z,relative gap:
4,.5,.10730091830127586,.0041138895841016975,.43680185134012356,.12182452128712662
8,.5,.30365045915063793,.0046624441375867605,.34213580665788557,.004726785006472167
16,.4667101304582789,.37404569567704715,.0046837733061109435,.3195553467951709,.0001737331084198379
32,.4454117166188745,.40084221879646115,.004684484504633927,.3195606945909119,2.191641752125051e-5
64,.43641072528904135,.4144984506773284,.0046845746114744366,.3195614324442284,2.6816723530664888e-6
128,.43225483006113513,.421384681292933,.004684585670458021,.3195621652389143,3.2095556545819193e-7
256,.43025713700653767,.4248427294938358,.004684586981533031,.31956243334099277,4.1085651436567616e-8
512,.4292777266580336,.4265755890823136,.004684587126386348,.31956251408380776,1.0164395880529753e-8.
Approximate cubic decrease over moderate M; hybrid has an interior approximation error even as M→infinity, so do not claim asymptotic cubic for this particular family.

## Exact free-phase moment-balanced ramp (1613–1614)
Use the exact relaxed optimum sigma* from v15.1652, with exact c,k,z*. On left free arc set phi*=acos(sigma*), smooth bounded derivative on [c,.5]. For sufficiently large M, choose d>=c, l=d-phi*(d)/M<=c, and replace sigma on [l,d] by cos(M(t-l)), leaving all other points unchanged; reflect antisymmetrically. There exists d in [c,dmax], where dmax solves dmax-phi*(dmax)/M=c (unique locally since M>sup phi*'), such that integral_l^d (sigma_M-sigma*)=0. At d=c ramp lies before switch, replacement decreases integral strictly; at d=dmax ramp lies after switch, ramp phase starts at 0 and stays below phi* up to d because M>sup phi*', replacement increases integral strictly. Continuous dependence and IVT give zero. Both changed intervals length O(1/M), disjoint, each zero mean. Phase continuous, Lipschitz <=M, total mean zero. Let delta=sigma_M-sigma*. Then ||delta||_1=O(M^-1). Since H kernel globally Lipschitz in each coordinate, Hsigma* is Lipschitz; local mean cancellation yields <Hsigma*,delta>=O(M^-2), and similarly <v,delta>=O(M^-2). For quadratic <delta,Hdelta>, subtract kernel at one coordinate's interval center, use zero mean on that interval, then bound by Lipschitz constant times O(M^-1)||delta||_1²=O(M^-3). Consequently h_M-h*=O(M^-2). Retune z_M=(b-h_M)/(h0-h_M), h0=1/180; z_M-z*=O(M^-2), s²=1, exactly budget-feasible for sufficiently large M.

Gap identity: q(z)=sqrt(z(1-z)), u*=q* sigma*, u'=q(z')sigma', lambda=z*/(q*k), m=2|v-Hsigma*/k| as v15.1652, e=sign(sigma*) on m support. For equal-budget competitor with interior z', the exact perspective expansion gives
P*-P' = integral m [q(z')-e u'] + (integral m)[q*+q'(z*)(z'-z*)-q(z')] + lambda/z' <u'-(z'/z*)u*, H[u'-(z'/z*)u*]>.
Indeed expand B(z',u')=B*+grad B*·difference+<u'-(z'/z*)u*,H[...]>/z'; stationarity gives P derivative minus lambda B derivative = (m e, -q'(z*) integral m) in (u,z) coordinates. All terms nonnegative. For moment-balanced ramp, first term is supported on changed outer neighborhoods where m=O((t-c)^2) or reflected, by exact outer gap factorization v15.1650. Bounded integrand and length O(1/M) yield O(M^-3). Second term O((z'-z*)²)=O(M^-4) by q smooth near interior z*. Third: u'-(z'/z*)u*=q(z')delta+O(M^-2)sigma*, quadratic term O(M^-3)+O(M^-4)+cross O(M^-4) using <Hsigma*,delta>=O(M^-2). Thus 0<P*-P_M^best<=C M^-3 for sufficiently large M in conditional finite-rate relaxed population model (or use supremum if not specifying phase endpoints); strict gap from Lipschitz compactness above. This is an achievable upper bound on gap, not a matching lower bound, not exact asymptotic coefficient or proof of optimal ramp. Distinct from previous inverse-cube suppression of rotation by repeated identical pairs.

Executed /mnt/data/cone1613.py: brentq moment balance, quadrature epsabs1e-14, split solve_ivp rtol3e-13 atol3e-15. Rows M,l,d,zero-moment residual,z,P,absolute gap,M³ gap:
32,.4001036408105924,.4444823545581867,-2.6020852139652106e-17,.3203901665055439,.004684462447821741,1.2472618060588303e-7,.004087027486093575
64,.4142479303715256,.436057867140369,-5.0090140368830305e-17,.3197645073281418,.004684572909257267,1.4264745079595187e-8,.0037394173341454007
128,.42123687428332013,.43204989696150575,-4.130810277169772e-17,.31961228913098033,.004684585469329684,1.7046726625766229e-9,.00357495768366789
256,.4247109823207272,.430094851859864,-3.0357660829594124e-18,.31957474295122984,.004684586965687914,2.0831443254404336e-10,.003494936230708845
512,.4264429978472999,.42912931420586564,-1.4674676404591303e-16,.31956541901196817,.004684587148258704,2.5743642460829275e-11,.0034552532015368342.
Numerical outputs use approximate predecessor root and numerical budget match, not exact rational/interval feasible witnesses. Committed script consolidates two local runs, not independently executed as combined file yet. 

## Next
Determine matching lower bound or finite-rate optimal-control equations, then compare actual source-driven Larmor pulse mechanism and energy requirements. Rates are normalized, no independently derived physical time, drive or gravitational coupling. No nonlinear ramp replay or physical quarter-grid weld. Existing objects untouched.

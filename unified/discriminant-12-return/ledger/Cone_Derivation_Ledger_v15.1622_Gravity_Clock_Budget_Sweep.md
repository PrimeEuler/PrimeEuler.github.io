# Gravity v15.1622 — Clock-budget dependence of the switching geometry

2026-11-28 Eastern. Parent Gravity v15.1619; Audit Round 680 v15.1620 confirmed algebra, sign convention and script replay. Prewrite HEAD b397ed326ec2066c05d70bf620a8520ee36cd99f (v15.1621 audit liveness). Source 1a3ffc41c54e32506ebe12c4989485b05d5220d8. Gates 1570–1573. Independent audit pending.

## Experiment
Executed /mnt/data/cone1570.py and separate continuation snippet (OPENBLAS_NUM_THREADS=1). Adapted v15.1619 to variable budget, n=12, c bounds [.15,.499], A [.05,.999], lambda [.05,5], phase [-4,1], max_nfev=100. Same reflection symmetry, single analytic free arc, no explicit phase matching. Initial sweep uses same b=.003 seed for each budget. Followup starts independently at .002 and continues in -.00025 steps. Committed source consolidates both runs with repository dependency; not separately executed after consolidation.

Accepted diagnostic candidates (b,c,A,lambda,P,free-side amplitude):
.001,.24658273251817722,.27748099611439936,1.717004545024816,.0019557698614039052,.5024777102085776
.00125,.2684424911092037,.32159058932414025,1.6541335685555334,.0023769479054366674,.5211753700329644
.0015,.28881778110154366,.3642290973077069,1.5996897898142672,.0027835367622414445,.5395665536459736
.00175,.30833852449692073,.40614761636061897,1.5508718105229675,.003177262721404413,.5581117589271534
.002,.3274665265870587,.44793526597496525,1.5059214449171652,.003559297521425691,.5772097210531647
.0025,.3661452689874598,.5332855713271896,1.422966372472515,.004291244470059311,.6188045873620512
.003,.4086419494641704,.6254515173099197,1.3431816326021704,.004982805006364076,.6694015997088252
.0035,.46373257745306706,.7352576504878365,1.2571157467467844,.00563347035838976,.7430559680261231

All accepted candidates have sampled positive outer multipliers and sampled positive Nystrom dual min eigenvalues, scaled residual <=2.986e-6, sampled free F<=6.206e-10, sampled outer imaginary residual <=4.026e-7. Clock budgets match floating precision, some overshoot by <=5.32e-16. These are not exact continuum stationary points, feasibility certificates or global optima. Sampled dual objective may fall below split-evaluated P, so not a rigorous upper bound.

Negative results: direct jumps to .0015 and .001 give negative sampled multipliers and dual eigenvalues, scaled residual .1612/.1182. Continuation recovers candidate branch, so direct failures seed-sensitive. At .0038 direct run hits c upper bound .499, residual .03329, min dual eigenvalue -2.08037e-5, H=.0037988908249223393. No accepted candidate there, no inference of proven phase transition or disappearance of free arc.

## Invariant test
On free arc p=t(1-t), E=A/(16p²) exp(i logit(t)/lambda). Hence |E|/theta'^2=A lambda²/4, invariant in time but budget-dependent. At b=.001,.0015,.002,.0025,.003,.0035 coefficient .20451075,.23301624,.25395683,.26995359,.28210004,.29048927; p(c) .18577969,.20540207,.22023220,.23208291,.24165371,.24868467. No fixed switch or fixed coefficient supported. Exact normalized shape |E|/A=(1-x²)^-2 and theta'/theta'(.5)=(1-x²)^-1 for x=2t-1 (assuming midpoint belongs to arc), and log phase linear in rapidity artanh(x): arg E=2 artanh(x)/lambda in chosen phase gauge. Thus theta=artanh(x)/lambda. This is an exact formal rapidity-coordinate correspondence, not an identification of x with physical velocity. No new Cone-specific gravitational law or Casimir selection. Next investigate high-budget endpoint of three-arc branch, continuation/refinement, continuum dual and independent antipodal branch. Existing certified objects untouched.

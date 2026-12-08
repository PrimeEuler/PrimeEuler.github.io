# Gravity v15.2234 — Rate-weighted parametric work and finite-mesh controls
Gates 2331–2334 (comparator subgates; actual EM/G mesh overlay remains open). Initial HEAD 5666f8ea0b117414490dbf6708e1a06b923acb06; prewrite HEAD 783c782f3a8b553ad24bf1b6e6d5343bfd64c69c. Additive only; independent Audit pending.
Owner insight: parameter-change rate is relevant to amplification. Exact prescribed oscillator E=p²/(2m)+k(t)x²/2, E_dot=k_dot x²/2. On any interval Delta E=(1/2) integral x² dk; integration by parts includes boundary [kx²]/2, which vanishes for closed comparison cycle (unperturbed sinusoid with matched endpoints), NOT in general for growing oscillator. Instantaneous positive injection favored by positive k_dot at large |x|; rate singularity alone does not imply infinite work. Weak resonant coefficient c1=(1/2pi) integral f(phi) exp(-i phi) dphi for real |f|<=1: rotate coefficient phase then |c1|<= average |cos phi|=2/pi, equality f=sign cos up to shift. Sinusoid |c1|=1/2, weak growth mu=b omega0 |c1|/2 gives ratio bound 4/pi. Standard Fourier optimization, not a global nonlinear optimal-control result.
Test normalized omega0=m=k0=1, b=.2, k=1+b f(t/P). Profiles range [-1,1] (Pell extrema numerical; mesh interpolation does not renormalize); sine cos2pi u, linear-X triangular 1-4min(u,1-u) fixed-radius comparator, winding f=2q sqrt(1-q²), q=(alpha+1)exp(-L u/2)-alpha, alpha=sqrt2+sqrt3, L=ln(2+sqrt3), u=(t/P) mod1, actual qp period compressed to common test pump period. Winding has nonzero mean, not mean-matched; stiffness extrema matched, period optimized. V4 chi12 periodized sech train from v15.2230 truncation harmonics1..6, affine rescale numerical min/max; nearly sinusoidal. Smooth concentrated comparators tanh(B cos2pi u)/tanh(B), B=2,8,32. Equal-duration square benchmark exact segment matrices. solve_ivp rtol2e-10 atol2e-12 max_step P/300; optimize local interval [.94pi,1.06pi], re-evaluate rtol2e-12 and assert rate difference <1e-7 and det drift <2e-8. No global optimum claim.
Rows profile |c1|, fixed-P=pi mu, optimized mu, optimized P:
sine .5,.049941570198175966,.049945364534125854,3.1435284778150505
linear_X .4052847345693511,.04049805044141343,.0405000665643039,3.1428628798715206
winding_XY .4791149227202015,.046767836617536314,.04862414796946341,3.183966813700452
V4_Pell .4999997151613896,.049941697940453146,.04994553111931127,3.143538370224911
tanh_2 .5798287623950826,.05788801851028294,.0578936885448857,3.14414104798031
tanh_8 .6324700711643463,.06311819839069098,.06312485004632616,3.1444750264256363
tanh_32 .6363638924602302,.0635043030002493,.06351094940066951,3.1444826472785468
square .6366197723675814,.06352966040972234,.06353630402189345,3.144482470906416
Exact quarter-period segments high then low produce diagonal monodromy (-sqrt(khi/klo),-sqrt(klo/khi)); amplitude gain sqrt(1.5)=1.224744871391589, energy gain 1.5 for growing phase at equivalent stiffness; Pq=3.190137985146551, mu=.06354977590248909. Not global finite-strength optimum across all controls. Instant jumps finite work, external source supplies energy.
Finite mesh: sample winding f at N+1 equally spaced pump-time endpoints and interpolate linearly (NOT original certified half/quarter step mesh). N, max |df/du|, |c1|, mu at P=pi:
8 7.963216095581707 .4454599010474336 .04290849664851238
16 14.751979086652375 .47086860836940875 .04579666264919165
32 23.566994864298845 .47704327215420544 .04651434366283254
64 35.328582520395095 .4785785484653659 .04669902907015697
128 51.40785080281149 .478971597757857 .046748413670654486
256 73.73523734207146 .47907535134102247 .046762142803858445
Endpoint derivative grows O(sqrt N) from square-root cusp while gain converges to .046767836617536314. No divergent amplification. Actual max stiffness slew in oscillator time = b max|df/du|/P. Winding's cusp does not implement ideal positive-at-displacement-extremum and negative-at-node switching by itself. Need actual EM half-step/G quarter-step pairing, relative phase, coupling action, finite energy budget and backreaction; no claim source-derived stiffness, new gravitational observable, G, or physical time scale. Prior phase-conditioned squeezing deferred.
Executed OPENBLAS_NUM_THREADS=1 python /mnt/data/cone2331.py, SHA256 69c14909d2c5aa05d52fd209791fffaa756e94801549f6217e6af3cde1d2f9aa PASS. Committed source 783c782f3a8b553ad24bf1b6e6d5343bfd64c69c (same authored source; remote bytes not independently hashed this turn). Preserve other lanes.

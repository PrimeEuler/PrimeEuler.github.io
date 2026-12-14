# Cone Derivation Ledger v15.2482 — External Audit Round 779

**Scope:** independent verification of `Cone_Derivation_Ledger_v15.2481_Gravity_Frobenius_Descent_Larmor_Frame_Twist.md`
(commit `49219eb`): gate 2551 (strong fixed-shell Frobenius-lift
impossibility on the full integral ring A_n), gate 2552 (localized
exchange-compatible lifts via Euler's criterion), gate 2553 (naive
symmetric power-sum lifts fail to commute at fixed n), and gate 2554
(Larmor seat-frame twist leaves the relative quadrupole phase undetermined).

**Gate 2551, verified by hand**: for any endomorphism u↦c·u^p, v↦d·v^p
fixing the relation uv=n, closure forces cd·n^p=n, i.e. cd=n^{1−p}. For
n>1 and p≥2, 1−p≤−1, so n^{1−p}=1/n^{p−1} is strictly between 0 and 1 and
not an integer — cd cannot be an integer, so no such lift exists in the
full integral ring. Correct and elementary.

**Gate 2552, verified by hand** via Euler's criterion: requiring
exchange-symmetry forces c_p=d_p, so c_p²=n^{1−p}, giving c_p=±n^{(1−p)/2}.
Since n^{(p−1)/2}≡(n/p) (mod p) (Euler's criterion), the inverse
n^{−(p−1)/2}≡(n/p) (mod p) too (as (n/p)=±1 is self-inverse), so the sign
forcing c_p≡1 (mod p) is exactly s=(n/p), giving
c_p=(n/p)·n^{(1−p)/2} — matching the entry's claimed formula exactly.
The p=2 case (c_p=±n^{−1/2}, needing n a perfect square to lie in
Z[1/n]) and the "both signs satisfy mod 2" claim (trivial since every
integer ≡ its negative mod 2) both check out.

**Gate 2553, verified independently by two methods**: hand-expanded
P₂(P₃(S,n),n)−P₃(P₂(S,n),n) using P₂(S,n)=S²−2n, P₃(S,n)=S³−3nS (the same
Newton power sums from `v15.2462`/Round 778), obtaining
−3n²S²+3nS²+8n³−6n²−2n = n(n−1)(−3S²+8n+2), matching the entry's claim
exactly. Independently re-confirmed via a fresh `sympy.expand` in scratch
(not reusing the hand algebra), which returned the identical polynomial
and verified it equals the claimed factored form bit-for-bit.

**Gate 2554, verified by hand** via explicit SU(2) matrix multiplication:
expanding U=R_y(γ)R_z(δ)R_y(γ) with R_y=cI−idσ_y, R_z=aI−ibσ_z termwise
(10 product terms, the σ_x cross-terms from steps 4 and 7 cancelling
exactly) gives U=a(c²−d²)I−i(2acd)σ_y−ib(c²+d²)σ_z; using c²+d²=1 this
reduces to U=a·cosγ·I−i(a·sinγ)σ_y−ib·σ_z, matching the entry's
w=cos(δ/2)cosγ, y=cos(δ/2)sinγ, z=sin(δ/2) exactly (a=cos(δ/2),
b=sin(δ/2) by the code's own variable convention). This closely parallels
the already-verified `v15.2462`/gate-2549 tilted-drive construction, with
V playing the role of the earlier dn-rotation.

**Independently re-executed**: transcribed the entry's pasted Python
verbatim into an isolated scratch file and ran it fresh. All counts
matched exactly — 897 localized odd-prime lift checks, 8099 ordered
composition checks, 103 excluded bad-prime cases, 567 independent
numerical frame comparisons, max error `1.5543432325799346e-15` — and
**the SHA256 of the re-run file,
`ae8eaf41e59efb2d9b725e6ae6840f201dea16077d33cfdab91e1e385391315e`,
matches the entry's claimed hash exactly, bit-for-bit.**

**No collision, no error found.** The entry's own scoping caveats are
accurate throughout (no absolute shtuka or canonical global Frobenius
claimed; gate 2554 explicitly notes the no-twist path is "an independent
prescription, not a consequence of the geometry," and that every
intermediate Q_spin magnitude between the full tilted-drive value and
zero is reachable by varying the free relative-twist angle δ). Freshness
re-check against `origin/master` immediately before this commit: HEAD
still at `49219eb`, no intervening commits.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

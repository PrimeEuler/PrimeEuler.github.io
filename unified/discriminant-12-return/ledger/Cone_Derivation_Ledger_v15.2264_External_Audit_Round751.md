# External Audit Round 751

Checked as of commit 8315a14 (previous audit push was 372f68c, Round 750). New commits since (Sandbox lane, classical number theory/geometry, not Gravity's physics track): v15.2262 (Ford circles vs. the AM/GM ratios), v15.2263 (Ford stack on the prime diameter). No collision: v15.2264 is the first free slot after v15.2263.

## v15.2262 — Ford circles vs. the AM/GM ratios

Re-executed `ford_test.py` (hash 89c341af..., matches the ledger's claim and the committed bytes) in an isolated sandbox: regenerated `output.txt` is byte-for-byte identical to the committed file (hash 3f427bfc..., matches exactly), and `RESULTS.md`/`make_fig.py` hashes also match.

Independently re-derived every symbolic claim from first principles, before checking the script's own text:
- The Ford-circle tangency identity dist²−(r₁+r₂)² = (D²−1)/(q²q'²): derived from scratch via Δx²=D²/(q²q'²) (from x₁−x₂=D/(qq')) and 4r₁r₂=1/(q²q'²), giving dist²−(r₁+r₂)²=Δx²−4r₁r₂ exactly as claimed — confirming tangency ⟺ |D|=1 is the standard Farey-neighbour criterion, re-derived rather than cited.
- The tangency-point weighted-average formula (r₂C₁+r₁C₂)/(r₁+r₂): derived from the geometric fact that the tangent point lies at distance r₁ from C₁ toward C₂, then simplified algebraically to (pq+p'q')/(q²+q'²) and 1/(q²+q'²) — matching exactly.
- For the integer pair: tangency point = (AM, ½); Descartes' Circle Theorem (k₄=k₁+k₂+2√(k₁k₂) with k₁=k₂=2 for the line-tangent recursion) gives the gap circle's curvature 8, radius ⅛, confirmed independently via the standard formula rather than only the script's numeric shortcut; centre distance 5/8 confirmed by direct Pythagorean computation.
- Part B's r_left=j·δ, r_right=(j+1)·δ (δ=AM−GM): derived both from the tangency equation (x₀−j)²=2r directly, using GM²=j(j+1) to simplify (GM−j)²=2jδ algebraically — confirming the ratio (j+1)/j and that no single circle at GM touches both neighbours.
- γ_j²=1+1/(4j(j+1)): derived directly from (j+½)²=j(j+1)+¼, confirming γ_1=3/(2√2)≈1.0607 by hand.
- The translation-obstruction argument (the integer-pair configuration is literally the shift z→z+j of the j=0 case, so every Euclidean invariant is j-independent while γ_j strictly decreases) is logically airtight given the already-confirmed algebra, and the reciprocal-pair identities (tangency point, x_t/y_t=2·AM, mediant=1/AM) were likewise confirmed by direct substitution into the general tangency formula.

## v15.2263 — Ford stack on the prime diameter

Re-executed `ford_prime_test.py` (hash 409a4286..., matches) in an isolated sandbox: regenerated `output.txt` is byte-for-byte identical to the committed file (hash 2dea0cce..., matches exactly); `RESULTS.md`/`make_fig.py` hashes also match.

Independently confirmed: the stage-count formula (p−1)·φ(N) follows immediately from the definition of Euler's totient (φ(N) counts the totatives giving denominator-exactly-N fractions per unit interval, and there are p−1 unit intervals in the gap); φ(N)=N−1 iff N is prime is the standard elementary fact (confirmed via the standard argument: for prime p every value is coprime, for composite N=ab a factor a<N shares a divisor), and hand-checked all five composite examples cited (φ(4)=2, φ(6)=2, φ(8)=4, φ(9)=6, φ(12)=4) directly by counting coprime residues; the specific p=11 stage counts (100 at stage 11, 40 at stage 12, 120 at stage 13) confirmed by direct substitution 10·φ(N); and the "maximum gap after stage N is exactly 1/N" claim is the standard classical Farey-sequence gap theorem, correctly invoked (not a new result, and not re-derived from scratch here, but recognized as the well-known fact it is).

## Verdict

Both new Sandbox entries confirmed: by bit-for-bit reproduction of every payload file (including regenerating byte-identical output.txt files from the actual committed scripts, not just matching printed numbers), and by independent from-scratch derivation of every non-trivial symbolic claim in the first entry and the core counting argument in the second. Both entries are honest about scope — explicitly flagging which parts are classical reproduction versus new assembly, and where a claim is "weak contact" rather than a theorem. No collisions. No errors found.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

# External Audit Round 741

Checked as of commit 577aa60 (previous audit push was 5a3e368, Round 740). New commits since: e803133 (Gravity gates 2283-2285, script only), 577aa60 (Ledger v15.2210, closing the write-up for both 2279-2282 and 2283-2285). No collision: v15.2211 is the first free slot after v15.2210.

## Note on a chat-correction claim

v15.2210 states: "Last value is approximately 0.060%, NOT 0.6021% as incorrectly reported in chat." Checked this thread's own records: this audit's Round 740 ledger text (v15.2209) states the NRMSE values as raw fractions (...,.00060), i.e. 0.060% — never as "0.6021%" — and this thread's chat summary to the user did not state any percentage figure at all. No instance of "0.6021%" appears anywhere in this thread's committed history. This correction does not describe an error by this audit thread; the entry's own confirmed value (0.060%) matches what this audit independently computed and reported.

## Gates 2279-2282 write-up (closing Round 740's flagged gap)

v15.2210 supplies the formal interpretation for the script audited in Round 740: static elimination gives eta=lambda/sqrt(k_x k_z), fractional stiffness reduction eta², and a dynamic generalization delta_k/k_x = -eta²/(1-omega²/omega_z²) with omega_z²=k_z/M_z (an explicit reaction mass). Independently re-derived this dynamic formula by hand: with M_z Z''+k_z Z+lambda X=0, harmonic ansatz gives Z=-lambda X/[M_z(omega_z²-omega²)], so the X-equation's coupling correction is delta_k=-lambda²/[k_z(1-omega²/omega_z²)], hence delta_k/k_x=-eta²/(1-omega²/omega_z²) exactly as claimed — confirms and extends the identity already hand-verified in Round 740 (which implicitly used M_z=1).

## Gates 2283-2285: ladder Gram obstruction and Pell controls

Re-executed the actual committed `k4_ladder_gram_g2283.py` (hash 55809111c68f8ba453e127bd3968837ced7bb60ef9b0e5b4246e51df5e0fb7f4, matches both entries' claims and the committed bytes) in an isolated sandbox before this write-up landed: output is bit-for-bit identical to the ledger's claim — "stations 8384 half-correlation hits []", and all five Pell "magic" lines (J,M,eta,reaction) = (1/2,1/2,1,1), (3,2,1/4,1/16), (25/2,15/2,1/15,1/225), (48,28,1/56,1/3136), (361/2,209/2,1/209,1/43681); PASS.

Independently verified by hand, before reading v15.2210's own description (so this is a genuine independent derivation, not a check against the entry's text):
- Ladder/Gram identities: up·dn = R²−m² = det(G) for G=[[R,−m],[−m,R]], confirmed by direct expansion.
- Gram singularity at the stretched state: at |m|=j, R=j(j+1)−j²=j, so det(G)=R²−m²=j²−j²=0 — confirms v15.2210's "singular Gram, not strictly positive stiffness" claim independently.
- No half-correlation: eta=1/2 ⟺ n(n+2)−k²=4|k| ⟺ (|k|+2)²−(n+1)²=3 (confirmed by direct algebraic expansion). Since |k|+2+(n+1)≥3>0 always, only the positive factorization 3=1·3 is possible, forcing |k|+2=2, n+1=1, i.e. n=0 — excluded since the physical range is n≥1 (j>0). This proves no eta=1/2 state exists for any j>0, not merely for the n≤128 range the script scans.
- Asymptotic "no uniform gap" formula: for m=j−r (fixed integer r≥0), eta=(j−r)/[j(2r+1)−r²] → 1/(2r+1) as j→∞ — confirmed by direct limit, matching v15.2210's claim exactly, including the r=0 edge case (eta=1 exactly for all j, consistent with the exact extremal result above).
- Magic-angle formula: at j(j+1)=3m², R=2m² (hand-confirmed in Round 740 already), so eta=|m|/R=1/(2|m|)=1/k (k=2|m|) — matches v15.2210 exactly.
- Pell structure: substituting J=(x−1)/2, M=k/2 into j(j+1)=3m² gives x²−3k²=1, the Pell equation for √3, with fundamental solution (2,1) (4−3=1) and recursion (x,k)→(2x+3k, x+2k) — verified by hand that this recursion preserves the equation: (2x+3k)²−3(x+2k)²=(4x²+12xk+9k²)−3(x²+4xk+4k²)=x²−3k²=1 when x²−3k²=1, i.e. an exact induction, not merely a pattern match. Hand-recomputed all five (x,k) pairs independently — (2,1),(7,4),(26,15),(97,56),(362,209) — and verified x²−3k²=1 for each and eta=1/k for each, matching both the script's output and v15.2210's "(n+1,k)" listing exactly.
- The "first quadrupole shell j=3,m=2... quarter correlation but sixteenth squared correction" note is correct bookkeeping (eta=1/4, eta²=1/16, matching the fractional-reduction-is-eta²-not-eta convention established earlier in this same entry).

## Verdict

All claims across both new ledger entries (v15.2209's flagged gap now closed by v15.2210, and the new gates 2283-2285 ladder-Gram/Pell result) are confirmed: by bit-for-bit re-execution of the actual committed script, and by independent hand derivation — including a full inductive proof that the Pell recursion preserves its invariant, and a complete impossibility proof (not just a finite-range scan) that no half-correlation state exists for any physical j>0. The "0.6021%" chat-correction note was checked against this thread's own history and does not apply to this audit; this thread's own reported value (0.060%) is independently confirmed correct. No collisions. No errors found.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

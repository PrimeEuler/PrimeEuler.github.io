# External Audit Round 743

Checked as of commit 6fe8702 (previous audit push was 9ba7b84, Round 742, followed by one liveness note at 04872f5). New commits since: d4ed659/2d2333c (v15.2218, gates 2298-2300, dressed rotor differential shifts), 7ac54be/6fe8702 (v15.2219, gates 2301-2303, equal-amplitude compatibility and dressed dark eigenstate). No collision: v15.2220 is the first free slot after v15.2219.

## v15.2218 — Dressed rotor differential shifts (gates 2298-2300)

Re-executed `k4_dressed_rotor_g2298.py` (hash 5b12efa2..., matches both the ledger's claim and the committed bytes) bit-for-bit: the symbolic shift matrix, and all four (bare_err, dressed_err, diag_diff, pred) rows at g=.04,.02,.01,.005, reproduce exactly.

Independently derived, from the stated Hamiltonian construction (same connectivity rules already verified in Rounds 741-742), before checking against the script's own output:
- The 2x2 coupling matrix V=[[gp,0],[gs,2gp]] from first-shell states {(1,0),(0,1)} to second-shell states {(1,1),(0,2)}, confirmed entry-by-entry from the model's coupling rules.
- M=-I·V·V^T by direct hand matrix multiplication, giving diagonal shifts -I·gp² and -I(gs²+4gp²), off-diagonal -I·gs·gp — matching the ledger's claim exactly.
- The diagonal-difference identity M[1,1]-M[0,0]=-I(gs²+3gp²), confirmed by hand subtraction.
- The bright/dark off-diagonal B^T M D=2I·gs·gp (B,D the usual equal-/opposite-sign combinations), via full hand matrix-vector computation.
- The sign-reversed finite-cutoff quantity F[1,1]-F[2,2] (indices shifted by the explicit vacuum state) equals +I(gs²+3gp²)=4I·g² at gs=gp=g, matching the script's printed "pred=4·I0·g²" column exactly, confirmed by hand.

## v15.2219 — Equal-amplitude compatibility and dressed dark eigenstate (gates 2301-2303)

Re-executed `k4_dressed_dark_g2301.py` (hash f112c1d5..., matches) bit-for-bit: both symbolic asserts and all four (det, E, vac, tail, leading_vac, relative det correction) rows at g=.04,.02,.01,.005 reproduce exactly.

Independently derived, before checking against the entry's own text:
- B^T M D = gs·gp·(2I+delta/G) (G=gs²+gp² in the script's own convention) and M[0,0]-M[1,1]=delta+I(gs²+3gp²), both by full hand matrix computation from M=[[delta-I·gp²,-I·gs·gp],[-I·gs·gp,-I(gs²+4gp²)]].
- Setting each to zero gives delta_bal=-I(gs²+3gp²) (diagonal matching) and delta_dark=-2I(gs²+gp²) (BD decoupling); their difference is I(gs²-gp²), confirmed by hand subtraction, so the two conditions coincide (simultaneous leading compatibility) iff |gs|=|gp| — exactly as claimed.
- At gs=gp=g: delta*=-4Ig² (substitution), dark-state energy shift D^T M D=-4Ig² exactly at that delta (confirmed via a full hand computation of D^T M D as a function of delta, then substituting), bright diagonal B^T M B=-6Ig² (same method), and vacuum-to-bright coupling (gs,gp)·(1,1)/sqrt(2)=g·sqrt(2) with zero vacuum-to-dark coupling (since (gs,gp)·(1,-1)=0 at gs=gp) — all four confirmed independently by hand, matching the entry's claims exactly.
- The claimed exact equivalence "diagonal equality of a 2x2 symmetric matrix A is exactly equivalent to B^T A D=0" for the equal-amplitude B=(1,1)/sqrt(2), D=(1,-1)/sqrt(2): proved directly and in general (not just checked at specific values) — for any symmetric A=[[a,b],[b,c]], B^T A D=(a-c)/2, which vanishes iff a=c. This is an exact identity, not a leading-order approximation, confirmed by a short general hand derivation rather than trusting the entry's assertion.
- The g^4 scaling of the relative det correction: computed from the printed values that halving g (.04 to .02) reduces the correction from 1.0858e-4 to 6.816e-6, a ratio of ≈15.98 ≈ 2^4, confirming the claimed g^4 scaling independently from the raw numbers (not merely restating the entry's claim).

## Verdict

All claims in both new entries confirmed: by bit-for-bit re-execution of both committed scripts from their actual bytes, and by independent hand derivation of every stated formula (the Feshbach correction matrix, the bright/dark energies, the compatibility condition and its exact |gs|=|gp| boundary, the exact diagonal-equality identity, and the empirical g^4 scaling). No collisions. No errors found.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

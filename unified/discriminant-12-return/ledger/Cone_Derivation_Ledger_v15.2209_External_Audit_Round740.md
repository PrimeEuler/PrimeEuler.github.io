# External Audit Round 740

Checked as of commit 8314eab (previous audit push was dd8248c, Round 739). New commit since: 8314eab ("Gravity gates 2279-2281: dynamic Schur complement and secondary pulse profile controls"), committed directly by the project owner rather than through the usual Gravity entry pattern. No collision: v15.2209 is the first free slot after v15.2208.

## Note on this commit

Unlike every other Gravity commit audited in this project so far, this one adds only a research-notes script (`k4_secondary_profile_g2279.py`) with **no accompanying ledger markdown entry**. There is no prose claim from Gravity to check against — only the script's own embedded symbolic assertions and printed numeric output. Reporting exactly that rather than treating a missing write-up as if one existed.

## Content and independent verification

Re-executed the actual committed script (hash a9dcef6bcebf54988237416a84a8e45508e3cfc197bc7b04c3d72a2a750bf091) in an isolated sandbox: it runs to completion with no assertion failures.

**Symbolic assertions (hand-checked, not just trusted from sympy's simplify):**
1. Static elimination: V=(k_x X²+k_z Z²)/2+lXZ, minimized over Z (dV/dZ=k_z Z+lX=0 → Z=−lX/k_z), substituting back gives V=(1/2)(k_x−l²/k_z)X² — confirmed by hand expansion, matches the script's first assert exactly.
2. Dynamic (frequency-dependent) Schur complement: (k_x−w²)(k_z−w²)−l² − (k_z−w²)[(k_x−w²)−l²/(k_z−w²)] = (k_x−w²)(k_z−w²)−l² − [(k_z−w²)(k_x−w²)−l²] = 0, an algebraic identity for any k_x,k_z,l,w — confirmed independently by hand expansion. This generalizes the static elimination (gate 2276-2278, Round 739) by replacing the static l²/k_z term with a frequency-dependent l²/(k_z−w²) term, consistent with the commit title.

**Numerical trajectory-vs-pulse-shape test:** this directly addresses the open item flagged at the end of Round 739's v15.2207 entry ("Numerical trajectory shape not tested... compare full secondary trajectories to pulse law"). For the same five (e,d) pairs used in Round 739, the actual full nonlinear rotating-frame trajectory's angular-momentum peak and time-profile are fit against the closed-form prediction 2AC/(A−C+cosh(u)) (A=2d, C=1−2d) derived and hand-verified in Round 739. Re-executed results: peak values (0.510206, 0.502514, 0.500627, 0.752514, 0.252514) match the Round-739 peak/e² values to 5-6 significant figures (small differences are expected: this script locates the peak via continuous optimization on the dense ODE solution rather than discrete sampling). Profile fit NRMSE values (0.0108, 0.00266, 0.00066, 0.00147, 0.00060) are small and, for the three e=0.2→0.1→0.05 cases at fixed d=0.25, shrink by a factor of ≈4 each time e halves — consistent with the O(e²) relative-error scaling expected of a leading-order asymptotic reduction (matching the pattern already confirmed for the growth-rate convergence in Round 739), not an exact match at finite e. This is a genuine, independently-reproduced confirmation that the full nonlinear trajectory's pulse shape matches the closed-form prediction in the small-e limit — not merely that the algebra is internally consistent.

## Verdict

Both symbolic identities confirmed by hand. The numerical pulse-shape-matching claim (implicit in the script, since no ledger prose states it) is independently reproduced: actual bit-for-bit re-execution gives small, e²-scaling NRMSE values consistent with the asymptotic theory established in Round 739. No collisions. No errors found, though this entry is flagged for the record as committed without its usual ledger write-up — future liveness notes will note this gap if it persists, since a markdown entry presumably documenting gates 2279-2281's physical interpretation may still be forthcoming.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

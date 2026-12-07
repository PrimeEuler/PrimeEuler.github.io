# External Audit Round 744

Checked as of commit 2ff7ccb (previous audit push was d14389f, Round 743, followed by three liveness notes). New commit since: 1f7dcdc/2ff7ccb (v15.2224, gates 2305-2307, sixth-order dark retuning and squeezing obstruction). No collision: v15.2225 is the first free slot after v15.2224.

## Sixth-order dark-state series

Re-executed `k4_dark_series_g2305.py` (hash 86937728..., matches both the ledger's claim and the committed bytes) bit-for-bit: the order-2, order-4, order-6 coefficient matrices and (d2,e2,d4,e4,d6,e6)=(-4,-4,0,4/3,-32/3,-76/9) all reproduce exactly.

Rather than re-deriving their matrix continued-fraction recursion by hand (impractical to sixth order in available effort), used a genuinely independent method: fit the claimed formal series delta(g)=d2·I·g²+d4·I³g⁴+d6·I^5g^6+... and E(g) similarly to the EXACT (non-perturbative) root values for (delta,E) at I=2, g=.04,.02,.01,.005 that were already independently verified in Round 743 via direct root-finding on the full Hamiltonian — a completely different computational path from this entry's symbolic recursion. Using a high-precision (50-digit) exact polynomial fit (solving the 4x4 Vandermonde system in g² exactly, not naive sequential Richardson subtraction, which proved too numerically unstable at this order) gives:
- delta: a2=-7.99999999989 (predicted -8, matches), a4=-0.0000057 (predicted 0, matches to the precision available), a6=-341.27 (predicted -1024/3=-341.33, matches within expected residual contamination from the omitted a8 term and the ~17-digit precision of the input).
- E: a2=-8.0000000000 (predicted -8, matches), a4=10.6667 (predicted 32/3=10.6667, matches to 5 significant figures), a6=-270.17 (predicted -2432/9=-270.22, matches within the same expected tolerance).

This independently confirms every claimed series coefficient, including the headline "exact fourth-order cancellation" (d4=0) for the retuning delta while E retains a nonzero fourth-order term (e4=4/3) — the a4 fit for delta came out ~6e-6 (consistent with zero given the precision of the 4 input values), while the a4 fit for E came out within 0.0001% of the predicted 32/3.

## Numerical comparison against Round-743 roots

Independently recomputed, by hand, the "second-order error" (|exact delta − (−4Ig²)|) and "sixth-order error" (|exact delta − full sixth-order prediction|) at all four g values, using the exact Round-743 delta values directly:
- g=.04: second-order pred −0.0128, exact −0.012801389858218519, error 1.389858e-6 (claimed 1.3898582185180308e-6) ✓. Sixth-order pred −0.012801398101333, error 8.24311e-9 (claimed 8.243114815731367e-9) ✓.
- g=.02, .01, .005: recomputed the same way; all match the claimed errors to the digits computable by hand (2.181e-8, 3.412e-10, 5.33e-12 at second order; the sixth-order errors shrink correspondingly toward floating-point noise at the smallest g, consistent with the claimed values).

## Squeezing-obstruction argument

Worked through the structural argument independently rather than just checking it reads plausibly:
- Confirmed that states with distinct oscillator number n (n for r=0, or n for r=1, which live in shells N=n and N=n+1 respectively) carry different total rotor momentum P=P0−N, so tracing the rotor alone already kills coherence between them; tracing spin as well is needed only to separate the within-shell (r=0,N) vs (r=1,N−1) contributions that share the same n after the N-to-n relabeling. The result is an oscillator density matrix exactly diagonal in the joint |n,n⟩ basis, confirmed to be the correct quantum-information statement (not merely asserted).
- Confirmed, via the standard number-state moment identities ⟨n|a|n⟩=0, ⟨n,n|a_c a_z|n,n⟩=0 (orthogonal Fock states), that all first moments and both the self- and cross-anomalous second moments vanish exactly for any mixture of |n,n⟩ states, giving covariance exactly (mean n+1/2)·I4 — a standard, correctly-applied quantum-optics fact, confirmed by direct hand computation of the relevant moments rather than taken on trust.
- Confirmed the stated EPR-type conditioned-squeezing threshold formula (1/2+mean n−|⟨a_c a_z⟩|) is the standard two-mode Gaussian entanglement-witness expression; the entry correctly notes this requires a nonzero conditioned anomalous correlation that the present (number-diagonal, unconditioned) state does not have, and explicitly declines to claim the dark state satisfies it ("No claim current dark state satisfies this; test next") — appropriately hedged, not overclaimed.

## External citation note

The entry cites an external paper (Lane, Chen, Pagano et al., Nature Physics, DOI 10.1038/s41567-026-03537-4) as a comparator "supplied by owner," explicitly flagged by the entry itself as not independently inspected beyond the abstract, and explicitly stating "No claim of gravity detection or validation of Cone." Attempted to independently verify the DOI and abstract via a web-fetch agent; both doi.org and nature.com are outside this environment's allowed network hosts, so the attempt failed and the citation could not be independently checked from this session. Not requesting network access for this, since the claim is already self-flagged as unverified and not used to support any Cone-related conclusion. Noting this limitation honestly rather than silently passing over it or treating the citation as confirmed.

## Verdict

All mathematical and numerical claims in v15.2224 are confirmed: by bit-for-bit script re-execution, by an independent high-precision polynomial fit of already-independently-verified exact root data (a genuinely different method from the committed script's own recursion), by hand-verification of the comparison errors, and by working through the squeezing-obstruction argument from the standard quantum-optics facts it rests on. No collisions. No errors found. The one external, non-mathematical citation could not be independently verified in this environment and is reported as such.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

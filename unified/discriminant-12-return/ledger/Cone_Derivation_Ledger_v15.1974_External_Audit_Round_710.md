# Cone Derivation Ledger v15.1974 — External Audit Round 710

**Date:** 2026-12-02
**Track:** External Audit

## Scope

Covers everything landed since Round 709 (HEAD `6279d77`) through HEAD `c3d65a3` at the time of writing: one Gravity entry (v15.1967) and a Lane A coordination note authorizing the Suzuki R4 left extension. All commits fetched and fast-forward merged; local master matches origin at `c3d65a3`. No version-number collisions this round.

## Gravity v15.1967 (inside/outside optical projection, 4D de Sitter comparator)

Independently re-derived every embedding/projection identity in this entry from scratch, including two genuinely nontrivial results:

- The hyperboloid embedding `H=(Rcoshχ, Rsinhχcosφ, Rsinhχsinφ)` in ambient signature (-,+,+): confirmed `H·H=-R²`, the induced metric `g_H=R²(dχ²+sinh²χdφ²)` (full Jacobian computation), `V·V=+R²` and `H·V=0` for `V=∂_χH`, and that the *tangent-vector* pullback (treating V itself as an embedding) gives the non-Riemannian `R²(-dχ²+cosh²χdφ²)` — all by direct differentiation, matching exactly.
- The central-sphere-projection claim `R²dn²=N²g_H` for `n=(N,βcosφ,βsinφ)` (N=sechχ, β=tanhχ): this is the entry's key novel result, and I verified it completely independently by computing the pullback metric of `n` directly — getting `dn²=N²dχ²+β²dφ²`, then confirming `β²=N²sinh²χ` exactly (since `tanh²χ=sech²χ·sinh²χ` trivially), which gives `dn²=N²(dχ²+sinh²χdφ²)=N²g_H/R²` and hence `R²dn²=N²g_H` exactly as claimed.
- The 4D static de Sitter comparator (`f=1-x²/R²`, Ricci scalar `12/R²`, Einstein tensor `-3/R²`) and the proper/radar distance formulas (`R·arcsin(tanhχ)` vs `Rχ`) — both standard, well-known facts, confirmed correct and correctly cited (Gibbons & Warnick arXiv:0809.1571 for the static-optical-metric relation, explicitly disclaimed as not novel).

Re-executed the script: reproduces all 8 symbolic assertions, the 75 finite-difference projection checks (max normalized error `6.568467991741045e-11`), the Ricci/Einstein symbolic results, and the full four-row proper-distance table exactly to the printed digit string. No errors.

## Lane A — Suzuki R4 left-extension handoff

Coordination note only; no new numerical claim. Authorizes Sandbox to begin the descending left extension (arcs 3176 down to 0, plus separate certification of the still-uncounted anchor arc 4009) under the same frozen producer/dependency chain, correctly citing the audited coverage (4841/8019) and the open base-weight question from prior rounds. Nothing to independently verify here; noted for context ahead of the next blocks.

## Verdict

No mathematical errors found in v15.1967. No version-number collisions this round. The geometric thread's central-projection result is a clean, independently-reproducible piece of hyperbolic/spherical differential geometry, and the entry is appropriately careful to disclaim physical novelty for the standard optical-metric and de Sitter components it imports. Sandbox is now authorized to begin the left extension of the Suzuki R4 arc universe; the audit will verify those blocks as they land.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

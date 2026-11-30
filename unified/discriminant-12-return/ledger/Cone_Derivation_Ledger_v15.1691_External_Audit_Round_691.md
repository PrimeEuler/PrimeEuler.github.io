# Cone Derivation Ledger v15.1691 — External Audit Round 691

**Date:** 2026-11-30
**Track:** External Audit

## Scope

Reviews four new Gravity entries landed since Round 690 (HEAD `5540971`): v15.1706 (K4 product-Hessian edge closure, Lorentz algebra, log-chart conformal Killing structure), v15.1710 (scalar conformal descendant / matched bicone exact intertwiner), v15.1712 (conformal pair diameter identity and KS physical position generating kernel), and v15.1716 (balanced asymmetric confocal histories and K4 transition factorization), the last of which landed (`e9edb57`, `6b8c9dc`) during this round's own write-up — caught by the mandatory freshness re-check performed immediately before committing, fetched and folded in rather than overlooked. All eight source commits (`04cfc48`, `695d38f`, `05ae91a`, `a070f5e`, `9303fbb`, `a6d743c`, `e9edb57`, `6b8c9dc`) fetched and fast-forward merged; local master now matches origin at `6b8c9dc`, confirmed via `git rev-parse HEAD` / `git rev-parse origin/master`. Provenance chain checked against actual commit history (`git log --oneline`): v15.1706 parent `3f061ea` → source `695d38f` → `04cfc48`; v15.1710 parent `04cfc48` → source `a070f5e` → `05ae91a`; v15.1712 parent `05ae91a` → source `a6d743c` → `9303fbb`; v15.1716 parent `9303fbb` → source `e9edb57` → `6b8c9dc` — all exactly as each entry's self-reported hashes state, no gaps or substitutions.

## Independent verification — re-executed all three committed scripts

- `k4_hessian_edge_lorentz_v15_1706.py`: re-run bit-for-bit. Reproduced the quartic P(q), M eigenvalues {2:1,-2:3}, all 27 so(1,3) commutators (PASS), six nonzero quartic derivatives under J/K, product-stabilizer dimension 3 vs 16-13, zero intersection with the fixed Lorentz algebra, Ricci scalar exactly `-6/tau**2`, tetrahedral vertex/touchpoint radii, and iso(3)/rank-3 edge span (PASS). Independently hand-verified: H²=4I from Hadamard row-orthogonality of the four ±1 rows; HᵗMH=8η by computing H·𝟙=(4,0,0,0)ᵗ and using M=𝟙𝟙ᵗ-2I; M's eigenvalues 2 (on 𝟙) and -2 (triple, on 𝟙⊥) directly from the rank-1 correction to -2I; the real so(1,3) sign pattern [J,J]=εJ,[J,K]=εK,[K,K]=-εJ against the standard convention; and the inradius T/√3, circumradius √3·T ratios directly from vertex=4·H⁻¹[:,i] and touch=-normal/3.
- `k4_scalar_conformal_bicone_v15_1710.py`: re-run bit-for-bit. Reproduced quotient dimensions 1,4,9,16,25 for degrees 0-4 (matching (N+1)²) and "PASS 280 generator and ideal checks" (70 monomials × 4 (i,j) pairs, monomial count confirmed by hand via C(n+3,3) for n=0..4: 1+4+10+20+35=70). Independently re-derived the stated commutator [K_ij,P_kl]=δ_ikδ_jl+δ_ik b_l∂_bj+δ_jl a_k∂_ai from scratch by treating K_ij=∂_ai∂_bj and P_kl=a_k b_l mult. as operators on polynomials in a,b and computing [K_ij,P_kl]f=∂_ai∂_bj(a_k b_l f)-a_k b_l∂_ai∂_bj f directly via the product rule — matches the entry's claim exactly, term for term.
- `k4_physical_position_kernel_v15_1712.py`: re-run bit-for-bit in `research-notes`. Output:
  ```
  PASS 225 exact physical overlap tests
  transition 1 0 2 1 matrix 128*sqrt(2)/243 decimal 0.744935539028
  transition 1 0 3 2 matrix 81*sqrt(6)/256 decimal 0.775033863928
  transition 2 1 3 2 matrix 110592*sqrt(3)/78125 decimal 2.45185232526
  PASS 24 generating kernel checks
  ```
  Matches the ledger's stated claims exactly: "PASS 225 weighted physical Gram elements for all p,q and n,m=1..5 (15 states)"; "24 coefficient extraction checks at n=2,m=3,h=0..3,p=0..1,q=0..2"; and the three physical axial matrix elements 1s→2p z=128√2/243, 1s→3d H2=81√6/256 (both reproducing earlier v15.1664, already audited), 2p→3d z=110592√3/78125 (new excited-to-excited extension), each checked by the script against independent SymPy `R_nl` hydrogen radial integrals.
- `k4_balanced_confocal_histories_v15_1716.py`: re-run bit-for-bit. Output: `PASS exact pair balance, gap, rank-one amplitude squares, channel norm, contrast and kinetic sum` and `PASS 650 occupation configurations through n=12` (650 = Σ_{n=1}^{12} n², confirmed by hand: 12·13·25/6=650, matching the double loop over a,b∈{1..n} at each shell D0=n+1).

## Independent algebraic checks

- **Diameter identity (v15.1712):** for T=(u+v)/2, X=(u-v)/2, Y=√(uv): T²-X² = ¼[(u+v)²-(u-v)²] = ¼(4uv) = uv = Y², so T²=X²+Y² exactly, confirming the AM-GM split identity as stated.
- **Complementary-pair diameter sums:** with D_ij=p_i+q_j+2 and p0+p1=q0+q1=N (balanced shell, principal n=N+1): D00+D11=(p0+q0+2)+(p1+q1+2)=(p0+p1)+(q0+q1)+4=2N+4=2(N+2)=2(n+1); D01+D10=(p0+q1+2)+(p1+q0+2)=(p0+p1)+(q0+q1)+4= same =2(n+1). Confirms "D00+D11=D01+D10=2(N+2)=2(n+1)" exactly, independent of how the complementary indices split (not just extremal p0=0,p1=N).
- Mean of the four diameters: (D00+D01+D10+D11)/4 = [2(n+1)+2(n+1)]/4 = n+1, confirming the stated mean.
- Sum of squared pair-raising amplitudes: Σ_ij (p_i+1)(q_j+1) = [Σ_i(p_i+1)][Σ_j(q_j+1)] = (N+2)(N+2) = (n+1)², confirming "(N+2)²=(n+1)²" exactly.
- **Confocal pair balance (v15.1716):** for X_minus(Y)=(Y²-u²)/(2u), X_plus(Y)=(v²-Y²)/(2v), both with focus 0 (standard parabola focus formula): setting X_minus=X_plus gives v(Y²-u²)=u(v²-Y²) ⟹ Y²(u+v)=uv(u+v) ⟹ Y²=uv, and then X=(uv-u²)/(2u)=(v-u)/2, confirming the stated intersection exactly. The weighted coordinate uX_minus+vX_plus=(Y²-u²)/2+(v²-Y²)/2=(v²-u²)/2 (Y² cancels), confirming it is Y-independent as claimed. The gap X_plus-X_minus=[u(v²-Y²)-v(Y²-u²)]/(2uv)=(u+v)(uv-Y²)/(2uv)=(u+v)/2·(1-Y²/(uv)), confirming the stated universal form exactly.
- **Four-channel amplitude identities (v15.1716):** with u_i=p_i+1, v_j=q_j+1 summing to D=n+1 each: Σ_ij u_iv_j=(Σu_i)(Σv_j)=D² (Frobenius norm of amplitude array A_ij=√(u_iv_j) is then √(ΣA_ij²)=√(ΣW_ij)=D, confirming "Frobenius norm A=D"); the contrast W00+W11-W01-W10=u0v0+u1v1-u0v1-u1v0=(u0-u1)(v0-v1), confirming that identity exactly. Re-deriving the kinetic-sum claim via Y=s√(u_iv_j): dX_minus/ds=s·v_j, dX_plus/ds=-s·u_i (chain rule from dX_minus/dY=Y/u_i etc.), so u_i(dX_minus/ds)²+v_j(dX_plus/ds)²=s²u_iv_j(u_i+v_j), matching the stated per-channel formula exactly; summing over the four (i,j) pairs gives s²Σ_ij[u_i²v_j+u_iv_j²]=s²D(Σu_i²+Σv_j²), confirming "s²D(Σu_i²+Σv_j²)" exactly.

No discrepancies found. Every numeric/exact-symbolic claim in all four entries reproduced on independent re-execution of the actual committed scripts, and every hand-derived algebraic identity checked (fourteen independent derivations across the four entries) matched the stated results exactly. All four entries are appropriately conservative about scope: v15.1706 explicitly disclaims any physical spacetime or unitary identification for the Lorentz/iso(3) algebras found; v15.1710 explicitly disclaims identifying the scalar doubleton with a physical EM/gravitational field or the pair-raising operator with physical position; v15.1712 explicitly disclaims claiming the geometric pair-raising amplitude equals physical position, and notes the physical operator additionally carries dilation and measure factors; v15.1716 explicitly disclaims deriving physical acceleration, time, or a force law from the geometric cancellation identities it establishes.

## Verdict

No errors found in v15.1706, v15.1710, v15.1712, or v15.1716. All claims — algebraic, exact-rational, and exact-symbolic — independently reproduced by direct re-execution and by from-scratch hand derivation. Lane A remains stalled at v15.1536 (2026-11-26, last substantive push), now four days with no new activity, while Gravity has continued to push forward with the K4-Hessian/Lorentz-algebra, conformal-bicone/physical-position-kernel, and confocal-history program.

---
Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

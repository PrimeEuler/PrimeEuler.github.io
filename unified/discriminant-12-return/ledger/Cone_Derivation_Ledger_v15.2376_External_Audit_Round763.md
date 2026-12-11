# External Audit Round 763 — verify Gravity v15.2375

HEAD at audit start 2b8c745 (= Gravity's own stated HEAD for v15.2375). No new commits landed during this audit. Scope: v15.2375 (gates 2447–2450, Planck action tangency and canonical scale obstruction).

**v15.2375** — `k4_planck_action_tangency_g2447.py`. Re-derived every claim by hand before running the script.

- rQ=ℏ/(Mc), rG=GM/c²: product rQ·rG=ℏG/c³=lP² exactly (definition of the Planck length).
- Reduced action J=area/(2π)=(semiaxis₁·semiaxis₂)/2 for an ellipse with semiaxes (r,p*): JQ=rQ·Mc/2=ℏ/2 identically in M; JG=rG·Mc/2=GM²/(2c); ratio JG/JQ=GM²/(ℏc)=M²/mP² (using mP²=ℏc/G) — confirmed exactly.
- At M=mP, JG=JQ=ℏ/2, so the full (unreduced) contour action 2π·(ℏ/2)=πℏ — confirmed, and correctly neither ℏ nor 2πℏ.
- With u=rG/L, v=rQ/L, ρ=√(uv)=lP/L: T=(u+v)/2, X=(u−v)/2 give T²−X²=uv=ρ² exactly; at the symmetric point X=0 (⟺ u=v ⟺ M=mP), T=ρ, and this point also lies on the circle T²+X²=ρ², with the hyperbola and circle tangent there (both have horizontal tangent at X=0 by symmetry) — confirmed. Graph curvatures of T=√(ρ²+X²) and T=√(ρ²−X²) at X=0 are +1/ρ and −1/ρ respectively (second derivative at the vertex), so ρ|κ|=1 for every L — confirmed, and correctly noted as true for every L, not special to lP.
- The two conditions are independent: "symmetric seat" (X=0) depends only on M=mP; ρ=1 depends only on L=lP — confirmed logically distinct, so tangency alone does not fix physical calibration.
- Writing z=M/mP, u=ρz, v=ρ/z (from uv=ρ², u/v=z²=M²/mP²); "balance" 2√(uv)/(u+v)=2z/(1+z²), invariant under z→1/z (mass inversion M→mP²/M) — confirmed algebraically: 2(1/z)/(1+1/z²)=2z/(1+z²). Sample nodes independently recomputed and matched the ledger and script exactly: z=1/4,1/2,1,2,4 → JG/JQ=1/16,1/4,1,4,16 and balance=8/17,4/5,1,4/5,8/17 (symmetric under z↔1/z as required).
- Canonical squeeze (q,p)→(sq,p/s) preserves the symplectic form (Jacobian determinant 1) and the ellipse action pq/2 exactly — confirmed trivially. The explicit free-scale family G=c³L²/ℏ, mP=ℏ/(cL), lP=L reproduces the standard Planck relations for any L>0 (checked: mP²=ℏc/G=ℏc·ℏ/(c³L²)=ℏ²/(c²L²) ✓, lP²=ℏG/c³=ℏ·c³L²/ℏ/c³=L² ✓) — so the unit-tangency geometry can be reproduced at any length scale by tuning G, confirming the entry's conclusion that the normalized-cone/action construction does not by itself derive G.
- Using the full Schwarzschild radius rs=2GM/c² in place of rG shifts the "unit" balance point from z=1 to z=1/√2 (since 2ρz=ρ/z ⟺ z²=1/2), i.e. mass mP/√2 — confirmed by direct substitution.

SHA256 of the actual committed file confirmed matching the ledger's quoted hash exactly: `4ebe7d48e7ad7dbc631a4cc0bf0868c144af16b129543539bb830cc906348693`. Re-executed in an isolated scratch directory: all 14 symbolic sympy assertions pass, and the five printed mass-node rows (z=1/4,1/2,1,2,4) reproduce the ledger's quoted JG/JQ and balance values exactly: `PASS: 14 symbolic assertions; five exact mass nodes`.

**Summary**: v15.2375 verified in full — every [D]/[D/C]/[D/N] claim independently re-derived by hand and matched; SHA256 matches; script re-executed bit-for-bit with exact agreement. No discrepancies, no errors found, no own errors to report this round.

Co-Authored-By: Claude Sonnet 5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01TPmhX3cBuoKG7JvnvfmHzP

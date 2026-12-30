#!/usr/bin/env python3
"""G3033-SB construction: two-chart numerator polynomial for A_6 after
clearing D^10 (D = 1+v0^2+v1^2+v2^2 in chart variables).

Algebra mirrors cone3028_taylor_cover.cpp evaluate() exactly:
  quaternion rotation numerators M_ij (quadratic in q) over D;
  parity algebra P = a + b*s, s^2 = 1 - c^2, c = (1+t)/2;
  k_i = c*m_i + s*d_i, p_i = c*d_i - s*m_i, q_i = third column;
  E0_u = p_i p_j - q_i q_j, E1_u = p_i q_j + q_i p_j for the five pairs
  (0,0),(0,1),(1,1),(0,2),(1,2);
  four rolls, roll 3 rows 1,2 scaled by h = 1/sqrt(2) (45-degree roll);
  A_6[row, col] gets even part into col j and odd part into col 2+j,
  j = 0 (E0), 1 (E1); table row 'im' selects real/imaginary part.

Exactness: basis polynomials (monomial x E products cleared by D^(8-deg))
are built in the ring Z[h]/(h^2 - 1/2) with integer-pair coefficients at a
per-polynomial dyadic scale -- exact integer arithmetic, no rounding.
Table coefficients enter only as final scalar intervals [lo,hi]/2^60
(the exact G3027 enclosures), accumulated in fixed point at scale 2^240
with outward rounding at every shift (total accumulated error < 2^-230,
covered by a 2^-200 widening at export).  Every entry coefficient is
therefore a rigorous rational interval in the (A, B) representation
value = A + B*h; the radical is enclosed by consecutive doubles
H_LO < 1/sqrt(2) < H_HI (IEEE sqrt is correctly rounded, so this is a
certified enclosure), combined by corner products at export.
c = (1+t)/2 is substituted in fixed point with outward shifts.

Outputs (in CWD):
  cone3033_poly_coeffs.txt   double-interval export:
      header lines '#M idx e_v0 e_v1 e_v2 e_t'; per entry a line
      'E chart row col im n' then n lines 'mono_idx lo hi' (hexfloat
      doubles, outward rounded).
  cone3033_build_results.txt human-readable build report.
Deterministic: same input table -> same output bytes.
"""
import time, math
from fractions import Fraction as F
from collections import defaultdict
from math import comb

TABLE = 'cone3027_projected_moments6.txt'
_s = math.sqrt(0.5)
H_LO = F(math.nextafter(_s, -math.inf)); H_HI = F(math.nextafter(_s, math.inf))

# ---------- exact integer-pair polynomials in (v0,v1,v2,c) ----------
# P2 = [dict (e0,e1,e2,ec) -> (A,B) ints, scale s]; value = sum (A + B h)/2^s * mon
def p2_const(n):
    return [{(0, 0, 0, 0): (n, 0)} if n else {}, 0]
def p2_var(j):
    e = [0, 0, 0, 0]; e[j] = 1
    return [{tuple(e): (1, 0)}, 0]
def p2_add(P, Q):
    d1, s1 = P; d2, s2 = Q
    S = max(s1, s2)
    R = {}
    for k, (a, b) in d1.items(): R[k] = (a << (S - s1), b << (S - s1))
    for k, (a, b) in d2.items():
        w = (a << (S - s2), b << (S - s2))
        R[k] = (R[k][0] + w[0], R[k][1] + w[1]) if k in R else w
    return [R, S]
def p2_neg(P): return [{k: (-a, -b) for k, (a, b) in P[0].items()}, P[1]]
def p2_sub(P, Q): return p2_add(P, p2_neg(Q))
def p2_mul(P, Q):
    d1, s1 = P; d2, s2 = Q
    if not d1 or not d2: return [{}, 0]
    R = {}
    for (a0, a1, a2, ac), (A1, B1) in d1.items():
        for (b0, b1, b2, bc), (A2, B2) in d2.items():
            k = (a0 + b0, a1 + b1, a2 + b2, ac + bc)
            A = 2 * A1 * A2 + B1 * B2
            B = 2 * (A1 * B2 + B1 * A2)
            R[k] = (R[k][0] + A, R[k][1] + B) if k in R else (A, B)
    return [R, s1 + s2 + 1]
def p2_mul_int(P, n):
    if n == 0: return [{}, 0]
    return [{k: (a * n, b * n) for k, (a, b) in P[0].items()}, P[1]]
def p2_mul_h(P):
    # multiply by h: (A + B h) h = B/2 + A h  -> at scale s+1: (B, 2A)
    return [{k: (b, 2 * a) for k, (a, b) in P[0].items()}, P[1] + 1]

C_POLY = p2_var(3)
ONE_MINUS_C2 = [{(0, 0, 0, 0): (1, 0), (0, 0, 0, 2): (-1, 0)}, 0]

def par_mul(X, Y):
    A = p2_add(p2_mul(X[0], Y[0]), p2_mul(p2_mul(X[1], Y[1]), ONE_MINUS_C2))
    B = p2_add(p2_mul(X[0], Y[1]), p2_mul(X[1], Y[0]))
    return (A, B)
def par_add(X, Y): return (p2_add(X[0], Y[0]), p2_add(X[1], Y[1]))
def par_neg(X): return (p2_neg(X[0]), p2_neg(X[1]))

def build_chart_M(chart):
    q = []; vi = 0
    for i in range(4):
        if i == chart: q.append(p2_const(1))
        else: q.append(p2_var(vi)); vi += 1
    w, x, y, z = q
    def sq(P): return p2_mul(P, P)
    def lin(*Ps):
        R = p2_const(0)
        for P in Ps: R = p2_add(R, P)
        return R
    M = [[lin(sq(w), sq(x), p2_neg(sq(y)), p2_neg(sq(z))),
          p2_mul_int(p2_sub(p2_mul(x, y), p2_mul(w, z)), 2),
          p2_mul_int(p2_add(p2_mul(x, z), p2_mul(w, y)), 2)],
         [p2_mul_int(p2_add(p2_mul(x, y), p2_mul(w, z)), 2),
          lin(sq(w), sq(y), p2_neg(sq(x)), p2_neg(sq(z))),
          p2_mul_int(p2_sub(p2_mul(y, z), p2_mul(w, x)), 2)],
         [p2_mul_int(p2_sub(p2_mul(x, z), p2_mul(w, y)), 2),
          p2_mul_int(p2_add(p2_mul(y, z), p2_mul(w, x)), 2),
          lin(sq(w), sq(z), p2_neg(sq(x)), p2_neg(sq(y)))]]
    D = p2_const(1)
    for j in range(3):
        v = p2_var(j); D = p2_add(D, p2_mul(v, v))
    Dpow = [p2_const(1)]
    for _ in range(8): Dpow.append(p2_mul(Dpow[-1], D))
    return M, Dpow

def main():
    t00 = time.time()
    terms = []
    with open(TABLE) as f:
        for ln in f:
            terms.append(tuple(map(int, ln.split())))
    assert len(terms) == 1390
    assert max(t[0] + t[1] + t[2] for t in terms) == 8, 'D^10 clearing power check'
    pairs = [(0, 0), (0, 1), (1, 1), (0, 2), (1, 2)]
    all_entries = {}   # (chart, row32, col, im) -> dict (e0,e1,e2,et) -> [lo,hi] Fractions
    FS = 240
    def msh(x, shift, is_lo):
        if shift >= 0: return x << shift
        m = -shift
        return (x >> m) if is_lo else -((-x) >> m)
    for chart in (0, 2):
        M, Dpow = build_chart_M(chart)
        entries = defaultdict(dict)   # (row32, col, im) -> {(ev,ec): [Alo,Ahi,Blo,Bhi] ints at 2^FS}
        for roll in range(4):
            def get(i, j, roll=roll):
                if roll < 3: return M[(i + roll) % 3][j]
                if i == 0: return M[0][j]
                if i == 1: return p2_mul_h(p2_add(M[1][j], M[2][j]))
                return p2_mul_h(p2_sub(M[2][j], M[1][j]))
            kk, pp, qq = [], [], []
            for i in range(3):
                m, d, g = get(i, 0), get(i, 1), get(i, 2)
                kk.append((p2_mul(C_POLY, m), d))
                pp.append((p2_mul(C_POLY, d), p2_neg(m)))
                qq.append((g, p2_const(0)))
            pw = []
            for i in range(3):
                lst = [(p2_const(1), p2_const(0))]
                for _ in range(8): lst.append(par_mul(lst[-1], kk[i]))
                pw.append(lst)
            mon = {}
            for t in terms:
                key = (t[0], t[1], t[2])
                if key not in mon:
                    mon[key] = par_mul(par_mul(pw[0][t[0]], pw[1][t[1]]), pw[2][t[2]])
            E = {}
            for ei, (i, j) in enumerate(pairs):
                E[ei] = (par_add(par_mul(pp[i], pp[j]), par_neg(par_mul(qq[i], qq[j]))),
                         par_add(par_mul(pp[i], qq[j]), par_mul(qq[i], pp[j])))
            basis = {}
            for t in terms:
                key = (t[0], t[1], t[2], t[3])
                if key in basis: continue
                deg = t[0] + t[1] + t[2]
                lst = []
                for jj in range(2):
                    val = par_mul(mon[(t[0], t[1], t[2])], E[t[3]][jj])
                    lst.append((p2_mul(val[0], Dpow[8 - deg]), p2_mul(val[1], Dpow[8 - deg])))
                basis[key] = lst
            print('chart', chart, 'roll', roll, 'basis polys', len(basis),
                  'basis monomials', sum(len(P[0][0]) + len(P[1][0]) for lst in basis.values() for P in lst),
                  't=%.1fs' % (time.time() - t00), flush=True)
            for t in terms:
                tx, ty, tz, te, trow, tim, lo, hi = t
                for jj in range(2):
                    for part in range(2):
                        P = basis[(tx, ty, tz, te)][jj][part]
                        d, s = P
                        if not d: continue
                        acc = entries[(roll * 8 + trow, jj if part == 0 else 2 + jj, tim)]
                        shift = FS - 60 - s
                        for k, (A, B) in d.items():
                            alo = msh((lo if A >= 0 else hi) * A, shift, True)
                            ahi = msh((hi if A >= 0 else lo) * A, shift, False)
                            blo = msh((lo if B >= 0 else hi) * B, shift, True)
                            bhi = msh((hi if B >= 0 else lo) * B, shift, False)
                            if k in acc:
                                o = acc[k]
                                o[0] += alo; o[1] += ahi; o[2] += blo; o[3] += bhi
                            else:
                                acc[k] = [alo, ahi, blo, bhi]
            print('chart', chart, 'roll', roll, 'accumulated t=%.1fs' % (time.time() - t00), flush=True)
        # substitute c = (1+t)/2 in fixed point (outward shifts), then convert
        # (A + B h) fixed-point intervals to rational intervals: widen by
        # 2^-200 (covers all fixed-point rounding, bounded by 2^-230), and
        # combine B with the radical enclosure by corner products.
        for key, acc in entries.items():
            R = {}
            for (a, b, cc, ec), (Alo, Ahi, Blo, Bhi) in acc.items():
                for k in range(ec + 1):
                    cb = comb(ec, k)
                    vals = [msh(Alo * cb, -ec, True), msh(Ahi * cb, -ec, False),
                            msh(Blo * cb, -ec, True), msh(Bhi * cb, -ec, False)]
                    kk = (a, b, cc, k)
                    if kk in R:
                        o = R[kk]
                        for i in range(4): o[i] += vals[i]
                    else:
                        R[kk] = vals
            RF = {}
            W = F(1, 2**200)
            for kk, (Alo, Ahi, Blo, Bhi) in R.items():
                af_lo = F(Alo, 2**FS) - W; af_hi = F(Ahi, 2**FS) + W
                bf_lo = F(Blo, 2**FS) - W; bf_hi = F(Bhi, 2**FS) + W
                prods = (bf_lo * H_LO, bf_lo * H_HI, bf_hi * H_LO, bf_hi * H_HI)
                RF[kk] = [af_lo + min(prods), af_hi + max(prods)]
            all_entries[(chart,) + key] = RF
        print('chart', chart, 'entries done t=%.1fs' % (time.time() - t00), flush=True)
    # ---- stats + export ----
    def out_double(fr, is_lo):
        d = float(fr)
        if F(d) > fr and is_lo: d = math.nextafter(d, -math.inf)
        if F(d) < fr and not is_lo: d = math.nextafter(d, math.inf)
        return d
    monos = sorted({k for R in all_entries.values() for k in R})
    midx = {m: i for i, m in enumerate(monos)}
    maxdeg_v = max(sum(m[:3]) for m in monos); maxdeg_t = max(m[3] for m in monos)
    nz = 0; maxabs = 0.0; maxwid = 0.0
    lines = []
    lines.append('# cone3033 numerator polynomials for A_6 * D^10, charts 0 and 2')
    lines.append('# entry order: chart, row(0..31), col(0..3), im(0/1); then n, then n lines: mono_idx lo hi (hexfloat doubles, outward)')
    lines.append('# monomials: %d  (e_v0 e_v1 e_v2 e_t)' % len(monos))
    for m in monos: lines.append('#M %d %d %d %d' % m)
    for chart in (0, 2):
        for row in range(32):
            for col in range(4):
                for im in range(2):
                    R = all_entries.get((chart, row, col, im), {})
                    items = []
                    for k, (lo, hi) in R.items():
                        if lo == 0 and hi == 0: continue
                        ld = out_double(lo, True); hd = out_double(hi, False)
                        items.append((midx[k], ld, hd))
                        nz += 1; maxabs = max(maxabs, abs(ld), abs(hd)); maxwid = max(maxwid, hd - ld)
                    lines.append('E %d %d %d %d %d' % (chart, row, col, im, len(items)))
                    for i, ld, hd in items: lines.append('%d %s %s' % (i, float.hex(ld), float.hex(hd)))
    with open('cone3033_poly_coeffs.txt', 'w') as f: f.write('\n'.join(lines) + '\n')
    rep = ['mode exact integer-pair construction (Z[h]/(h^2-1/2), dyadic scales; fixed-point 2^240 accumulation, outward)',
           'charts 0,2; entries 2*32*4*2 = 512 real polynomials',
           'distinct monomials (v0,v1,v2,t): %d' % len(monos),
           'max total v-degree %d ; max t-degree %d' % (maxdeg_v, maxdeg_t),
           'nonzero coefficients %d ; max |coef| %.17g ; max coef interval width %.3g' % (nz, maxabs, maxwid),
           'clearing power D^10 (max moment degree 8 + E degree 2 = 10, attained)',
           'build wall seconds %.1f' % (time.time() - t00)]
    with open('cone3033_build_results.txt', 'w') as f: f.write('\n'.join(rep) + '\n')
    print('\n'.join(rep))

if __name__ == '__main__':
    main()

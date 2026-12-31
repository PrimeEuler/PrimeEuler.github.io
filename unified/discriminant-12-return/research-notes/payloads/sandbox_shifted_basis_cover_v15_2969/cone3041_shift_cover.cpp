// G3041-SB (Sandbox stage 2 on G3033-SB): cancellation-preserving cover of
// the sixth-order retarded transfer A_6 via LOCAL TRANSLATION of the exact
// D^10 numerator polynomials deposited in stage 1
// (cone3033_poly_coeffs_pruned.txt; A_6 = P(v,t) / D^10,
//  D = 1+v0^2+v1^2+v2^2; coefficients are midpoint/radius doubles whose
// [mid-rad, mid+rad] intervals contain the exact rational coefficients;
// pruned coefficients are accounted by a per-entry remainder).
//
// Why: stage 1's evaluator ranged the GLOBAL monomials independently per
// box; the expanded numerator has large cancelling coefficients
// (sum |coef*mono| ~ 1e3..1e4 against entry values ~1e-1..1e1), so the
// ranges discarded exactly the cancellation and the evaluator lost to
// G3028's factored Taylor model (R833-verified negative).  Here, per
// anchor box B0 (centre c0, halfwidths w0), every entry polynomial is
// first TRANSLATED into the local basis delta = v - c0 (binomial shifts,
// factorised by variable, G2939-style), so cancellation is resolved in the
// coefficients themselves BEFORE any bounding; only then is the local
// polynomial truncated at total degree K with a certified tail
//   tau_e = sum_{|alpha|>K} (|mid_alpha| + rad_alpha) * prod_j w0_j^alpha_j
// (a sup bound of the dropped part over B0, hence over every sub-box).
// Sub-boxes of B0 are evaluated from the anchor representation by exact
// interval powers of the delta-intervals (same radius form as stage 1,
// but with local coefficients), plus tau_e and the stage-1 prune
// remainder in every entry range.
//
// Shift exactness: the translation is computed in plain doubles on three
// channels per entry: M = shift(mid, signed weights),
// P = shift(|mid|, |weights|), Q = shift(rad, |weights|).  The exact
// shifted coefficient B satisfies
//   |B - M_exact| <= Q            (coefficient interval radii, |weights|)
//   |M_computed - M_exact| <= 2^-36 * P
// (float accumulation over <= ~4*21-term sequential sums per coefficient;
// 2^-36 is ~500x the true gamma factor).  Stored local coefficients are
// therefore mid = M_computed and
//   rad = up( Q*(1+2^-36) + 2^-36*P + 2^-44*(1+|M|) ),
// which rigorously contains B.  Binomial coefficients are exact integers
// in double; centre powers c^m are plain doubles whose relative error
// (<= 20 ulps) is absorbed by the same 2^-36 allowances via P and Q.
//
// The acceptance test is stage 1's verbatim: complex Q,T preconditioner
// proposed from float centre values (modified Gram-Schmidt with
// reorthogonalisation, as G3028); H = Herm(Q* At T), At = D^10 * A_6,
// enclosed with exactly G3028's Hermitian weight pairing and guarded Gram
// norm ceilings for ||Q||, ||T||; if the max row sum e = ||H-I|| < 1 then
// sigma_min(A_6) >= (1-e)/(||Q|| ||T|| max_box D^10) on the whole box,
// minus the uniform 1.2e-9 true-operator remainder (G3027).  A box is
// removed only when this full gain bound exceeds .000377 across the
// frozen slab omega = .00688403902631572 +/- 1e-10 (G3032: feasible
// upper < .0003767).  Reserved boxes: chart 2 only, wholly contained in a
// halfwidth-.03 neighbourhood of a candidate centre (G3037/G3040
// coordinates; see reservedBox).  Reserves are a separate, explicitly
// OPEN category: reserved volume is not excluded volume.
// Scheduling inside each task is volume-first (priority queue, largest
// volume first, deterministic tie-breaks), per handoff item 3.
// Proposals (QR, split scores) use floats; accepted tests carry the
// validated margins above.  No BLAS; libm limited to fabs/sqrt, with
// errors inside the explicit guards.
#include <array>
#include <algorithm>
#include <cmath>
#include <complex>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <sstream>
#include <string>
#include <vector>
#include <queue>
#include <cassert>
#include <cfenv>
#include <limits>
#include <cstdint>
#include <cstdlib>
#include <cstring>
#include <memory>
#include <utility>
#include <omp.h>
using namespace std;
using C = complex<double>;
constexpr double EPSG = 0x1p-40;
static double up(double x) { return nextafter(x, INFINITY); }
static double dn(double x) { return nextafter(x, -INFINITY); }
static double guard(double x, double scale = 0) { return up((x + EPSG * (1 + scale + x)) * (1 + EPSG)); }

// ---------- global polynomial (stage-1 file, verbatim semantics) ----------
struct Mono { int e[4]; };
struct Coef { int m; double mid, rad; };
struct Entry { int row, col, im; double rem = 0; vector<Coef> cs; };
static vector<Mono> monos;                 // 19481, (e_v0 e_v1 e_v2 e_t)
static vector<int> mdeg;                   // total degree per monomial (max 30: v-deg 20 + t-deg 10)
static int MAXD = 0;
static vector<Entry> entries[2];           // chart 0 -> [0], chart 2 -> [1]
static int maxE[4] = {0, 0, 0, 0};
static int idx4[21][21][21][11];

static bool load(const char* path) {
    ifstream f(path); if (!f) return false;
    string ln;
    while (getline(f, ln)) {
        if (ln.rfind("#M ", 0) == 0) {
            istringstream s(ln.substr(3)); Mono m; s >> m.e[0] >> m.e[1] >> m.e[2] >> m.e[3];
            monos.push_back(m);
            for (int j = 0; j < 4; j++) maxE[j] = max(maxE[j], m.e[j]);
        } else if (ln.rfind("E ", 0) == 0) {
            istringstream s(ln.substr(2)); int chart, row, col, im, n;
            s >> chart >> row >> col >> im >> n;
            string rems; double rem = 0;
            if (s >> rems) rem = strtod(rems.c_str(), nullptr);
            int ci = (chart == 2) ? 1 : 0;
            entries[ci].push_back(Entry());
            Entry& cur = entries[ci].back();
            cur.row = row; cur.col = col; cur.im = im; cur.rem = rem;
            cur.cs.reserve(n);
            for (int i = 0; i < n; i++) {
                string cl; getline(f, cl); istringstream cs(cl);
                Coef c; string ms, rs; cs >> c.m >> ms >> rs;
                c.mid = strtod(ms.c_str(), nullptr); c.rad = strtod(rs.c_str(), nullptr);
                cur.cs.push_back(c);
            }
        }
    }
    mdeg.assign(monos.size(), 0);
    memset(idx4, -1, sizeof idx4);
    for (int i = 0; i < (int)monos.size(); i++) {
        mdeg[i] = monos[i].e[0] + monos[i].e[1] + monos[i].e[2] + monos[i].e[3];
        MAXD = max(MAXD, mdeg[i]);
        idx4[monos[i].e[0]][monos[i].e[1]][monos[i].e[2]][monos[i].e[3]] = i;
    }
    return true;
}

// ---------- binomial coefficients (exact integers in double) ----------
static double BINOM[32][32];
static void initBinom() {
    for (int n = 0; n < 32; n++) {
        BINOM[n][0] = BINOM[n][n] = 1;
        for (int k = 1; k < n; k++) BINOM[n][k] = BINOM[n - 1][k - 1] + BINOM[n - 1][k];
    }
}

// ---------- shift lines: for var j, monomials grouped by other exps ----------
struct Line { vector<int> idx; };          // mono indices, sorted by e_j asc
static vector<Line> lines[4];
static void buildLines() {
    for (int j = 0; j < 4; j++) {
        // key: the other three exponents packed
        vector<array<int, 5>> items;        // (o0,o1,o2, e_j, monoIdx) with o = others in order
        for (int i = 0; i < (int)monos.size(); i++) {
            array<int, 5> it{}; int t = 0;
            for (int k = 0; k < 4; k++) if (k != j) it[t++] = monos[i].e[k];
            it[3] = monos[i].e[j]; it[4] = i;
            items.push_back(it);
        }
        sort(items.begin(), items.end());
        Line cur; array<int, 3> prev = {-1, -1, -1};
        for (auto& it : items) {
            array<int, 3> key = {it[0], it[1], it[2]};
            if (key != prev && !cur.idx.empty()) { lines[j].push_back(move(cur)); cur = Line(); }
            prev = key; cur.idx.push_back(it[4]);
        }
        if (!cur.idx.empty()) lines[j].push_back(move(cur));
    }
}

// ---------- anchor: local representation of one chart on one box ----------
struct LCoef { int m; double mid, rad; };
struct Anchor {
    int ci = 0;
    double c0[4] = {0, 0, 0, 0}, w0[4] = {1, 1, 1, 1};
    int K = 30;
    vector<LCoef> cs[512];                 // by slot (row*4+col)*2+im
    double tau[512] = {}, rem[512] = {};
    vector<int> active;                    // slots with any content/error
    vector<int> used;                      // union of kept monomial indices
    vector<double> monoUse;                // per used monomial: sum |mid|+rad
    // degree 1..2 monomials (used positions) and their coefficients by
    // monomial, for the contract-first Hermitian test
    vector<int> deg2pos;
    vector<vector<pair<int, double>>> deg2coef;   // per deg2pos: (slot, coef)
    double buildSec = 0;
    int maxTauSlot = -1; double maxTau = 0;
};
static int slotOf(const Entry& e) { return (e.row * 4 + e.col) * 2 + e.im; }

// Translate one entry's three channels from the global basis to the
// local basis at centre c (delta = v - c).  Dense scratch arrays are
// indexed by monomial index.  ch: 0 = M (signed weights),
// 1 = P (|mid|, |weights|), 2 = Q (rad, |weights|).
static void shiftChannel(const Entry& e, const double c[4], int ch,
                         vector<double>& A, vector<double>& B) {
    fill(A.begin(), A.end(), 0.0);
    for (auto& cf : e.cs) {
        if (ch == 0) A[cf.m] = cf.mid;
        else if (ch == 1) A[cf.m] = fabs(cf.mid);
        else A[cf.m] = cf.rad;
    }
    double pw[4][32], pa[4][32];
    for (int j = 0; j < 4; j++) {
        pw[j][0] = 1; pa[j][0] = 1;
        for (int m = 1; m <= maxE[j]; m++) { pw[j][m] = pw[j][m - 1] * c[j]; pa[j][m] = pa[j][m - 1] * fabs(c[j]); }
    }
    for (int j = 0; j < 4; j++) {
        fill(B.begin(), B.end(), 0.0);
        const double* P = (ch == 0) ? pw[j] : pa[j];
        for (auto& ln : lines[j]) {
            int L = (int)ln.idx.size();
            // line values x_k, k = e_j = 0..L-1 (lines are complete:
            // the monomial set is downward closed in every variable)
            for (int m = 0; m < L; m++) {
                double s = 0;
                for (int k = m; k < L; k++) {
                    double x = A[ln.idx[k]];
                    if (x != 0) s += x * BINOM[k][m] * P[k - m];
                }
                B[ln.idx[m]] = s;
            }
        }
        A.swap(B);
    }
}

static double TAU_BUDGET = 1e-5;
// Anchor subdivision screen: an anchor whose (rigorous) max entry tail
// exceeds TAU_ACCEPT is subdivided; boxes not yet inside a refined
// sub-anchor keep using the loose ancestor anchor (sound, just weak).
static double TAU_ACCEPT = 2e-4;
static const int KLADDER[] = {2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30};

// ---------- local division by Dloc^10 ----------
// A_6 = P / D^10 pointwise.  After shifting P to the anchor centre c0,
// we divide the local series by Dloc(delta)^10, Dloc(delta) =
// D(c0+delta) = d0 + sum_j 2 c0_j delta_j + sum_j delta_j^2 (v-vars
// only; D does not involve t), as ten staged divisions by the degree-2
// polynomial Dloc (6 nonconstant taps).  Each stage chooses quotient
// coefficients (plain doubles) by the exact recurrence; the stage
// residual on the global monomial set is rounding-level and is bounded
// explicitly, as is the part of each stage's residual supported outside
// the global set (factored weighted sums; kernel v-degree <= 2, so only
// quotient monomials of v-degree > 18 contribute).  The genuine
// coefficient-radius uncertainty of P is NOT pushed through the staged
// bound (that would amplify it by ~d0^9); it is accounted directly:
// |delta P(delta)| <= sum_alpha rad_alpha * W(alpha) over the anchor
// box, and D^10 >= 1 pointwise.  The stored local coefficients are
// therefore A_6's own Taylor coefficients at c0 (cancellation between
// grad P and A_6 grad D^10 restored), with entry error
//   tau(K) = PradWsum + 2^-30 * PmidWsum
//            + DlocWsum^9 * sum_stages stageTail
//            + DlocWsum^10 * sum_{|gamma|>K} |Q_gamma| W(gamma),
// a rigorous sup bound over the anchor box of |A_6 - Q_stored| for the
// stored truncation at total degree K.  The H test then runs on A_6
// directly; no max-box D^10 division is needed.
static vector<int> graded;                 // monomial indices by (degree, idx)
static vector<int> tapStart;               // per monomial: start in tap arrays
static vector<array<int, 2>> taps;         // (tap id 0..5, gamma monomial idx)
static void buildTaps() {
    int M = monos.size();
    graded.resize(M);
    for (int i = 0; i < M; i++) graded[i] = i;
    sort(graded.begin(), graded.end(), [&](int a, int b) {
        return mdeg[a] != mdeg[b] ? mdeg[a] < mdeg[b] : a < b;
    });
    tapStart.assign(M + 1, 0);
    vector<array<int, 2>> tmp;
    for (int a = 0; a < M; a++) {
        tapStart[a] = (int)tmp.size();
        const Mono& mn = monos[a];
        for (int t = 0; t < 6; t++) {
            int j = t % 3, st = (t < 3) ? 1 : 2;
            if (mn.e[j] < st) continue;
            int g[4] = {mn.e[0], mn.e[1], mn.e[2], mn.e[3]};
            g[j] -= st;
            int gi = idx4[g[0]][g[1]][g[2]][g[3]];
            if (gi >= 0) tmp.push_back({t, gi});
        }
    }
    tapStart[M] = (int)tmp.size();
    taps = move(tmp);
}

static Anchor buildAnchor(int ci, const double c[4], const double w[4]) {
    double t0 = omp_get_wtime();
    Anchor an; an.ci = ci;
    for (int j = 0; j < 4; j++) { an.c0[j] = c[j]; an.w0[j] = w[j]; }
    int M = monos.size();
    vector<double> A(M), B(M), Mc(M), Pc(M), Qc(M);
    // per-monomial tail weights prod_j w_j^e_j
    vector<double> wp(M);
    for (int i = 0; i < M; i++) {
        double p = 1;
        for (int j = 0; j < 4; j++) { double q = 1; for (int k = 0; k < monos[i].e[j]; k++) q *= w[j]; p *= q; }
        wp[i] = p;
    }
    // min of D^10 over the anchor box (D = 1+|v|^2): P-space error
    // terms enter A_6 divided by D^10(delta) >= dmin10.
    double dmin = 1;
    for (int j = 0; j < 3; j++) {
        double lo = c[j] - w[j], hi = c[j] + w[j];
        double ms = (lo <= 0 && 0 <= hi) ? 0.0 : dn(min(lo * lo, hi * hi));
        dmin = dn(dmin + ms);
    }
    double dmin10 = 1; for (int i = 0; i < 10; i++) dmin10 = dn(dmin10 * dmin);
    // Dloc coefficients: tap layout 0..5 = e_0,e_1,e_2,2e_0,2e_1,2e_2
    // plus constant dl0.  dlmid[1..3] = 2 c0_j (exact), dlmid[4..6] = 1.
    double d0 = 1 + c[0] * c[0] + c[1] * c[1] + c[2] * c[2];
    double dl0rad = 0x1p-40 * (1 + d0);
    double dlmid[6], dlrad[6];
    for (int j = 0; j < 3; j++) { dlmid[j] = 2 * c[j]; dlrad[j] = 0; dlmid[3 + j] = 1; dlrad[3 + j] = 0; }
    // W of the Dloc support monomials
    double dlW[7];
    dlW[0] = 1;
    for (int j = 0; j < 3; j++) { dlW[1 + j] = w[j]; dlW[4 + j] = w[j] * w[j]; }
    double dlWsum = (d0 + dl0rad) * dlW[0];
    for (int t = 0; t < 6; t++) dlWsum += (fabs(dlmid[t]) + dlrad[t]) * dlW[1 + t];
    dlWsum = up(dlWsum);
    double dlW9 = 1; for (int i = 0; i < 9; i++) dlW9 = up(dlW9 * dlWsum);
    double dlW10 = up(dlW9 * dlWsum);
    double phShift = 0, phDiv = 0, phStore = 0; (void)phShift; (void)phDiv; (void)phStore;
    // per-entry division results
    struct Div {
        vector<double> q;                  // dense A_6 coefficients (rad 0)
        double cbase = 0;                  // K-independent tail part
        double qb[31] = {};               // sum_{|alpha|=d} |Q_alpha| W(alpha)
        double rem = 0;
        double dbgPrad = 0, dbgPmid = 0, dbgStage = 0, dbgQvd18 = 0;
    };
    vector<Div> divs(512);
    vector<char> present(512, 0);
    vector<double> cur(M), nxt(M);
    for (auto& e : entries[ci]) {
        int s = slotOf(e); present[s] = 1;
        double tph = omp_get_wtime();
        shiftChannel(e, c, 0, Mc, B);
        shiftChannel(e, c, 1, Pc, B);
        shiftChannel(e, c, 2, Qc, B);
        phShift += omp_get_wtime() - tph; tph = omp_get_wtime();
        double pradW = 0, pmidW = 0;
        for (int i = 0; i < M; i++) {
            double rad = up(Qc[i] * (1 + 0x1p-36) + 0x1p-36 * Pc[i] + 0x1p-44 * (1 + fabs(Mc[i])));
            cur[i] = Mc[i];
            pradW += rad * wp[i];
            pmidW += fabs(Mc[i]) * wp[i];
            Qc[i] = rad;                   // reuse Qc as the radius array (stage 0 only via pradW)
        }
        // ten staged divisions by Dloc (values only; radii accounted
        // separately through pradW, see header comment)
        double stageSum = 0, qvdTot = 0;
        for (int stage = 0; stage < 10; stage++) {
            fill(nxt.begin(), nxt.end(), 0.0);
            double stageTail = 0, qvd18 = 0;
            for (int ai = 0; ai < M; ai++) {
                int a = graded[ai];
                double smid = cur[a], aacc = fabs(cur[a]);
                for (int t = tapStart[a]; t < tapStart[a + 1]; t++) {
                    int tp = taps[t][0], g = taps[t][1];
                    smid -= dlmid[tp] * nxt[g];
                    aacc += fabs(dlmid[tp]) * fabs(nxt[g]);
                }
                double srad = 0x1p-40 * aacc + 0x1p-48 * (1 + fabs(smid));
                double qv = smid / d0;
                nxt[a] = qv;
                double resid = up(fabs(smid - d0 * qv) + srad + dl0rad * fabs(qv)) * (1 + 0x1p-36) + 0x1p-46;
                stageTail += resid * wp[a];
                int vd = monos[a].e[0] + monos[a].e[1] + monos[a].e[2];
                if (vd > 18) qvd18 += fabs(qv) * wp[a];
            }
            stageTail = up(stageTail + up(dlWsum * qvd18));
            stageSum += stageTail; qvdTot += qvd18;
            cur.swap(nxt);
        }
        phDiv += omp_get_wtime() - tph;
        Div& dv = divs[s];
        dv.q = cur;
        dv.rem = e.rem;
        dv.dbgPrad = pradW; dv.dbgPmid = pmidW; dv.dbgStage = stageSum; dv.dbgQvd18 = qvdTot;
        dv.cbase = up(pradW + 0x1p-30 * pmidW + up(dlW9 * stageSum));
        for (int i = 0; i < M; i++) dv.qb[mdeg[i]] += fabs(cur[i]) * wp[i];
    }
    // choose smallest ladder K with every entry's tail(K) <= TAU_BUDGET;
    // all tail terms are P-space suprema, divided by dmin10 for A_6.
    auto tailAt = [&](const Div& dv, int K) {
        double tt = 0; for (int d = K + 1; d <= MAXD; d++) tt += dv.qb[d];
        return up(up(dv.cbase + up(dlW10 * tt)) / dmin10);
    };
    int chosen = MAXD;
    for (int k : KLADDER) {
        if (k >= MAXD) break;
        double mx = 0;
        for (int s = 0; s < 512; s++) if (present[s]) mx = max(mx, tailAt(divs[s], k));
        if (mx <= TAU_BUDGET) { chosen = k; break; }
    }
    // An anchor that will be refined anyway (tail over the accept
    // screen) is only ever used loosely: cap its stored degree at 16
    // and recompute the (larger, still rigorous) tail at that degree.
    {
        double mx = 0;
        for (int s = 0; s < 512; s++) if (present[s]) mx = max(mx, tailAt(divs[s], chosen));
        if (mx > TAU_ACCEPT && chosen > 16) chosen = 16;
    }
    an.K = chosen;
    vector<char> usedMark(M, 0);
    for (int s = 0; s < 512; s++) if (present[s]) {
        double tt = tailAt(divs[s], chosen);
        an.tau[s] = guard(tt, tt); an.rem[s] = up(divs[s].rem / dmin10);
        if (tt > an.maxTau) { an.maxTau = tt; an.maxTauSlot = s; }
        for (int i = 0; i < M; i++) if (mdeg[i] <= chosen && divs[s].q[i] != 0) {
            an.cs[s].push_back({i, divs[s].q[i], 0.0});
            usedMark[i] = 1;
        }
        if (!an.cs[s].empty() || an.tau[s] > 0 || an.rem[s] > 0) an.active.push_back(s);
    }
    for (int i = 0; i < M; i++) if (usedMark[i]) an.used.push_back(i);
    an.monoUse.assign(an.used.size(), 0);
    {
        vector<int> pos(M, -1);
        for (int i = 0; i < (int)an.used.size(); i++) pos[an.used[i]] = i;
        // remap stored coefficient monomial indices to used-list positions
        for (int s : an.active) for (auto& lc : an.cs[s]) {
            an.monoUse[pos[lc.m]] += fabs(lc.mid) + lc.rad;
            lc.m = pos[lc.m];
        }
    }
    // degree 1..2 structure for the contract-first test
    {
        vector<int> pmap(an.used.size(), -1);
        for (int u = 0; u < (int)an.used.size(); u++) {
            int dg = mdeg[an.used[u]];
            if (dg >= 1 && dg <= 2) { pmap[u] = (int)an.deg2pos.size(); an.deg2pos.push_back(u); }
        }
        an.deg2coef.assign(an.deg2pos.size(), {});
        for (int s : an.active) for (auto& lc : an.cs[s]) {
            int p = pmap[lc.m];
            if (p >= 0) an.deg2coef[p].push_back({s, lc.mid});
        }
    }
    phStore = omp_get_wtime() - t0 - phShift - phDiv;
    an.buildSec = omp_get_wtime() - t0;
    if (getenv("ANCHOR_PROFILE"))
        cerr << "profile shift " << phShift << " div " << phDiv << " store " << phStore << " total " << an.buildSec << endl;
    if (getenv("ANCHOR_DEBUG")) {
        cerr << "anchor chart " << (ci ? 2 : 0) << " c " << c[0] << " " << c[1] << " " << c[2] << " " << c[3]
             << " w " << w[0] << " " << w[1] << " " << w[2] << " " << w[3]
             << " K " << an.K << " maxTau " << an.maxTau << " used " << an.used.size()
             << " dlWsum " << dlWsum << " dlW9 " << dlW9 << " dmin10 " << dmin10 << endl;
        int ws = an.maxTauSlot;
        if (ws >= 0 && present[ws])
            cerr << "  worst slot " << ws << " pradW " << divs[ws].dbgPrad << " pmidW " << divs[ws].dbgPmid
                 << " stageSum " << divs[ws].dbgStage << " qvd18tot " << divs[ws].dbgQvd18 << " dlW9*stage " << dlW9 * divs[ws].dbgStage
                 << " cbase " << divs[ws].cbase << endl;
    }
    return an;
}

// ---------- anchor tree: lazy subdivision until the tail screen passes ----------
struct Box { array<double, 4> c, w; int chart, depth; };
struct AnchorTree {
    Box root;
    int ci = 0;
    unique_ptr<Anchor> a0;
    unique_ptr<Anchor> a1[16];
    unique_ptr<Anchor> a2[256];
    bool refined0 = false, refined1[16] = {};
    double buildSec = 0; int nBuilt = 0;
    void init(const Box& r) {
        root = r; ci = (r.chart == 2) ? 1 : 0;
        double cc[4], ww[4];
        for (int j = 0; j < 4; j++) { cc[j] = r.c[j]; ww[j] = r.w[j]; }
        a0.reset(new Anchor(buildAnchor(ci, cc, ww)));
        buildSec += a0->buildSec; nBuilt++;
        refined0 = a0->maxTau > TAU_ACCEPT;
    }
    // sub-anchor box at level L (1 or 2) and index idx (bits per var)
    Box subBox(int L, int idx) const {
        Box b = root;
        for (int j = 0; j < 4; j++) {
            int sh = (3 - j) * (L == 1 ? 1 : 2);
            int q = (idx >> sh) & (L == 1 ? 1 : 3);
            double wL = root.w[j] / (L == 1 ? 2 : 4);
            b.c[j] = root.c[j] + (L == 1 ? (q ? wL : -wL) : (2 * q - 3) * wL / 2);
            b.w[j] = wL;
        }
        b.depth = root.depth + 4 * L;
        return b;
    }
    Anchor& buildSub(int L, int idx) {
        Box sb = subBox(L, idx);
        double cc[4], ww[4];
        for (int j = 0; j < 4; j++) { cc[j] = sb.c[j]; ww[j] = sb.w[j]; }
        Anchor an = buildAnchor(ci, cc, ww);
        buildSec += an.buildSec; nBuilt++;
        if (L == 1) { a1[idx].reset(new Anchor(std::move(an))); refined1[idx] = a1[idx]->maxTau > TAU_ACCEPT; return *a1[idx]; }
        a2[idx].reset(new Anchor(std::move(an))); return *a2[idx];
    }
    int idxAt(const Box& b, int L) const {
        int idx = 0;
        for (int j = 0; j < 4; j++) {
            double t = (b.c[j] - (root.c[j] - root.w[j])) / (2 * root.w[j]); // in [0,1)
            int q = (L == 1) ? (t >= 0.5 ? 1 : 0) : min(3, (int)(t * 4));
            idx |= q << ((3 - j) * (L == 1 ? 1 : 2));
        }
        return idx;
    }
    // anchor for a test box with per-variable relative depths arel
    const Anchor& get(const Box& b, const array<int, 4>& arel) {
        int mn = min(min(arel[0], arel[1]), min(arel[2], arel[3]));
        if (!refined0 || mn < 1) return *a0;
        int i1 = idxAt(b, 1);
        if (!a1[i1]) {
            if (nBuilt >= 96) return *a0;
            buildSub(1, i1);
        }
        if (!refined1[i1] || mn < 2) return *a1[i1];
        int i2 = idxAt(b, 2);
        if (!a2[i2]) {
            if (nBuilt >= 96) return *a1[i1];
            buildSub(2, i2);
        }
        return *a2[i2];
    }
};

// ---------- box evaluation from an anchor (stage-1 formulas, local data) ----------
struct Scratch {
    vector<array<double, 2>> pw[4];
    vector<array<double, 2>> mr;
    vector<double> mc, mabs, mrad;
    array<double, 2> er[32][4][2];
    double ec[32][4][2];
    double r3[32][4][2];                   // degree>=3 range part per entry
    double mag2[32][4][2];                 // sum_{1<=deg<=2} |Q| mabs per entry
    double magA[32][4][2];                 // sum_all |Q| mabs per entry
    int maxKeptE[4] = {0, 0, 0, 0};
};
static void prep(Scratch& S, const Anchor& an, const Box& b) {
    double dlo[4], dhi[4], dc[4];
    for (int j = 0; j < 4; j++) {
        dlo[j] = b.c[j] - an.c0[j] - b.w[j];
        dhi[j] = b.c[j] - an.c0[j] + b.w[j];
        dc[j] = b.c[j] - an.c0[j];
        S.maxKeptE[j] = 0;
    }
    for (int m : an.used) for (int j = 0; j < 4; j++) S.maxKeptE[j] = max(S.maxKeptE[j], monos[m].e[j]);
    for (int j = 0; j < 4; j++) {
        S.pw[j].assign(S.maxKeptE[j] + 1, {1, 1});
        for (int e = 1; e <= S.maxKeptE[j]; e++) {
            double a = S.pw[j][e - 1][0], bb = S.pw[j][e - 1][1];
            double p1 = a * dlo[j], p2 = a * dhi[j], p3 = bb * dlo[j], p4 = bb * dhi[j];
            S.pw[j][e] = {dn(min(min(p1, p2), min(p3, p4))), up(max(max(p1, p2), max(p3, p4)))};
        }
    }
    int U = an.used.size();
    S.mr.assign(U, {0, 0}); S.mc.assign(U, 0); S.mabs.assign(U, 0); S.mrad.assign(U, 0);
    double cpw[4][64];
    for (int j = 0; j < 4; j++) { cpw[j][0] = 1; for (int e = 1; e <= S.maxKeptE[j]; e++) cpw[j][e] = cpw[j][e - 1] * dc[j]; }
    for (int u = 0; u < U; u++) {
        const Mono& mn = monos[an.used[u]];
        double lo = 1, hi = 1, cv = 1;
        for (int j = 0; j < 4; j++) {
            auto& pr = S.pw[j][mn.e[j]];
            double nlo = min(min(lo * pr[0], lo * pr[1]), min(hi * pr[0], hi * pr[1]));
            double nhi = max(max(lo * pr[0], lo * pr[1]), max(hi * pr[0], hi * pr[1]));
            lo = dn(nlo); hi = up(nhi);
            cv *= cpw[j][mn.e[j]];
        }
        S.mr[u] = {lo, hi}; S.mc[u] = cv;
        S.mabs[u] = max(fabs(lo), fabs(hi));
        S.mrad[u] = max(fabs(hi - cv), fabs(lo - cv));
    }
}
static void evalEntries(Scratch& S, const Anchor& an) {
    for (int r = 0; r < 32; r++) for (int c = 0; c < 4; c++) for (int i = 0; i < 2; i++) {
        S.er[r][c][i] = {0, 0}; S.ec[r][c][i] = 0; S.r3[r][c][i] = 0; S.mag2[r][c][i] = 0; S.magA[r][c][i] = 0;
    }
    for (int s : an.active) {
        int row = s / 8, col = (s / 2) % 4, im = s % 2;
        double cen = 0, R = 0, mag = 0, r3 = 0, m2 = 0;
        for (auto& cf : an.cs[s]) {
            cen += cf.mid * S.mc[cf.m];
            double term = cf.rad * S.mabs[cf.m] + fabs(cf.mid) * S.mrad[cf.m];
            R += term;
            mag += fabs(cf.mid) * S.mabs[cf.m];
            int dg = mdeg[an.used[cf.m]];
            if (dg >= 3) r3 += term;
            else if (dg >= 1) m2 += fabs(cf.mid) * S.mabs[cf.m];
        }
        double g = up(0x1p-38 * (1 + mag + R)) + guard(an.rem[s], an.rem[s]) + guard(an.tau[s], an.tau[s]);
        S.er[row][col][im] = {dn(cen - R - g), up(cen + R + g)};
        S.ec[row][col][im] = cen;
        S.r3[row][col][im] = r3;
        S.mag2[row][col][im] = m2;
        S.magA[row][col][im] = mag;
    }
    // Slots in an.active with no kept coefficients are handled by the
    // loop above (cen = R = 0, range = tau/rem guards).  Slots absent
    // from the anchor are exactly zero polynomials.
}

// ---------- preconditioner + Hermitian test (stage 1 verbatim) ----------
static bool qr(C Q[32][4], C T[4][4], const Scratch& S) {
    for (int j = 0; j < 4; j++) {
        for (int i = 0; i < 32; i++) Q[i][j] = C(S.ec[i][j][0], S.ec[i][j][1]);
        for (int k = 0; k < 4; k++) T[k][j] = (k == j) ? 1 : 0;
        for (int pass = 0; pass < 2; pass++) for (int i = 0; i < j; i++) {
            C p = 0; for (int k = 0; k < 32; k++) p += conj(Q[k][i]) * Q[k][j];
            for (int k = 0; k < 32; k++) Q[k][j] -= p * Q[k][i];
            for (int k = 0; k < 4; k++) T[k][j] -= p * T[k][i];
        }
        double n = 0; for (int k = 0; k < 32; k++) n += norm(Q[k][j]);
        n = sqrt(n); if (!(n > 1e-14) || !isfinite(n)) return false;
        for (int k = 0; k < 32; k++) Q[k][j] /= n;
        for (int k = 0; k < 4; k++) T[k][j] /= n;
    }
    return true;
}
template<int H> static double spec(const C (&M)[H][4]) {
    double rr[4]{}, tr = 0;
    for (int i = 0; i < 4; i++) for (int j = i; j < 4; j++) {
        C z = 0; double a = 0;
        for (int k = 0; k < H; k++) { C v = conj(M[k][i]) * M[k][j]; z += v; a += abs(M[k][i]) * abs(M[k][j]); }
        double v = guard(abs(z), a); rr[i] += v; if (i != j) rr[j] += v; else tr += v;
    }
    return guard(sqrt(guard(min(tr, *max_element(rr, rr + 4)))));
}
static double lowerBound(const Anchor& an, const Box& b, Scratch& S, array<double, 4>& score, double& errOut) {
    prep(S, an, b);
    evalEntries(S, an);
    C Q[32][4]{}, T[4][4]{};
    if (!qr(Q, T, S)) { errOut = INFINITY; return 0; }
    // entries are A_6 itself (local quotient series); no D^10 factor.
    // Contract-first Hermitian test (G3028's structure): the degree<=2
    // Taylor coefficients are contracted with the preconditioner weights
    // BEFORE absolute values, so the dominant linear term cancels across
    // the 128 Hermitian terms; degrees >= 3 and the tau/rem entry errors
    // are bounded at entry level.
    double E[4][4]{};
    score.fill(0);
    int P2 = (int)an.deg2pos.size();
    for (int i = 0; i < 4; i++) for (int j = i; j < 4; j++) {
        C Wc[32][4][2]; double Wa[32][4][2];
        for (int k = 0; k < 32; k++) for (int l = 0; l < 4; l++) {
            C a = conj(Q[k][i]) * T[l][j] * 0.5, bb = Q[k][j] * conj(T[l][i]) * 0.5;
            Wc[k][l][0] = a + bb; Wc[k][l][1] = C(0, 1) * (a - bb);
            double aw = abs(Q[k][i]) * abs(T[l][j]) * 0.5 + abs(Q[k][j]) * abs(T[l][i]) * 0.5;
            Wa[k][l][0] = Wa[k][l][1] = aw;
        }
        C cen = 0; double rad = 0, mag = 0;
        for (int k = 0; k < 32; k++) for (int l = 0; l < 4; l++) for (int d = 0; d < 2; d++) {
            int sl = (k * 4 + l) * 2 + d;
            double ee = S.r3[k][l][d] + an.tau[sl] + an.rem[sl];
            cen += Wc[k][l][d] * S.ec[k][l][d];
            rad += guard(abs(Wc[k][l][d]), Wa[k][l][d]) * guard(ee, fabs(S.ec[k][l][d]));
            mag += Wa[k][l][d] * (S.magA[k][l][d] + an.tau[sl] + an.rem[sl]);
        }
        for (int p = 0; p < P2; p++) {
            C m = 0; double ma = 0;
            for (auto& pr : an.deg2coef[p]) {
                int sl = pr.first;
                int k = sl / 8, l = (sl / 2) % 4, d = sl % 2;
                m += Wc[k][l][d] * pr.second;
                ma += Wa[k][l][d] * fabs(pr.second);
            }
            rad += guard(abs(m), ma) * S.mrad[an.deg2pos[p]];
            if (mdeg[an.used[an.deg2pos[p]]] == 1) {
                const Mono& mn = monos[an.used[an.deg2pos[p]]];
                int jj = mn.e[0] ? 0 : mn.e[1] ? 1 : mn.e[2] ? 2 : 3;
                // width-weighted first-order contribution (G3028's
                // scaled-coordinate score): |M^{e_j}| * w_j of the box
                score[jj] += abs(m) * b.w[jj];
            }
        }
        double dev = (i == j) ? abs(cen - 1.0) : abs(cen);
        E[i][j] = E[j][i] = up((dev + rad + 0x1p-35 * (1 + dev + rad + mag)) * (1 + 0x1p-35));
    }
    double err = 0;
    for (int i = 0; i < 4; i++) { double s = 0; for (int j = 0; j < 4; j++) s += E[i][j]; err = max(err, guard(s)); }
    errOut = err;
    if (err >= 1) return 0;
    double den = guard(spec(Q) * spec(T));
    double v = (1 - err) / den;
    return max(0., dn(v * (1 - EPSG) - 1.2e-9));
}

// ---------- reserves (G3037/G3040 coordinates; explicitly OPEN) ----------
static double target = .000377, hr = .03;
static bool reservedBox(const Box& b) {
    if (b.chart != 2) return false;
    // aligned (G3037 face branch) and separated (G3040 canonical chart-2
    // image of the G3039 homogeneous collar centre, 2^-160 intervals
    // approx as shown).  Halfwidth .03 as in G3028/G3033.
    double cen[2][4] = {{.07957169249, -.07716614991, -.89663429039, 1.},
                        {-.03992269345652078, -.11944161553886179, .9222907314172841, .9117158202393219}};
    for (int k = 0; k < 2; k++) {
        bool ok = true;
        for (int j = 0; j < 4; j++) if (guard(fabs(b.c[j] - cen[k][j]) + b.w[j]) > hr) ok = false;
        if (ok) return true;
    }
    return false;
}
static Box childBox(Box b, int j, int s) { b.depth++; b.w[j] *= .5; b.c[j] += s * b.w[j]; return b; }

// ---------- volume-first exploration within one anchor ----------
struct Res {
    uint64_t tested = 0, pass = 0, reserve = 0, open = 0;
    array<uint64_t, 61> yes{}, no{}, hold{};
    double low = INFINITY; vector<Box> frontier;
    vector<Box> passed;                    // only filled when PASS_DUMP is set
};
struct QItem {
    Box b; array<double, 4> score{}; array<int, 4> arel{};
    double est = INFINITY;                 // parent's H error (best-first key)
};
static double boxVol(const Box& b) { return ldexp(1.0, -b.depth); }
struct QCmp {
    // best-first: smallest inherited error estimate first (promising
    // branches deepen first); ties broken by larger volume, then
    // deterministic box order.  (Pure volume-first order was tried
    // first and burned the whole cap on shallow boxes: at cap 300 from
    // depth-6 roots it reaches only depth ~14, where nothing passes.)
    bool operator()(const QItem& a, const QItem& b) const {
        if (a.est != b.est) return a.est > b.est;
        double va = boxVol(a.b), vb = boxVol(b.b);
        if (va != vb) return va < vb;
        if (a.b.depth != b.b.depth) return a.b.depth > b.b.depth;
        for (int j = 0; j < 4; j++) if (a.b.c[j] != b.b.c[j]) return a.b.c[j] > b.b.c[j];
        for (int j = 0; j < 4; j++) if (a.b.w[j] != b.b.w[j]) return a.b.w[j] > b.b.w[j];
        return false;
    }
};
static void explore(AnchorTree& tree, const Box& root, const array<int, 4>& arel0, Res& r, uint64_t cap, int md, Scratch& S) {
    priority_queue<QItem, vector<QItem>, QCmp> q;
    q.push({root, {}, arel0, INFINITY});
    while (!q.empty()) {
        QItem it = q.top(); q.pop();
        const Box& b = it.b;
        if (reservedBox(b)) { r.reserve++; r.hold[b.depth]++; continue; }
        if (r.tested >= cap || b.depth >= md) { r.open++; r.no[b.depth]++; r.frontier.push_back(b); continue; }
        r.tested++;
        const Anchor& an = tree.get(b, it.arel);
        double e; array<double, 4> s; double l = lowerBound(an, b, S, s, e);
        if (l > target) { r.pass++; r.yes[b.depth]++; r.low = min(r.low, l); if (getenv("PASS_DUMP")) r.passed.push_back(b); continue; }
        int j = max_element(b.w.begin(), b.w.end()) - b.w.begin();
        double best = -1, m = b.w[j];
        for (int k = 0; k < 4; k++) if (b.w[k] >= m / 4 && s[k] > best) { j = k; best = s[k]; }
        array<int, 4> ca = it.arel; ca[j]++;
        q.push({childBox(b, j, -1), s, ca, e});
        q.push({childBox(b, j, 1), s, ca, e});
    }
}
static void tasks(Box b, int d, vector<Box>& v) {
    if (b.depth == d) { v.push_back(b); return; }
    int j = b.depth % 4;
    tasks(childBox(b, j, -1), d, v); tasks(childBox(b, j, 1), d, v);
}
static void writeFrontier(const char* path, const vector<Res>& rs) {
    ofstream f(path);
    for (auto& t : rs) for (auto& b : t.frontier) {
        f << b.chart << " " << b.depth;
        for (double x : b.c) f << " " << hexfloat << x;
        for (double x : b.w) f << " " << hexfloat << x;
        f << "\n";
    }
}
static void printResults(const Res& a, int md) {
    long double c = 0, o = 0, h = 0;
    cout << setprecision(17) << "target " << target << " reserve halfwidth " << hr
         << " tests " << a.tested << " pass " << a.pass << " reserved " << a.reserve
         << " unresolved " << a.open << " min accepted " << a.low << endl;
    for (int j = 0; j <= md; j++) {
        c += ldexp((long double)a.yes[j], -j - 1); o += ldexp((long double)a.no[j], -j - 1);
        h += ldexp((long double)a.hold[j], -j - 1);
        if (a.yes[j] + a.no[j] + a.hold[j])
            cout << "depth " << j << " pass " << a.yes[j] << " reserve " << a.hold[j] << " open " << a.no[j] << endl;
    }
    cout << "passed volume " << (double)c << " reserved volume " << (double)h << " open volume " << (double)o << endl;
}
static Res mergeRes(const vector<Res>& r, int md) {
    Res a; for (auto& t : r) { a.tested += t.tested; a.pass += t.pass; a.open += t.open; a.reserve += t.reserve; a.low = min(a.low, t.low); for (int j = 0; j <= md; j++) { a.yes[j] += t.yes[j]; a.no[j] += t.no[j]; a.hold[j] += t.hold[j]; } }
    return a;
}
static long peakRSS() {
    ifstream f("/proc/self/status"); string ln;
    while (getline(f, ln)) if (ln.rfind("VmHWM:", 0) == 0) { return atol(ln.c_str() + 6) * 1024; }
    return -1;
}
static bool readFrontierFile(const char* path, vector<Box>& leaves) {
    ifstream f(path); if (!f) return false;
    string ln;
    while (getline(f, ln)) {
        if (ln.empty()) continue;
        istringstream s(ln); Box b; s >> b.chart >> b.depth;
        for (int j = 0; j < 4; j++) { string t; s >> t; b.c[j] = strtod(t.c_str(), nullptr); }
        for (int j = 0; j < 4; j++) { string t; s >> t; b.w[j] = strtod(t.c_str(), nullptr); }
        leaves.push_back(b);
    }
    return true;
}

int main(int argc, char** argv) {
    static_assert(numeric_limits<double>::is_iec559);
    assert(fegetround() == FE_TONEAREST);
    initBinom();
    const char* cpath = getenv("CONE3033_COEFFS");
    if (!cpath) cpath = "cone3033_poly_coeffs_pruned.txt";
    if (!load(cpath)) { cerr << "cannot load " << cpath << "\n"; return 1; }
    buildLines(); buildTaps();
    if (getenv("TAU_BUDGET")) TAU_BUDGET = atof(getenv("TAU_BUDGET"));
    cerr << "monomials " << monos.size() << " entries " << entries[0].size() + entries[1].size()
         << " tau budget " << TAU_BUDGET << endl;
    string mode = argc > 1 ? argv[1] : "cover";
    if (mode == "width") {
        // width <chart> <w>: anchor at the probe box; print, for the
        // worst entries, the range half-width R decomposed by degree.
        int chart = atoi(argv[2]); double w = atof(argv[3]);
        int ci = (chart == 2) ? 1 : 0;
        Box b{{.27, -.18, .61, .7}, {w, w, w, w}, chart, 0};
        double cc[4] = {.27, -.18, .61, .7}, ww[4] = {w, w, w, w};
        Anchor an = buildAnchor(ci, cc, ww);
        Scratch S; prep(S, an, b);
        cout << setprecision(10) << "K " << an.K << " used " << an.used.size() << endl;
        double totByDeg[31] = {};
        int worstSlot = -1; double worstR = 0;
        for (int s : an.active) {
            double byDeg[31] = {}; double R = 0;
            for (auto& cf : an.cs[s]) {
                double contrib = fabs(cf.mid) * S.mrad[cf.m];
                int dg = mdeg[an.used[cf.m]];
                byDeg[dg] += contrib; R += contrib;
            }
            for (int d = 0; d <= 30; d++) totByDeg[d] += byDeg[d];
            if (R > worstR) { worstR = R; worstSlot = s; }
        }
        cout << "worst slot " << worstSlot << " R " << worstR << " tau " << an.tau[worstSlot]
             << " rem " << an.rem[worstSlot] << endl;
        cout << "mean R by degree:";
        for (int d = 0; d <= 30; d++) if (totByDeg[d] > 0) cout << " d" << d << "=" << totByDeg[d] / 256;
        cout << endl;
        // linear coefficients of the worst entry
        int s = worstSlot;
        cout << "worst entry coefficients by degree (sum |Q|):";
        double sumByDeg[31] = {};
        for (auto& cf : an.cs[s]) sumByDeg[mdeg[an.used[cf.m]]] += fabs(cf.mid);
        for (int d = 0; d <= 30; d++) if (sumByDeg[d] > 0) cout << " d" << d << "=" << sumByDeg[d];
        cout << endl;
        return 0;
    }
    if (mode == "shiftcheck") {
        int chart = atoi(argv[2]);
        int ci = (chart == 2) ? 1 : 0;
        double cc[4] = {atof(argv[3]), atof(argv[4]), atof(argv[5]), atof(argv[6])};
        double ww[4] = {0, 0, 0, 0};
        Anchor an = buildAnchor(ci, cc, ww);
        int midx = idx4[0][0][0][0];
        int upos = -1;
        for (int i = 0; i < (int)an.used.size(); i++) if (an.used[i] == midx) upos = i;
        cout << setprecision(17) << "K " << an.K << " used " << an.used.size() << " upos " << upos << endl;
        for (int s : an.active) {
            double v = 0; bool found = false;
            for (auto& lc : an.cs[s]) if (lc.m == upos) { v = lc.mid; found = true; }
            int row = s / 8, col = (s / 2) % 4, im = s % 2;
            cout << row << " " << col << " " << im << " " << (found ? v : 0.0) << " ncoef " << an.cs[s].size() << endl;
        }
        return 0;
    }
    double t0 = omp_get_wtime();
    if (mode == "testbox") {
        // testbox <chart> <ac0..3> <aw0..3> <bc0..3> <bw0..3>: build the
        // anchor, run the H test on the box, print err and lower bound.
        int chart = atoi(argv[2]);
        int ci = (chart == 2) ? 1 : 0;
        double cc[4], ww[4], bc[4], bw[4];
        for (int j = 0; j < 4; j++) { cc[j] = atof(argv[3 + j]); ww[j] = atof(argv[7 + j]); bc[j] = atof(argv[11 + j]); bw[j] = atof(argv[15 + j]); }
        Anchor an = buildAnchor(ci, cc, ww);
        Box b; b.chart = chart; b.depth = 0;
        for (int j = 0; j < 4; j++) { b.c[j] = bc[j]; b.w[j] = bw[j]; }
        Scratch S; array<double, 4> sc; double e;
        double l = lowerBound(an, b, S, sc, e);
        cout << setprecision(17) << "lower " << l << " err " << e << " K " << an.K << " maxTau " << an.maxTau << endl;
        // also print sigma_min of the centre matrix as assembled in S.ec
        // (via a plain power iteration on the normal equations is overkill;
        // print the centre entries' Frobenius norm for a sanity check)
        double fn = 0; for (int i = 0; i < 32; i++) for (int j = 0; j < 4; j++) for (int d = 0; d < 2; d++) fn += S.ec[i][j][d] * S.ec[i][j][d];
        cout << "centre frob " << sqrt(fn) << endl;
        return 0;
    }
    if (mode == "dumpanchor") {
        // dumpanchor <chart> <c0> <c1> <c2> <c3> <w0> <w1> <w2> <w3>:
        // print K, then per stored coefficient: slot monoIdx mid (used
        // positions are remapped to monomial indices via an.used).
        int chart = atoi(argv[2]);
        int ci = (chart == 2) ? 1 : 0;
        double cc[4], ww[4];
        for (int j = 0; j < 4; j++) { cc[j] = atof(argv[3 + j]); ww[j] = atof(argv[7 + j]); }
        Anchor an = buildAnchor(ci, cc, ww);
        cout << setprecision(17) << "K " << an.K << " maxTau " << an.maxTau << endl;
        for (int s : an.active) {
            cout << "slot " << s << " tau " << an.tau[s] << " rem " << an.rem[s] << " ncoef " << an.cs[s].size() << endl;
            for (auto& lc : an.cs[s]) {
                const Mono& mn = monos[an.used[lc.m]];
                cout << "  coef " << mn.e[0] << " " << mn.e[1] << " " << mn.e[2] << " " << mn.e[3] << " " << lc.mid << endl;
            }
        }
        return 0;
    }
    if (mode == "probe") {
        for (int chart : {0, 2}) {
            int ci = (chart == 2) ? 1 : 0;
            for (double w : {0., .001, .002, .004, .008, .016, .032, .064, .125}) {
                Box b{{.27, -.18, .61, .7}, {w, w, w, w}, chart, 0};
                double cc[4] = {.27, -.18, .61, .7}, ww[4] = {w, w, w, w};
                Anchor an = buildAnchor(ci, cc, ww);
                Scratch S; array<double, 4> s; double e; double l = lowerBound(an, b, S, s, e);
                cout << setprecision(16) << "probe " << chart << " " << w << " K " << an.K
                     << " maxtau " << an.maxTau << " shiftsec " << an.buildSec
                     << " error " << e << " lower " << l << endl;
            }
        }
        cerr << "peak RSS bytes " << peakRSS() << endl;
        return 0;
    }
    if (mode == "check") {
        // read chart c0 c1 c2 c3 w lines; anchor at the box itself;
        // print lower bound and H error per box.
        Box b; double x0, x1, x2, x3, w;
        while (cin >> b.chart >> x0 >> x1 >> x2 >> x3 >> w) {
            b.c = {x0, x1, x2, x3}; b.w = {w, w, w, w}; b.depth = 0;
            int ci = (b.chart == 2) ? 1 : 0;
            double cc[4] = {x0, x1, x2, x3}, ww[4] = {w, w, w, w};
            Anchor an = buildAnchor(ci, cc, ww);
            Scratch S; array<double, 4> s; double e; double l = lowerBound(an, b, S, s, e);
            cout << setprecision(17) << "check " << b.chart << " " << w << " K " << an.K
                 << " error " << e << " lower " << l
                 << " scores " << s[0] << " " << s[1] << " " << s[2] << " " << s[3] << endl;
        }
        return 0;
    }
    if (mode == "eval") {
        // build an anchor at each requested box and print centres/ranges,
        // in stage-1 eval output format, for cross-checking.
        Box b; double x0, x1, x2, x3, w;
        while (cin >> b.chart >> x0 >> x1 >> x2 >> x3 >> w) {
            b.c = {x0, x1, x2, x3}; b.w = {w, w, w, w}; b.depth = 0;
            int ci = (b.chart == 2) ? 1 : 0;
            double cc[4] = {x0, x1, x2, x3}, ww[4] = {w, w, w, w};
            Anchor an = buildAnchor(ci, cc, ww);
            Scratch S; prep(S, an, b); evalEntries(S, an);
            cout << setprecision(17);
            for (int i = 0; i < 32; i++) for (int j = 0; j < 4; j++)
                cout << S.ec[i][j][0] << " " << S.ec[i][j][1] << " "
                     << S.er[i][j][0][0] << " " << S.er[i][j][0][1] << " "
                     << S.er[i][j][1][0] << " " << S.er[i][j][1][1] << "\n";
        }
        return 0;
    }
    if (mode == "cover") {
        uint64_t cap = argc > 2 ? strtoull(argv[2], nullptr, 10) : 100;
        int d = argc > 3 ? atoi(argv[3]) : 6, md = argc > 4 ? atoi(argv[4]) : 50;
        if (argc > 5) target = atof(argv[5]);
        if (argc > 6) hr = atof(argv[6]);
        const char* fout = argc > 7 ? argv[7] : "cone3041_frontier.txt";
        vector<Box> v;
        for (int j : {0, 2}) tasks(Box{{0, 0, 0, 0}, {1, 1, 1, 1}, j, 0}, d, v);
        vector<Res> r(v.size());
        vector<double> shiftSec(v.size(), 0);
        vector<int> nAnch(v.size(), 0);
        #pragma omp parallel
        {
            Scratch S;
            #pragma omp for schedule(dynamic)
            for (int i = 0; i < (int)v.size(); i++) {
                AnchorTree tree; tree.init(v[i]);
                explore(tree, v[i], {0, 0, 0, 0}, r[i], cap, md, S);
                shiftSec[i] = tree.buildSec; nAnch[i] = tree.nBuilt;
            }
        }
        Res all = mergeRes(r, md);
        printResults(all, md);
        writeFrontier(fout, r);
        if (const char* pd = getenv("PASS_DUMP")) {
            ofstream f(pd);
            for (auto& x : r) for (auto& b : x.passed)
                f << b.chart << ' ' << b.depth << setprecision(17)
                  << ' ' << b.c[0] << ' ' << b.c[1] << ' ' << b.c[2] << ' ' << b.c[3]
                  << ' ' << b.w[0] << ' ' << b.w[1] << ' ' << b.w[2] << ' ' << b.w[3] << '\n';
        }
        double wall = omp_get_wtime() - t0, ts = 0; long na = 0;
        for (double x : shiftSec) ts += x;
        for (int x : nAnch) na += x;
        long double pv = 0; for (int j = 0; j <= md; j++) pv += ldexp((long double)all.yes[j], -j - 1);
        cout << setprecision(17) << "anchor translation total seconds " << ts << " anchors built " << na
             << " wall seconds " << wall << " peak RSS bytes " << peakRSS() << endl;
        cout << "tests per second " << all.tested / wall
             << " passed volume per second " << (double)pv / wall << endl;
        return 0;
    }
    if (mode == "resume") {
        // resume <frontierIn> <ancestorFrontier> <capPerLeaf> <md> [target] [hr] [frontierOut]
        const char* fin = argv[2];
        const char* ancf = argv[3];
        uint64_t cap = strtoull(argv[4], nullptr, 10);
        int md = atoi(argv[5]);
        if (argc > 6) target = atof(argv[6]);
        if (argc > 7) hr = atof(argv[7]);
        const char* fout = argc > 8 ? argv[8] : "cone3041_frontier_resume.txt";
        vector<Box> leaves, anc;
        if (!readFrontierFile(fin, leaves) || !readFrontierFile(ancf, anc)) { cerr << "cannot read frontier\n"; return 1; }
        // group leaves under their unique ancestor (containment, exact
        // dyadic arithmetic); verify the ancestor set partitions leaves.
        vector<vector<int>> groups(anc.size());
        for (int i = 0; i < (int)leaves.size(); i++) {
            int found = -1;
            for (int a = 0; a < (int)anc.size(); a++) {
                if (anc[a].chart != leaves[i].chart) continue;
                bool in = true;
                for (int j = 0; j < 4; j++)
                    if (!(fabs(leaves[i].c[j] - anc[a].c[j]) + leaves[i].w[j] <= anc[a].w[j])) { in = false; break; }
                if (in) { found = a; break; }
            }
            if (found < 0) { cerr << "leaf " << i << " has no ancestor\n"; return 1; }
            groups[found].push_back(i);
        }
        cerr << "resume leaves " << leaves.size() << " ancestors " << anc.size() << endl;
        vector<int> order(anc.size());
        for (int i = 0; i < (int)anc.size(); i++) order[i] = i;
        sort(order.begin(), order.end(), [&](int a, int b) { return anc[a].depth < anc[b].depth; }); // volume-first
        vector<Res> r(leaves.size());
        vector<double> shiftSec(anc.size(), 0);
        vector<int> nAnch(anc.size(), 0);
        #pragma omp parallel
        {
            Scratch S;
            #pragma omp for schedule(dynamic)
            for (int oi = 0; oi < (int)order.size(); oi++) {
                int a = order[oi];
                AnchorTree tree; tree.init(anc[a]);
                for (int li : groups[a]) {
                    array<int, 4> arel;
                    for (int j = 0; j < 4; j++) arel[j] = (int)lround(log2(anc[a].w[j] / leaves[li].w[j]));
                    explore(tree, leaves[li], arel, r[li], cap, md, S);
                }
                shiftSec[a] = tree.buildSec; nAnch[a] = tree.nBuilt;
            }
        }
        Res all = mergeRes(r, md);
        printResults(all, md);
        writeFrontier(fout, r);
        if (const char* pd = getenv("PASS_DUMP")) {
            ofstream f(pd);
            for (auto& x : r) for (auto& b : x.passed)
                f << b.chart << ' ' << b.depth << setprecision(17)
                  << ' ' << b.c[0] << ' ' << b.c[1] << ' ' << b.c[2] << ' ' << b.c[3]
                  << ' ' << b.w[0] << ' ' << b.w[1] << ' ' << b.w[2] << ' ' << b.w[3] << '\n';
        }
        double wall = omp_get_wtime() - t0, ts = 0; long na = 0;
        for (double x : shiftSec) ts += x;
        for (int x : nAnch) na += x;
        cout << setprecision(17) << "anchor translation total seconds " << ts << " anchors built " << na
             << " wall seconds " << wall << " peak RSS bytes " << peakRSS() << endl;
        return 0;
    }
    cerr << "unknown mode\n"; return 1;
}

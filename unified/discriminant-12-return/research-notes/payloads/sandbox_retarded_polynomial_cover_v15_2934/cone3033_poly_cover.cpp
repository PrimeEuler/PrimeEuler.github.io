// G3033-SB: polynomial restriction cover for the sixth-order retarded
// transfer A_6, built on the exact common-denominator numerator polynomials
// (cone3033_poly_coeffs_pruned.txt; A_6 = P(v,t) / D^10,
//  D = 1+v0^2+v1^2+v2^2; coefficients are midpoint/radius doubles whose
// [mid-rad, mid+rad] intervals contain the exact rational coefficients;
// pruned coefficients are accounted by a per-entry remainder).
//
// Per box (dyadic, cone3028 box coordinates: chart in {0,2}, four vars =
// three chart quaternion variables + t):
//   * monomial ranges over the box are computed exactly (each monomial is
//     a product of independent interval powers, so the product of the
//     factor ranges is the exact range) -- the restriction of the shared
//     monomial basis to the box;
//   * numerator entry ranges follow in radius form around float center
//     values: R = sum (rad_m * max|mono_m| + |mid_m| * mrad_m), rigorous
//     for any reference values mc (mrad_m measures the full distance from
//     the monomial's range to mc), plus coefficient radii, the prune
//     remainder, and an explicit rounding allowance;
//   * a complex Q,T preconditioner is proposed from the float center
//     matrix (modified Gram-Schmidt with reorthogonalization, as G3028);
//   * H = Herm(Q* At T), At = D^10 * A_6, is enclosed entrywise with
//     exactly G3028's Hermitian weight pairing; if the max row sum
//     e = ||H - I|| < 1 then sigma_min(At) >= (1-e)/(||Q|| ||T||) on the
//     whole box, sigma_min(A_6) >= that / max(D^10 over box), and the
//     uniform true-operator remainder 1.2e-9 (G3027) is subtracted.
//   * a box is accepted iff the lower bound exceeds 0.000377 (G3032
//     proves a feasible upper < 0.0003767 on the whole slab).  Reserved
//     boxes: wholly inside a chart-2 candidate neighborhood of halfwidth
//     0.03 (same rule and centers as cone3028_taylor_cover).
// Proposals (QR, split scores) use floats; accepted tests carry the
// validated margins above.  No BLAS; libm use is fabs/sqrt only, with
// errors absorbed by the explicit guards (2^-38..2^-40 relative, far
// above the gamma factors of the operation counts used).
#include <array>
#include <algorithm>
#include <cmath>
#include <complex>
#include <fstream>
#include <iostream>
#include <iomanip>
#include <sstream>
#include <vector>
#include <cassert>
#include <cfenv>
#include <limits>
#include <cstdint>
#include <cstdlib>
#include <omp.h>
using namespace std;
using C = complex<double>;
constexpr double EPSG = 0x1p-40;
static double up(double x) { return nextafter(x, INFINITY); }
static double dn(double x) { return nextafter(x, -INFINITY); }
static double guard(double x, double scale = 0) { return up((x + EPSG * (1 + scale + x)) * (1 + EPSG)); }

struct Mono { int e[4]; };
struct Coef { int m; double mid, rad; };
struct Entry { int row, col, im; double rem = 0; vector<Coef> cs; };
static vector<Mono> monos;
static vector<double> monoUse;
static vector<Entry> entries[2];           // chart index 0 -> chart 0, 1 -> chart 2
static int maxE[4] = {0, 0, 0, 0};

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
    return true;
}

struct Box { array<double, 4> c, w; int chart, depth; };

struct Scratch {
    vector<array<double, 2>> pw[4];
    vector<array<double, 2>> mr;
    vector<double> mc, mabs, mrad;
    array<double, 2> er[32][4][2];
    double ec[32][4][2];
};
static void prep(Scratch& S, const Box& b) {
    for (int j = 0; j < 4; j++) {
        S.pw[j].assign(maxE[j] + 1, {1, 1});
        double lo = b.c[j] - b.w[j], hi = b.c[j] + b.w[j];
        for (int e = 1; e <= maxE[j]; e++) {
            double a = S.pw[j][e - 1][0], bb = S.pw[j][e - 1][1];
            double p1 = a * lo, p2 = a * hi, p3 = bb * lo, p4 = bb * hi;
            S.pw[j][e] = {dn(min(min(p1, p2), min(p3, p4))), up(max(max(p1, p2), max(p3, p4)))};
        }
    }
    int M = monos.size();
    S.mr.assign(M, {0, 0}); S.mc.assign(M, 0); S.mabs.assign(M, 0); S.mrad.assign(M, 0);
    double cpw[4][64];
    for (int j = 0; j < 4; j++) { cpw[j][0] = 1; for (int e = 1; e <= maxE[j]; e++) cpw[j][e] = cpw[j][e - 1] * b.c[j]; }
    for (int i = 0; i < M; i++) {
        double lo = 1, hi = 1, cv = 1;
        for (int j = 0; j < 4; j++) {
            auto& pr = S.pw[j][monos[i].e[j]];
            double nlo = min(min(lo * pr[0], lo * pr[1]), min(hi * pr[0], hi * pr[1]));
            double nhi = max(max(lo * pr[0], lo * pr[1]), max(hi * pr[0], hi * pr[1]));
            lo = dn(nlo); hi = up(nhi);
            cv *= cpw[j][monos[i].e[j]];
        }
        S.mr[i] = {lo, hi}; S.mc[i] = cv;
        S.mabs[i] = max(fabs(lo), fabs(hi));
        S.mrad[i] = max(fabs(hi - cv), fabs(lo - cv));
    }
}

static void evalEntries(Scratch& S, int ci) {
    for (int r = 0; r < 32; r++) for (int c = 0; c < 4; c++) for (int i = 0; i < 2; i++) {
        S.er[r][c][i] = {0, 0}; S.ec[r][c][i] = 0;
    }
    for (auto& e : entries[ci]) {
        double cen = 0, R = 0, mag = 0;
        for (auto& cf : e.cs) {
            cen += cf.mid * S.mc[cf.m];
            R += cf.rad * S.mabs[cf.m] + fabs(cf.mid) * S.mrad[cf.m];
            mag += fabs(cf.mid) * S.mabs[cf.m];
        }
        double g = up(0x1p-38 * (1 + mag + R)) + guard(e.rem, e.rem);
        S.er[e.row][e.col][e.im] = {dn(cen - R - g), up(cen + R + g)};
        S.ec[e.row][e.col][e.im] = cen;
    }
}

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

static double lowerBound(const Box& b, Scratch& S, array<double, 4>& score, double& errOut);

static double target = .000377, hr = .03;
static bool reservedBox(const Box& b) {
    if (b.chart != 2) return false;
    double cen[2][4] = {{.07957169249, -.07716614991, -.89663429039, 1.},
                        {-.03992269, -.11944161, .92229074, .91171582}};
    for (int k = 0; k < 2; k++) {
        bool ok = true;
        for (int j = 0; j < 4; j++) if (guard(fabs(b.c[j] - cen[k][j]) + b.w[j]) > hr) ok = false;
        if (ok) return true;
    }
    return false;
}
static Box childBox(Box b, int j, int s) { b.depth++; b.w[j] *= .5; b.c[j] += s * b.w[j]; return b; }
struct Res {
    uint64_t tested = 0, pass = 0, reserve = 0, open = 0;
    array<uint64_t, 61> yes{}, no{}, hold{};
    double low = INFINITY; vector<Box> frontier;
};
static void explore(const Box& b, Res& r, uint64_t cap, int md, Scratch& S) {
    if (reservedBox(b)) { r.reserve++; r.hold[b.depth]++; return; }
    if (r.tested >= cap || b.depth >= md) { r.open++; r.no[b.depth]++; r.frontier.push_back(b); return; }
    r.tested++;
    double e; array<double, 4> s; double l = lowerBound(b, S, s, e);
    if (l > target) { r.pass++; r.yes[b.depth]++; r.low = min(r.low, l); return; }
    int j = max_element(b.w.begin(), b.w.end()) - b.w.begin();
    double best = -1, m = b.w[j];
    for (int k = 0; k < 4; k++) if (b.w[k] >= m / 4 && s[k] > best) { j = k; best = s[k]; }
    explore(childBox(b, j, -1), r, cap, md, S);
    explore(childBox(b, j, 1), r, cap, md, S);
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
int main(int argc, char** argv) {
    static_assert(numeric_limits<double>::is_iec559);
    assert(fegetround() == FE_TONEAREST);
    const char* cpath = getenv("CONE3033_COEFFS");
    if (!cpath) cpath = "cone3033_poly_coeffs_pruned.txt";
    if (!load(cpath)) { cerr << "cannot load " << cpath << "\n"; return 1; }
    monoUse.assign(monos.size(), 0);
    for (int ci = 0; ci < 2; ci++) for (auto& e : entries[ci]) for (auto& cf : e.cs)
        monoUse[cf.m] += fabs(cf.mid) + cf.rad;
    cerr << "monomials " << monos.size() << " entries " << entries[0].size() + entries[1].size() << endl;
    string mode = argc > 1 ? argv[1] : "cover";
    double t0 = omp_get_wtime();
    if (mode == "eval") {
        Box b; double x0, x1, x2, x3, w;
        while (cin >> b.chart >> x0 >> x1 >> x2 >> x3 >> w) {
            b.c = {x0, x1, x2, x3}; b.w = {w, w, w, w}; b.depth = 0;
            Scratch S; prep(S, b); evalEntries(S, (b.chart == 2) ? 1 : 0);
            cout << setprecision(17);
            for (int i = 0; i < 32; i++) for (int j = 0; j < 4; j++)
                cout << S.ec[i][j][0] << " " << S.ec[i][j][1] << " "
                     << S.er[i][j][0][0] << " " << S.er[i][j][0][1] << " "
                     << S.er[i][j][1][0] << " " << S.er[i][j][1][1] << "\n";
        }
        return 0;
    }
    if (mode == "probe") {
        for (int chart : {0, 2}) for (double w : {0., .001, .002, .004, .008, .016, .032, .064, .125}) {
            Box b{{.27, -.18, .61, .7}, {w, w, w, w}, chart, 0};
            Scratch S; array<double, 4> s; double e; double l = lowerBound(b, S, s, e);
            cout << setprecision(16) << "probe " << chart << " " << w << " error " << e << " lower " << l << endl;
        }
        return 0;
    }
    if (mode == "cover") {
        uint64_t cap = argc > 2 ? strtoull(argv[2], nullptr, 10) : 100;
        int d = argc > 3 ? atoi(argv[3]) : 6, md = argc > 4 ? atoi(argv[4]) : 50;
        if (argc > 5) target = atof(argv[5]);
        if (argc > 6) hr = atof(argv[6]);
        const char* fout = argc > 7 ? argv[7] : "cone3033_frontier.txt";
        vector<Box> v;
        for (int j : {0, 2}) tasks(Box{{0, 0, 0, 0}, {1, 1, 1, 1}, j, 0}, d, v);
        vector<Res> r(v.size());
        #pragma omp parallel
        {
            Scratch S;
            #pragma omp for schedule(dynamic)
            for (int i = 0; i < (int)v.size(); i++) explore(v[i], r[i], cap, md, S);
        }
        printResults(mergeRes(r, md), md);
        writeFrontier(fout, r);
        cerr << "wall seconds " << omp_get_wtime() - t0 << endl;
        return 0;
    }
    if (mode == "resume") {
        const char* fin = argv[2];
        uint64_t cap = strtoull(argv[3], nullptr, 10);
        int md = atoi(argv[4]);
        if (argc > 5) target = atof(argv[5]);
        if (argc > 6) hr = atof(argv[6]);
        const char* fout = argc > 7 ? argv[7] : "cone3033_frontier_resume.txt";
        vector<Box> leaves;
        ifstream f(fin); string ln;
        while (getline(f, ln)) {
            if (ln.empty()) continue;
            istringstream s(ln); Box b; s >> b.chart >> b.depth;
            for (int j = 0; j < 4; j++) { string t; s >> t; b.c[j] = strtod(t.c_str(), nullptr); }
            for (int j = 0; j < 4; j++) { string t; s >> t; b.w[j] = strtod(t.c_str(), nullptr); }
            leaves.push_back(b);
        }
        cerr << "resume leaves " << leaves.size() << endl;
        vector<Res> r(leaves.size());
        #pragma omp parallel
        {
            Scratch S;
            #pragma omp for schedule(dynamic)
            for (int i = 0; i < (int)leaves.size(); i++) explore(leaves[i], r[i], cap, md, S);
        }
        printResults(mergeRes(r, md), md);
        writeFrontier(fout, r);
        cerr << "wall seconds " << omp_get_wtime() - t0 << endl;
        return 0;
    }
    cerr << "unknown mode\n"; return 1;
}

static double lowerBound(const Box& b, Scratch& S, array<double, 4>& score, double& errOut) {
    int ci = (b.chart == 2) ? 1 : 0;
    prep(S, b);
    evalEntries(S, ci);
    C Q[32][4]{}, T[4][4]{};
    if (!qr(Q, T, S)) { errOut = INFINITY; return 0; }
    double dhi = 1;
    {
        double s = 0;
        for (int j = 0; j < 3; j++) {
            double lo = b.c[j] - b.w[j], hi = b.c[j] + b.w[j];
            s += up(max(lo * lo, hi * hi));
        }
        dhi = up(1 + s);
        double d10 = 1; for (int i = 0; i < 10; i++) d10 = up(d10 * dhi);
        dhi = d10;
    }
    double E[4][4]{};
    score.fill(0);
    for (int j = 0; j < 4; j++) {
        double s = 0;
        for (size_t m = 0; m < monos.size(); m++) if (monos[m].e[j] > 0)
            s += monoUse[m] * (S.mr[m][1] - S.mr[m][0]);
        score[j] = s;
    }
    for (int i = 0; i < 4; i++) for (int j = i; j < 4; j++) {
        // Herm(Q* At T)_ij = sum_{k,l} [ W0 * Re(At_kl) + W1 * Im(At_kl) ]
        // with W0 = a + bb, W1 = i*(a - bb), a = conj(Q_ki) T_lj / 2,
        // bb = Q_kj conj(T_li) / 2  (exactly G3028's Hermitian pairing).
        C cen = 0; double rad = 0;
        for (int k = 0; k < 32; k++) for (int l = 0; l < 4; l++) {
            C a = conj(Q[k][i]) * T[l][j] * 0.5, bb = Q[k][j] * conj(T[l][i]) * 0.5;
            C W[2] = {a + bb, C(0, 1) * (a - bb)};
            double aw = abs(Q[k][i]) * abs(T[l][j]) * 0.5 + abs(Q[k][j]) * abs(T[l][i]) * 0.5;
            for (int d = 0; d < 2; d++) {
                double lo = S.er[k][l][d][0], hi = S.er[k][l][d][1];
                double c0 = S.ec[k][l][d];
                double rr = max(fabs(hi - c0), fabs(lo - c0));
                cen += W[d] * c0;
                rad += guard(abs(W[d]), aw) * guard(rr, fabs(c0));
            }
        }
        double dev = (i == j) ? abs(cen - 1.0) : abs(cen);
        E[i][j] = E[j][i] = up(dev + rad + EPSG * (1 + dev + rad));
    }
    double err = 0;
    for (int i = 0; i < 4; i++) { double s = 0; for (int j = 0; j < 4; j++) s += E[i][j]; err = max(err, guard(s)); }
    errOut = err;
    if (err >= 1) return 0;
    double den = guard(spec(Q) * spec(T));
    double v = (1 - err) / den / dhi;
    return max(0., dn(v * (1 - EPSG) - 1.2e-9));
}

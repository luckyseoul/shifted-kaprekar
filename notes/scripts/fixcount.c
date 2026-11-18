/* Exact list of non-repdigit fixed states of F_{n,c} (c = 1..9) at given widths.

   Regimes A (v_max > c > v_min) and B (v_max <= c) are solved in mirror-sum
   coordinates with the histogram formulas of Theorem 2.2: every mirror-sum
   vector s with sum m and every boundary value is tried, the candidate state is
   z = PD(h), and it is kept only if its own mirror sums and boundary values are
   the ones assumed.  Regime C (v_min >= c < v_max) has support in {c..9} and is
   enumerated state by state.  Every state kept is then checked by direct column
   arithmetic (no formulas): its output digits are computed column by column with
   carries, paired, and compared with the state.

   Output: one line per fixed state, "n regime z0 z1 ... z9", then "n total K".
   Usage: fixcount C NMIN NMAX [NMAX parity filter: 'e' even only, 'o' odd only] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int c, m, e;

static int rr(int k) { return ((k - 1) % 9 + 9) % 9 + 1; }
static int dist(int k) { int a = ((k - c) % 9 + 9) % 9, b = ((c - k) % 9 + 9) % 9; return a < b ? a : b; }

static void pair(const int *h, int *z) {
    int top[10], bot[10];
    memcpy(top, h, sizeof top); memcpy(bot, h, sizeof bot);
    memset(z, 0, 10 * sizeof(int));
    int i = 0, a = 9, b = 0;
    while (i < m) {
        while (top[a] == 0) a--;
        while (bot[b] == 0) b++;
        int k = top[a] < bot[b] ? top[a] : bot[b];
        if (k > m - i) k = m - i;
        z[a - b] += k; top[a] -= k; bot[b] -= k; i += k;
    }
}

/* direct column arithmetic: digits of F applied to any realiser of z */
static int simulate_fixed(const int *z) {
    static int d[1000];
    int k = 0, h[10] = {0}, zz[10], carry = 0;
    for (int v = 9; v >= 0; v--) for (int t = 0; t < z[v]; t++) d[k++] = v;
    if (k != m) return 0;
    for (int i = 0; i < m; i++) { int v = c - d[i] + carry; int g = ((v % 10) + 10) % 10; carry = (v - g) / 10; h[g]++; }
    if (e) { int v = c + carry; int g = ((v % 10) + 10) % 10; carry = (v - g) / 10; h[g]++; }
    for (int i = m - 1; i >= 0; i--) { int v = c + d[i] + carry; int g = ((v % 10) + 10) % 10; carry = (v - g) / 10; h[g]++; }
    pair(h, zz);
    for (int v = 0; v < 10; v++) if (zz[v] != z[v]) return 0;
    return 1;
}

static void bvals(const int *z, int *vmax, int *vmin, int *vf, int *vg) {
    *vmax = -1; *vmin = 10; *vf = -1; *vg = -1;
    for (int v = 0; v < 10; v++) if (z[v]) {
        if (v > *vmax) *vmax = v;
        if (v < *vmin) *vmin = v;
        if (v < c && v > *vf) *vf = v;
        if (v >= 10 - c && *vg < 0) *vg = v;
    }
}

static long found;
static int n_cur;
static void report(const int *z, char regime) {
    if (z[1] + z[2] + z[3] + z[4] + z[5] + z[6] + z[7] + z[8] + z[9] == 0) return;
    if (!simulate_fixed(z)) { fprintf(stderr, "INTERNAL: formula hit fails column check n=%d\n", n_cur); exit(2); }
    printf("%d %c", n_cur, regime);
    for (int v = 0; v < 10; v++) printf(" %d", z[v]);
    printf("\n");
    found++;
}

static void solve_width(int n) {
    n_cur = n; m = n / 2; e = n % 2; found = 0;
    int s[5], b[10], h[10], z[10];
    int jc = dist(c) ; (void)jc;
    int jcl = (c % 9 < 9 - c % 9) ? c : 9 - c;   /* mirror class of difference c */
    if (jcl > 4) jcl = 9 - jcl;
    for (s[0] = 0; s[0] <= m; s[0]++)
    for (s[1] = 0; s[0] + s[1] <= m; s[1]++)
    for (s[2] = 0; s[0] + s[1] + s[2] <= m; s[2]++)
    for (s[3] = 0; s[0] + s[1] + s[2] + s[3] <= m; s[3]++) {
        s[4] = m - s[0] - s[1] - s[2] - s[3];
        b[0] = 0;
        for (int k = 1; k <= 9; k++) b[k] = (k == c) ? 2 * s[0] + e : s[dist(k)];
        /* regime A */
        for (int vmax = c + 1; vmax <= 9; vmax++)
        for (int vf = 0; vf < c; vf++)
        for (int vg = -1; vg <= 9; vg++) {
            if (vg >= 0 && vg < 10 - c) continue;
            memcpy(h, b, sizeof h);
            int u = rr(c - vmax); h[u]--; h[u + 1]++;
            u = rr(c - vf); h[u]--; h[u - 1]++;
            if (vg >= 0) { int w = rr(c + vg); h[w]--; h[w - 1]++; }
            int lo = 10, hi = -1, neg = 0;
            for (int k = 0; k < 10; k++) { if (h[k] < 0) neg = 1; if (h[k] > 0) { if (k < lo) lo = k; if (k > hi) hi = k; } }
            if (neg || hi - lo != vmax) continue;           /* largest pair is max digit - min digit */
            pair(h, z);
            if (z[0] + z[9] != s[0] || z[1] + z[8] != s[1] || z[2] + z[7] != s[2] || z[3] + z[6] != s[3] || z[4] + z[5] != s[4]) continue;
            int a1, a2, a3, a4; bvals(z, &a1, &a2, &a3, &a4);
            if (a1 == vmax && a2 < c && a3 == vf && a4 == vg) report(z, 'A');
        }
        /* regime B */
        int sc = s[jcl];
        for (int zc = 0; zc <= sc; zc++)
        for (int vg = -1; vg <= c; vg++) {
            if (vg >= 0 && vg < 10 - c) continue;
            memcpy(h, b, sizeof h);
            h[9] -= zc; h[0] += zc;
            if (vg >= 0) { int w = rr(c + vg); h[w]--; h[w - 1]++; }
            int neg = 0; for (int k = 0; k < 10; k++) if (h[k] < 0) neg = 1;
            if (neg) continue;
            pair(h, z);
            if (z[0] + z[9] != s[0] || z[1] + z[8] != s[1] || z[2] + z[7] != s[2] || z[3] + z[6] != s[3] || z[4] + z[5] != s[4]) continue;
            int a1, a2, a3, a4; bvals(z, &a1, &a2, &a3, &a4);
            if (a1 <= c && z[c] == zc && a4 == vg) report(z, 'B');
        }
    }
    /* regime C: support in {c..9}, v_max > c, enumerated directly */
    {
        int parts = 10 - c, q[10];
        /* iterate compositions of m into `parts` parts (values c..9) */
        memset(q, 0, sizeof q); q[parts - 1] = m;
        while (1) {
            memset(z, 0, sizeof z);
            for (int i = 0; i < parts; i++) z[c + i] = q[i];
            int vmax = -1; for (int v = 9; v >= 0; v--) if (z[v]) { vmax = v; break; }
            if (vmax > c && simulate_fixed(z)) report(z, 'C');
            /* next composition (lexicographic on q[0..parts-2], last part takes the rest) */
            int i = parts - 2;
            if (i < 0) break;
            while (i >= 0) {
                int rest = 0; for (int j = 0; j <= i; j++) rest += q[j];
                if (rest < m) { q[i]++; for (int j = i + 1; j < parts - 1; j++) q[j] = 0; break; }
                i--;
            }
            if (i < 0) break;
            int used = 0; for (int j = 0; j < parts - 1; j++) used += q[j];
            q[parts - 1] = m - used;
        }
    }
    printf("%d total %ld\n", n, found);
    fflush(stdout);
}

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: fixcount C NMIN NMAX [e|o]\n"); return 1; }
    c = atoi(argv[1]); int lo = atoi(argv[2]), hi = atoi(argv[3]);
    char par = argc > 4 ? argv[4][0] : 'a';
    if (c < 1 || c > 9) { fprintf(stderr, "c must be 1..9\n"); return 1; }
    for (int n = lo; n <= hi; n++) {
        if (par == 'e' && n % 2) continue;
        if (par == 'o' && !(n % 2)) continue;
        solve_width(n);
    }
    return 0;
}

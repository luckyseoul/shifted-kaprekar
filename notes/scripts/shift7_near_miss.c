/* Near-miss counts of the merged shift-7 orbit (2P_n = S_n from step 6) at odd widths n >= 49.
 *
 * The orbit is followed on gap vectors z (z_d = number of opposite sorted pairs with
 * difference d) from the fourth gap state (6, m-23, 4, 2, 3, 2, 2, 2, 0, 2), m = (n-1)/2.
 * One step is column arithmetic on K_n + 7 R_n run by run (the carry is constant after
 * at most three columns of a run), followed by pairing the output digit histogram from the
 * outside in. Brent's method gives the period; every distinct state is then scanned once.
 *
 * Mirror sums s_i = z_i + z_{9-i}. A fixed point is entered in one step exactly when
 * z_3, z_6, z_9 > 0 and s equals the root's mirror sums (shift7-fixed-entry.md). In these
 * coordinates the two reachable families are lattice targets:
 *   cone: d = (s3-s2-2, s3-s4-4, s1-2s2+2s0-1) = 0 with a = s0-2 >= 0, b = s4 >= max(1, 2a);
 *   W:    w = (s1-s2, s3-s4, s3-s2-1, s1-2s0+1) = 0 with j = s0-1 >= 2.
 *
 *   ./shift7_near_miss table lo hi stride
 *       one CSV row per width: width, steps_from_merger, period, states, then the number of
 *       scanned states with z3,z6,z9 > 0 and max|d| <= k (cone) and max|w| <= k (W) for
 *       k = 0,1,2,3,5,8,12.
 *   ./shift7_near_miss offsets lo hi
 *       for each width band and each cone offset d in [-4,4]^3: total visits and the number
 *       of widths visiting it at least once.
 *
 *   gcc -O2 -o shift7_near_miss shift7_near_miss.c
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

typedef struct { int z[10]; } S;
static int m;

static void run(int H[10], int u, int L, int *q) {
    while (L) {
        int t = u + *q, nq = (t >= 10) - (t < 0), dig = t - 10 * nq;
        if (nq == *q) { H[dig] += L; return; }
        H[dig]++; *q = nq; L--;
    }
}

static void T(const S *in, S *out) {
    int H[10] = {0}, q = 0;
    for (int d = 9; d >= 0; d--) if (in->z[d]) run(H, 7 - d, in->z[d], &q);   /* low half */
    run(H, 7, 1, &q);                                                         /* odd middle */
    for (int d = 0; d < 10; d++) if (in->z[d]) run(H, 7 + d, in->z[d], &q);  /* high half */
    memset(out, 0, sizeof *out);
    int lo = 0, hi = 9, cl = H[0], ch = H[9], left = m;
    while (left) {
        while (!cl) cl = H[++lo];
        while (!ch) ch = H[--hi];
        int k = cl < ch ? cl : ch; if (k > left) k = left;
        out->z[hi - lo] += k; cl -= k; ch -= k; left -= k;
    }
}

static int eq(const S *a, const S *b) { return memcmp(a, b, sizeof *a) == 0; }

/* rho decomposition from the fourth gap state: mu (tail) and lam (period). */
static void rho(const S *x0, long long *mu_out, long long *lam_out) {
    S tort = *x0, hare, tmp;
    T(x0, &hare);
    long long power = 1, lam = 1;
    while (!eq(&tort, &hare)) {
        if (power == lam) { tort = hare; power *= 2; lam = 0; }
        T(&hare, &tmp); hare = tmp; lam++;
    }
    S a = *x0, b = *x0;
    for (long long i = 0; i < lam; i++) { T(&b, &tmp); b = tmp; }
    long long mu = 0;
    while (!eq(&a, &b)) { T(&a, &tmp); a = tmp; T(&b, &tmp); b = tmp; mu++; }
    *mu_out = mu; *lam_out = lam;
}

static int iabs(int x) { return x < 0 ? -x : x; }
static int cone_defect(const int *z, int d[3]) {
    int s0 = z[0] + z[9], s1 = z[1] + z[8], s2 = z[2] + z[7], s3 = z[3] + z[6], s4 = z[4] + z[5];
    int a = s0 - 2;
    if (a < 0 || s4 < 1 || s4 < 2 * a) return 0;
    d[0] = s3 - s2 - 2; d[1] = s3 - s4 - 4; d[2] = s1 - 2 * s2 + 2 * s0 - 1;
    return 1;
}
static int w_defect(const int *z, int w[4]) {
    int s0 = z[0] + z[9], s1 = z[1] + z[8], s2 = z[2] + z[7], s3 = z[3] + z[6], s4 = z[4] + z[5];
    if (s0 - 1 < 2) return 0;
    w[0] = s1 - s2; w[1] = s3 - s4; w[2] = s3 - s2 - 1; w[3] = s1 - 2 * s0 + 1;
    return 1;
}

static const int KS[7] = {0, 1, 2, 3, 5, 8, 12};
#define R 4
#define SIDE (2 * R + 1)
static long long visits[4][SIDE][SIDE][SIDE], whit[4][SIDE][SIDE][SIDE], nwidth[4];

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: %s table lo hi stride | offsets lo hi\n", argv[0]); return 2; }
    int table = strcmp(argv[1], "table") == 0;
    int lo = atoi(argv[2]), hi = atoi(argv[3]), stride = table && argc > 4 ? atoi(argv[4]) : 1;
    if (lo < 49 || lo % 2 == 0 || stride < 1) { fprintf(stderr, "need odd lo >= 49\n"); return 2; }
    const int edges[5] = {49, 400, 1300, 4000, 1 << 30};
    if (table)
        printf("width,steps_from_merger,period,states,cone0,cone1,cone2,cone3,cone5,cone8,cone12,"
               "w0,w1,w2,w3,w5,w8,w12\n");
    for (int n = lo; n <= hi; n += 2 * stride) {
        m = n / 2;
        S x0 = {{6, m - 23, 4, 2, 3, 2, 2, 2, 0, 2}}, s, tmp;
        long long mu, lam;
        rho(&x0, &mu, &lam);
        long long cone[7] = {0}, wc[7] = {0};
        static unsigned char seen[SIDE][SIDE][SIDE];
        int band = 0;
        while (n >= edges[band + 1]) band++;
        if (!table) { memset(seen, 0, sizeof seen); nwidth[band]++; }
        s = x0;
        for (long long i = 0; i < mu + lam; i++) {
            const int *z = s.z;
            if (z[3] > 0 && z[6] > 0 && z[9] > 0) {
                int d[3], w[4];
                if (cone_defect(z, d)) {
                    int mx = iabs(d[0]); if (iabs(d[1]) > mx) mx = iabs(d[1]); if (iabs(d[2]) > mx) mx = iabs(d[2]);
                    for (int j = 0; j < 7; j++) cone[j] += mx <= KS[j];
                    if (!table && mx <= R) {
                        visits[band][d[0] + R][d[1] + R][d[2] + R]++;
                        seen[d[0] + R][d[1] + R][d[2] + R] = 1;
                    }
                }
                if (table && w_defect(z, w)) {
                    int mx = 0;
                    for (int j = 0; j < 4; j++) if (iabs(w[j]) > mx) mx = iabs(w[j]);
                    for (int j = 0; j < 7; j++) wc[j] += mx <= KS[j];
                }
            }
            T(&s, &tmp); s = tmp;
        }
        if (table) {
            /* word-level cycle entry counted from the merger word at step 6: (mu + 4) + 1 - 6 */
            printf("%d,%lld,%lld,%lld", n, mu - 1, lam, mu + lam);
            for (int j = 0; j < 7; j++) printf(",%lld", cone[j]);
            for (int j = 0; j < 7; j++) printf(",%lld", wc[j]);
            printf("\n");
            fflush(stdout);
        } else {
            for (int i = 0; i < SIDE; i++) for (int j = 0; j < SIDE; j++) for (int k = 0; k < SIDE; k++)
                whit[band][i][j][k] += seen[i][j][k];
        }
    }
    if (!table) {
        printf("band,widths,d1,d2,d3,visits,widths_hit\n");
        for (int b = 0; b < 4; b++)
            for (int i = 0; i < SIDE; i++) for (int j = 0; j < SIDE; j++) for (int k = 0; k < SIDE; k++)
                if (nwidth[b])
                    printf("%d,%lld,%d,%d,%d,%lld,%lld\n", b, nwidth[b], i - R, j - R, k - R,
                           visits[b][i][j][k], whit[b][i][j][k]);
    }
    return 0;
}

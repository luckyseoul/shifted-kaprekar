/* Independent quotient enumeration for the shifted Kaprekar map.
 * State = nonincreasing paired-difference tuple d_0>=...>=d_{m-1}, m=floor(n/2).
 * Edge computed by ordinary schoolbook arithmetic on the realizer
 *   D = d_0..d_{m-1} 0..0 (n digits), A = reverse(D),
 *   X = (D - A + c*R) mod 10^n   (two separate passes: subtract w/ borrow, add w/ carry)
 * cross-checked against unsigned __int128 arithmetic whenever n <= 38.
 * Next state = paired differences of the sorted digits of X.
 * Output per (n,c): nonzero fixed points, nonzero cycle lengths, escapes to the
 * zero tuple (= repdigit), universality, max depth, unique-cycle attractors. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static uint64_t B[80][80];
static int n, m, c;
static uint32_t *nxt, *cyc;
static uint8_t *col;
static uint64_t NS, idx_gen;
static long mism = 0;

static uint32_t rank_hist(const int *z) {
    uint64_t r = 0; int i = 0;
    for (int v = 0; v < 10; v++) for (int k = 0; k < z[v]; k++) { r += B[v + i][i + 1]; i++; }
    return (uint32_t)r;
}

static void image(const int *z, int *Xmsd /* n digits msd first */) {
    int Ds[128], Dl[128], Al[128], Kl[128], Xl[128];
    int p = 0;
    for (int v = 9; v >= 0; v--) for (int k = 0; k < z[v]; k++) Ds[p++] = v;
    while (p < n) Ds[p++] = 0;
    for (int j = 0; j < n; j++) { Dl[j] = Ds[n - 1 - j]; Al[j] = Ds[j]; }
    int borrow = 0;
    for (int j = 0; j < n; j++) {
        int t = Dl[j] - Al[j] - borrow;
        if (t < 0) { t += 10; borrow = 1; } else borrow = 0;
        Kl[j] = t;
    }
    if (borrow) { fprintf(stderr, "negative K?\n"); exit(2); }
    int carry = 0;
    for (int j = 0; j < n; j++) { int t = Kl[j] + c + carry; Xl[j] = t % 10; carry = t / 10; }
    for (int j = 0; j < n; j++) Xmsd[j] = Xl[n - 1 - j];
    if (n <= 38) {
        unsigned __int128 Dv = 0, Av = 0, P = 1, R;
        for (int j = 0; j < n; j++) { Dv = Dv * 10 + Ds[j]; Av = Av * 10 + Ds[n - 1 - j]; P *= 10; }
        R = (P - 1) / 9;
        unsigned __int128 X = (Dv - Av + (unsigned __int128)c * R) % P;
        uint64_t lo = (uint64_t)(X % (unsigned __int128)10000000000000000000ULL);
        uint64_t hi = (uint64_t)(X / (unsigned __int128)10000000000000000000ULL);
        for (int j = 0; j < n; j++) {
            int dig;
            if (j < 19) { dig = lo % 10; lo /= 10; } else { dig = hi % 10; hi /= 10; }
            if (dig != Xl[j]) { mism++; break; }
        }
    }
}

static uint32_t next_of(const int *z, int *Xmsd) {
    image(z, Xmsd);
    int cnt[10] = {0};
    for (int j = 0; j < n; j++) cnt[Xmsd[j]]++;
    int s[128], p = 0;
    for (int v = 0; v < 10; v++) for (int k = 0; k < cnt[v]; k++) s[p++] = v;
    int z2[10] = {0};
    for (int i = 0; i < m; i++) z2[s[n - 1 - i] - s[i]]++;
    return rank_hist(z2);
}

static int zz[10];
static void gen(int v, int rem) {
    if (v == 9) {
        zz[9] = rem;
        int X[128];
        uint32_t r = rank_hist(zz);
        nxt[r] = next_of(zz, X);
        idx_gen++;
        return;
    }
    for (int k = 0; k <= rem; k++) { zz[v] = k; gen(v + 1, rem - k); }
}

/* unrank via enumeration is avoided; to print a state we regenerate it */
static int target_found; static uint32_t target_rank; static int tz[10];
static void find(int v, int rem) {
    if (target_found) return;
    if (v == 9) { zz[9] = rem; if (rank_hist(zz) == target_rank) { memcpy(tz, zz, sizeof zz); target_found = 1; } return; }
    for (int k = 0; k <= rem && !target_found; k++) { zz[v] = k; find(v + 1, rem - k); }
}
static void state_of(uint32_t r, int *out) { target_found = 0; target_rank = r; find(0, m); memcpy(out, tz, sizeof tz); }

int main(int argc, char **argv) {
    int nlo = atoi(argv[1]), nhi = atoi(argv[2]);
    int clist[10], nc = 0;
    for (int i = 3; i < argc; i++) clist[nc++] = atoi(argv[i]);
    for (int i = 0; i < 80; i++) { B[i][0] = 1; for (int j = 1; j <= i; j++) B[i][j] = B[i-1][j-1] + (j <= i - 1 ? B[i-1][j] : 0); }
    for (n = nlo; n <= nhi; n++) {
        m = n / 2;
        NS = B[m + 9][9];
        nxt = malloc(sizeof(uint32_t) * NS); cyc = malloc(sizeof(uint32_t) * NS); col = malloc(NS);
        uint16_t *dep = malloc(sizeof(uint16_t) * NS);
        uint32_t *stk = malloc(sizeof(uint32_t) * 100000);
        for (int ci = 0; ci < nc; ci++) {
            c = clist[ci];
            idx_gen = 0; mism = 0;
            gen(0, m);
            if (idx_gen != NS) { fprintf(stderr, "count mismatch\n"); return 3; }
            memset(col, 0, NS);
            /* cycles */
            int ncy = 0; uint32_t cyrep[4096]; int cylen[4096];
            for (uint64_t s0 = 0; s0 < NS; s0++) {
                if (col[s0]) continue;
                int sp = 0; uint32_t x = (uint32_t)s0;
                while (!col[x]) { col[x] = 1; stk[sp++] = x; x = nxt[x]; }
                uint32_t id;
                if (col[x] == 1) {
                    int len = 1; uint32_t y = nxt[x]; while (y != x) { len++; y = nxt[y]; }
                    if (ncy >= 4096) { fprintf(stderr, "too many cycles\n"); return 4; }
                    cyrep[ncy] = x; cylen[ncy] = len; id = ncy++;
                } else id = cyc[x];
                for (int i = 0; i < sp; i++) { col[stk[i]] = 2; cyc[stk[i]] = id; }
            }
            /* zero tuple is rank 0, fixed */
            uint32_t zid = cyc[0];
            long escapes = 0;
            for (uint64_t s0 = 1; s0 < NS; s0++) if (cyc[s0] == zid) escapes++;
            int nfix = 0, nlong = 0; uint32_t fixr[8]; int lens[64]; int nl = 0;
            for (int i = 0; i < ncy; i++) {
                if (cyrep[i] == 0) continue;
                if (cylen[i] == 1) { if (nfix < 8) fixr[nfix] = cyrep[i]; nfix++; }
                else { nlong++; if (nl < 64) lens[nl++] = cylen[i]; }
            }
            int universal = (nfix == 1 && nlong == 0 && escapes == 0);
            int uniqcycle = (nfix == 0 && nlong == 1 && escapes == 0);
            printf("n=%d c=%d states=%llu fixed=%d longcycles=%d escapes=%ld mism=%ld", n, c,
                   (unsigned long long)(NS - 1), nfix, nlong, escapes, mism);
            if (nl) { printf(" lens="); for (int i = 0; i < nl && i < 24; i++) printf("%d,", lens[i]); }
            for (int i = 0; i < nfix && i < 3; i++) {
                int z[10], X[128]; state_of(fixr[i], z); image(z, X);
                printf(" fix%d=", i); for (int j = 0; j < n; j++) printf("%d", X[j]);
            }
            printf(" universal=%d uniqcycle=%d", universal, uniqcycle);
            if (universal) {
                for (uint64_t s0 = 0; s0 < NS; s0++) dep[s0] = 0xFFFF;
                dep[fixr[0]] = 0; dep[0] = 0xFFFE;
                int maxd = 0; uint32_t arg = fixr[0];
                for (uint64_t s0 = 1; s0 < NS; s0++) {
                    if (dep[s0] != 0xFFFF) continue;
                    int sp = 0; uint32_t x = (uint32_t)s0;
                    while (dep[x] == 0xFFFF) { stk[sp++] = x; x = nxt[x]; }
                    int d = dep[x];
                    for (int i = sp - 1; i >= 0; i--) dep[stk[i]] = (d >= 0xFFFE) ? 0xFFFE : ++d;
                }
                for (uint64_t s0 = 1; s0 < NS; s0++) if (dep[s0] < 0xFFFE && dep[s0] > maxd) { maxd = dep[s0]; arg = (uint32_t)s0; }
                int z[10]; state_of(arg, z);
                printf(" maxdepth=%d sharp=%d argz=", maxd, maxd + 1);
                for (int v = 0; v < 10; v++) printf("%d%s", z[v], v < 9 ? "." : "");
            }
            printf("\n"); fflush(stdout);
        }
        free(nxt); free(cyc); free(col); free(dep); free(stk);
    }
    return 0;
}

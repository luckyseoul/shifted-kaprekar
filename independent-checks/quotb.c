/* Base-b generalization of the repdigit-shifted Kaprekar map, for a quick scan:
 *   F(x) = (D(x) - A(x) + c*(b^n-1)/(b-1)) mod b^n, leading zeros kept, c in 0..b-1.
 * Same independent method as quot.c (schoolbook arithmetic on the realizer of each
 * paired-difference tuple). Prints universal pairs (one nonrepdigit fixed point that
 * attracts every nonrepdigit start) and unanimous cycles (one cycle, length>1). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static uint64_t B[200][200];
static int b, n, m, c;
static uint32_t *nxt, *cyc;
static uint8_t *col;
static uint64_t NS;
static int zz[64];

static uint32_t rank_hist(const int *z) {
    uint64_t r = 0; int i = 0;
    for (int v = 0; v < b; v++) for (int k = 0; k < z[v]; k++) { r += B[v + i][i + 1]; i++; }
    return (uint32_t)r;
}
static void image(const int *z, int *Xmsd) {
    int Ds[256], Dl[256], Al[256], Kl[256], Xl[256], p = 0;
    for (int v = b - 1; v >= 0; v--) for (int k = 0; k < z[v]; k++) Ds[p++] = v;
    while (p < n) Ds[p++] = 0;
    for (int j = 0; j < n; j++) { Dl[j] = Ds[n - 1 - j]; Al[j] = Ds[j]; }
    int borrow = 0;
    for (int j = 0; j < n; j++) { int t = Dl[j] - Al[j] - borrow; if (t < 0) { t += b; borrow = 1; } else borrow = 0; Kl[j] = t; }
    if (borrow) { fprintf(stderr, "neg\n"); exit(2); }
    int carry = 0;
    for (int j = 0; j < n; j++) { int t = Kl[j] + c + carry; Xl[j] = t % b; carry = t / b; }
    for (int j = 0; j < n; j++) Xmsd[j] = Xl[n - 1 - j];
}
static uint32_t next_of(const int *z) {
    int X[256]; image(z, X);
    int cnt[64] = {0}; for (int j = 0; j < n; j++) cnt[X[j]]++;
    int s[256], p = 0; for (int v = 0; v < b; v++) for (int k = 0; k < cnt[v]; k++) s[p++] = v;
    int z2[64] = {0}; for (int i = 0; i < m; i++) z2[s[n - 1 - i] - s[i]]++;
    return rank_hist(z2);
}
static void gen(int v, int rem) {
    if (v == b - 1) { zz[v] = rem; nxt[rank_hist(zz)] = next_of(zz); return; }
    for (int k = 0; k <= rem; k++) { zz[v] = k; gen(v + 1, rem - k); }
}
static int found; static uint32_t want; static int tz[64];
static void find(int v, int rem) {
    if (found) return;
    if (v == b - 1) { zz[v] = rem; if (rank_hist(zz) == want) { memcpy(tz, zz, sizeof zz); found = 1; } return; }
    for (int k = 0; k <= rem && !found; k++) { zz[v] = k; find(v + 1, rem - k); }
}

int main(int argc, char **argv) {
    int blo = atoi(argv[1]), bhi = atoi(argv[2]), nmax = atoi(argv[3]);
    uint64_t cap = strtoull(argv[4], 0, 10);
    for (int i = 0; i < 200; i++) { B[i][0] = 1; for (int j = 1; j <= i; j++) B[i][j] = B[i-1][j-1] + (j <= i - 1 ? B[i-1][j] : 0); }
    for (b = blo; b <= bhi; b++) {
        int lastn = 0;
        for (n = 2; n <= nmax; n++) {
            m = n / 2; NS = B[m + b - 1][b - 1];
            if (NS > cap) break;
            lastn = n;
            nxt = malloc(4 * NS); cyc = malloc(4 * NS); col = malloc(NS);
            uint32_t *stk = malloc(4 * 200000); uint16_t *dep = malloc(2 * NS);
            for (c = 0; c < b; c++) {
                gen(0, m);
                memset(col, 0, NS);
                int ncy = 0; static uint32_t rep[100000]; static int len[100000];
                for (uint64_t s0 = 0; s0 < NS; s0++) {
                    if (col[s0]) continue;
                    int sp = 0; uint32_t x = (uint32_t)s0;
                    while (!col[x]) { col[x] = 1; stk[sp++] = x; x = nxt[x]; }
                    uint32_t id;
                    if (col[x] == 1) { if (ncy >= 100000) { fprintf(stderr, "cycle overflow\n"); exit(5); } int L = 1; uint32_t y = nxt[x]; while (y != x) { L++; y = nxt[y]; } rep[ncy] = x; len[ncy] = L; id = ncy++; }
                    else id = cyc[x];
                    for (int i = 0; i < sp; i++) { col[stk[i]] = 2; cyc[stk[i]] = id; }
                }
                uint32_t zid = cyc[0]; long esc = 0;
                for (uint64_t s0 = 1; s0 < NS; s0++) if (cyc[s0] == zid) esc++;
                int nfix = 0, nlong = 0, L1 = 0; uint32_t fr = 0;
                for (int i = 0; i < ncy; i++) { if (rep[i] == 0) continue; if (len[i] == 1) { nfix++; fr = rep[i]; } else { nlong++; L1 = len[i]; } }
                if (esc == 0 && nfix + nlong == 1) {
                    if (nfix == 1) {
                        for (uint64_t s0 = 0; s0 < NS; s0++) dep[s0] = 0xFFFF;
                        dep[fr] = 0; int maxd = 0;
                        for (uint64_t s0 = 1; s0 < NS; s0++) {
                            if (dep[s0] != 0xFFFF) continue;
                            int sp = 0; uint32_t x = (uint32_t)s0;
                            while (dep[x] == 0xFFFF) { stk[sp++] = x; x = nxt[x]; }
                            int d = dep[x]; for (int i = sp - 1; i >= 0; i--) dep[stk[i]] = ++d;
                        }
                        for (uint64_t s0 = 1; s0 < NS; s0++) if (dep[s0] > maxd) maxd = dep[s0];
                        found = 0; want = fr; find(0, m); int X[256]; image(tz, X);
                        printf("b=%d n=%d c=%d UNIVERSAL fixed=", b, n, c);
                        for (int j = 0; j < n; j++) printf("%c", X[j] < 10 ? '0' + X[j] : 'A' + X[j] - 10);
                        printf(" sharp=%d\n", maxd + 1);
                    } else printf("b=%d n=%d c=%d unanimous-cycle len=%d\n", b, n, c, L1);
                    fflush(stdout);
                }
            }
            free(nxt); free(cyc); free(col); free(stk); free(dep);
        }
        printf("b=%d scanned n=2..%d all c\n", b, lastn); fflush(stdout);
    }
    return 0;
}

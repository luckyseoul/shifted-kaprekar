/* Exact distribution of iteration counts over all 10^n - 10 nonrepdigit starts
 * for a universal pair (n,c). Steps(x) = 0 if x is the attractor, else 1 + depth(Q(x)),
 * where depth is the hitting depth in the paired-difference quotient graph.
 * Counts are exact (unsigned __int128 multinomials over all digit multisets). */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
typedef unsigned __int128 u128;
static uint64_t B[80][80];
static int n, m, c;
static uint32_t *nxt;
static uint16_t *dep;
static int zz[10];
static uint32_t rank_hist(const int *z) {
    uint64_t r = 0; int i = 0;
    for (int v = 0; v < 10; v++) for (int k = 0; k < z[v]; k++) { r += B[v + i][i + 1]; i++; }
    return (uint32_t)r;
}
static void image(const int *z, int *X) {
    int Ds[128], Kl[128], p = 0;
    for (int v = 9; v >= 0; v--) for (int k = 0; k < z[v]; k++) Ds[p++] = v;
    while (p < n) Ds[p++] = 0;
    int borrow = 0;
    for (int j = 0; j < n; j++) { int t = Ds[n-1-j] - Ds[j] - borrow; if (t < 0) { t += 10; borrow = 1; } else borrow = 0; Kl[j] = t; }
    int carry = 0;
    for (int j = 0; j < n; j++) { int t = Kl[j] + c + carry; X[n-1-j] = t % 10; carry = t / 10; }
}
static uint32_t q_of_counts(const int *cnt) {
    int s[128], p = 0, z2[10] = {0};
    for (int v = 0; v < 10; v++) for (int k = 0; k < cnt[v]; k++) s[p++] = v;
    for (int i = 0; i < m; i++) z2[s[n-1-i] - s[i]]++;
    return rank_hist(z2);
}
static void gen(int v, int rem) {
    if (v == 9) { zz[9] = rem; int X[128], cnt[10] = {0}; image(zz, X);
        for (int j = 0; j < n; j++) cnt[X[j]]++;
        nxt[rank_hist(zz)] = q_of_counts(cnt); return; }
    for (int k = 0; k <= rem; k++) { zz[v] = k; gen(v + 1, rem - k); }
}
static u128 FACT[64];
static u128 hist[256];
static int h[10];
static void multisets(int v, int rem) {
    if (v == 9) {
        h[9] = rem;
        int distinct = 0; for (int i = 0; i < 10; i++) if (h[i]) distinct++;
        if (distinct < 2) return;              /* repdigit */
        u128 w = FACT[n]; for (int i = 0; i < 10; i++) w /= FACT[h[i]];
        uint32_t z = q_of_counts(h);
        hist[1 + dep[z]] += w;
        return;
    }
    for (int k = 0; k <= rem; k++) { h[v] = k; multisets(v + 1, rem - k); }
}
static void pr(u128 x) { char buf[64]; int p = 63; buf[p] = 0; if (!x) buf[--p] = '0'; while (x) { buf[--p] = '0' + (int)(x % 10); x /= 10; } printf("%s", buf + p); }
int main(int argc, char **argv) {
    n = atoi(argv[1]); c = atoi(argv[2]); m = n / 2;
    for (int i = 0; i < 80; i++) { B[i][0] = 1; for (int j = 1; j <= i; j++) B[i][j] = B[i-1][j-1] + (j <= i-1 ? B[i-1][j] : 0); }
    FACT[0] = 1; for (int i = 1; i < 40; i++) FACT[i] = FACT[i-1] * (u128)i;
    uint64_t NS = B[m + 9][9];
    nxt = malloc(4 * NS); dep = malloc(2 * NS);
    gen(0, m);
    /* root = unique nonzero fixed state */
    uint32_t root = 0; int nroot = 0;
    for (uint64_t s = 1; s < NS; s++) if (nxt[s] == s) { root = (uint32_t)s; nroot++; }
    if (nroot != 1) { fprintf(stderr, "not a single fixed state\n"); return 1; }
    for (uint64_t s = 0; s < NS; s++) dep[s] = 0xFFFF;
    dep[root] = 0;
    uint32_t *stk = malloc(4 * 100000);
    for (uint64_t s = 1; s < NS; s++) {
        if (dep[s] != 0xFFFF) continue;
        int sp = 0; uint32_t x = (uint32_t)s;
        while (dep[x] == 0xFFFF) { stk[sp++] = x; x = nxt[x]; if (x == 0 || sp > 99999) { fprintf(stderr, "escape/cycle\n"); return 2; } }
        int d = dep[x]; for (int i = sp - 1; i >= 0; i--) dep[stk[i]] = ++d;
    }
    multisets(0, n);
    hist[1] -= 1; hist[0] += 1;            /* the attractor itself takes 0 steps */
    u128 tot = 0; int mx = 0; double mean = 0;
    for (int k = 0; k < 256; k++) if (hist[k]) { tot += hist[k]; mx = k; }
    for (int k = 0; k < 256; k++) mean += (double)k * ((double)hist[k] / (double)tot);
    printf("n=%d c=%d total=", n, c); pr(tot); printf(" max=%d mean=%.4f\n", mx, mean);
    for (int k = 0; k <= mx; k++) { printf("%d:", k); pr(hist[k]); printf(k < mx ? " " : "\n"); }
    return 0;
}

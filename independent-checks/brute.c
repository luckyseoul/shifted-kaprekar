/* Quotient-free brute force: every x in [0,10^n) for n<=8, all shifts c.
 * F(x) = (D(x) - A(x) + c*R) mod 10^n, leading zeros kept.
 * Reports, per (n,c): nonrepdigit fixed points, cycle lengths, escapes to the
 * repdigit fixed point cR, universality, max steps to the attractor and one
 * attaining start. */
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>

static uint32_t P10[11];

static uint32_t F(uint32_t x, int n, int c, uint32_t R) {
    int cnt[10] = {0};
    for (int i = 0; i < n; i++) { cnt[x % 10]++; x /= 10; }
    uint64_t D = 0, A = 0;
    for (int v = 9; v >= 0; v--) for (int k = 0; k < cnt[v]; k++) D = D * 10 + v;
    for (int v = 0; v <= 9; v++) for (int k = 0; k < cnt[v]; k++) A = A * 10 + v;
    return (uint32_t)((D - A + (uint64_t)c * R) % P10[n]);
}

static int is_rep(uint32_t x, int n) {
    int d = x % 10;
    for (int i = 0; i < n; i++) { if ((int)(x % 10) != d) return 0; x /= 10; }
    return 1;
}

int main(int argc, char **argv) {
    int nlo = atoi(argv[1]), nhi = atoi(argv[2]);
    P10[0] = 1; for (int i = 1; i <= 10; i++) P10[i] = P10[i-1] * 10;
    for (int n = nlo; n <= nhi; n++) {
        uint32_t N = P10[n], R = (P10[n] - 1) / 9;
        uint32_t *nx = malloc(sizeof(uint32_t) * N);
        uint8_t *col = malloc(N);
        uint16_t *dep = malloc(sizeof(uint16_t) * N);
        for (int c = 0; c <= 9; c++) {
            for (uint32_t x = 0; x < N; x++) nx[x] = F(x, n, c, R);
            memset(col, 0, N);
            int nfix = 0, ncyc = 0, cyclens[64]; uint32_t fixv[64], cycrep[64];
            /* find cycles: walk, mark gray(1), black(2) */
            uint32_t *stack = malloc(sizeof(uint32_t) * 4096);
            for (uint32_t s = 0; s < N; s++) {
                if (col[s]) continue;
                int sp = 0; uint32_t x = s;
                while (!col[x]) { col[x] = 1; stack[sp++] = x; x = nx[x]; if (sp >= 4096) { fprintf(stderr, "deep\n"); exit(1);} }
                if (col[x] == 1) { /* new cycle through x */
                    int len = 1; uint32_t y = nx[x]; while (y != x) { len++; y = nx[y]; }
                    if (!is_rep(x, n)) {
                        if (len == 1) { if (nfix < 64) fixv[nfix] = x; nfix++; }
                        else { if (ncyc < 64) { cyclens[ncyc] = len; cycrep[ncyc] = x; } ncyc++; }
                    }
                }
                for (int i = 0; i < sp; i++) col[stack[i]] = 2;
            }
            free(stack);
            /* escapes: any nonrepdigit x whose orbit hits a repdigit */
            long esc = 0;
            /* universality */
            int universal = (nfix == 1 && ncyc == 0);
            uint32_t root = nfix ? fixv[0] : 0;
            int maxd = -1; uint32_t arg = 0;
            if (universal) {
                /* depth via memo: dep=0xFFFF unknown */
                for (uint32_t x = 0; x < N; x++) dep[x] = is_rep(x, n) ? 0xFFFE : 0xFFFF;
                dep[root] = 0;
                uint32_t *st = malloc(sizeof(uint32_t) * 4096);
                for (uint32_t s = 0; s < N; s++) {
                    if (dep[s] != 0xFFFF) continue;
                    int sp = 0; uint32_t x = s;
                    while (dep[x] == 0xFFFF) { st[sp++] = x; x = nx[x]; if (sp >= 4096) { fprintf(stderr, "deep2\n"); exit(1);} }
                    int d = dep[x];
                    for (int i = sp - 1; i >= 0; i--) { dep[st[i]] = (d >= 0xFFFE) ? 0xFFFE : ++d; }
                }
                free(st);
                for (uint32_t s = 0; s < N; s++) {
                    if (is_rep(s, n)) continue;
                    if (dep[s] >= 0xFFFE) { esc++; continue; }
                    if (dep[s] > maxd) { maxd = dep[s]; arg = s; }
                }
                if (esc) universal = 0;
            }
            printf("n=%d c=%d fixed=%d cycles=%d", n, c, nfix, ncyc);
            if (nfix) { printf(" fixvals="); for (int i = 0; i < nfix && i < 6; i++) printf("%0*u,", n, fixv[i]); }
            if (ncyc) { printf(" cyclens="); for (int i = 0; i < ncyc && i < 12; i++) printf("%d,", cyclens[i]); }
            printf(" universal=%d", universal);
            if (universal) printf(" maxsteps=%d attained_by=%0*u", maxd, n, arg);
            printf("\n");
            fflush(stdout);
        }
        free(nx); free(col); free(dep);
    }
    return 0;
}

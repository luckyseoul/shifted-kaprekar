/* Independent column-level check of the overflow note at every width 3..NMAX.
 *
 * For every multiset of n decimal digits this program forms the columns of
 * D - A + c*R_n directly (D and A are the descending and ascending arrangements),
 * propagates carries, and tests whether the n-digit result has the same digit
 * multiset. No paired differences, gap vectors or charts are used.
 *
 * For each non-repdigit fixed point it checks:
 *   c >= 3            the sum overflows past 10^n;
 *   c in {3,6,9}      the digit sum is 2 mod 3;
 *   c in {1,2}, no overflow   every digit is >= c and x - c*R_n = D - A;
 *   c = 0             some digit is >= 7;
 *   c >= 1 balanced   overflow and c*n = 1 (mod 9).
 * It prints every balanced fixed point and exits non-zero on any failure.
 *
 *   gcc -O2 -o overflow_brute overflow_brute.c && ./overflow_brute 22
 */
#include <stdio.h>
#include <stdlib.h>

static int n, nmax, failures;
static int a[64], h[10];
static long long fixed_count[10], multisets;

static void fail(const char *what, int c) {
    printf("FAIL n=%d c=%d: %s\n", n, c, what);
    failures++;
}

static void test(void) {
    multisets++;
    for (int d = 0; d < 10; d++)
        if (h[d] == n) return;                      /* repdigit */
    for (int c = 0; c < 10; c++) {
        int out[64], q = 0, cnt[10] = {0}, sum = 0;
        for (int j = 0; j < n; j++) {               /* column j from the units */
            int t = a[j] - a[n - 1 - j] + c + q;    /* D has a[j], A has a[n-1-j] */
            q = (t >= 10) - (t < 0);
            t -= 10 * q;
            out[j] = t;
            cnt[t]++;
            sum += t;
        }
        int same = 1;
        for (int d = 0; d < 10; d++) same &= cnt[d] == h[d];
        if (!same) continue;
        fixed_count[c]++;
        int eps = q, lo = 9, hi = 0;
        for (int j = 0; j < n; j++) { if (out[j] < lo) lo = out[j]; if (out[j] > hi) hi = out[j]; }
        int balanced = sum == 9 * ((n + 1) / 2);
        if (c >= 3 && eps != 1) fail("no overflow at shift >= 3", c);
        if ((c == 3 || c == 6 || c == 9) && sum % 3 != 2) fail("digit sum not 2 mod 3", c);
        if ((c == 1 || c == 2) && eps == 0) {
            if (lo < c) fail("digit below the shift without overflow", c);
            /* x - c*R_n digitwise must equal D - A, i.e. the c = 0 columns. */
            int r = 0;
            for (int j = 0; j < n; j++) {
                int t = a[j] - a[n - 1 - j] + r;
                r = -(t < 0);
                t += 10 * (t < 0);
                if (t != out[j] - c) { fail("x - cR is not D - A", c); break; }
            }
        }
        if (c == 0 && hi < 7) fail("ordinary fixed point without a digit >= 7", c);
        if (c >= 1 && balanced) {
            if (eps != 1) fail("balanced without overflow", c);
            if (c * n % 9 != 1) fail("balanced with c*n != 1 mod 9", c);
            printf("balanced n=%d c=%d ", n, c);
            for (int j = n - 1; j >= 0; j--) putchar('0' + out[j]);
            putchar('\n');
        }
    }
}

static void rec(int pos, int digit) {          /* nondecreasing digit strings a[0..n-1] */
    if (pos == n) { test(); return; }
    for (int d = digit; d < 10; d++) {
        a[pos] = d; h[d]++;
        rec(pos + 1, d);
        h[d]--;
    }
}

int main(int argc, char **argv) {
    nmax = argc > 1 ? atoi(argv[1]) : 22;
    if (nmax > 60) { printf("width too large\n"); return 2; }
    for (n = 3; n <= nmax; n++) rec(0, 0);
    printf("widths 3-%d: %lld digit multisets; fixed points by shift:", nmax, multisets);
    for (int c = 0; c < 10; c++) printf(" %lld", fixed_count[c]);
    printf("\n%s\n", failures ? "FAILED" : "PASS");
    return failures != 0;
}

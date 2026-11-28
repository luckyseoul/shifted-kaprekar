/* Every non-repdigit fixed point of F_{n,c} at one width, by direct enumeration of gap words.
 *
 * For each nonzero multiset of m = floor(n/2) paired differences the columns of
 * K_n + c*R_n are formed and carried, the n output digits are paired from the outside
 * in, and the output differences are compared with the input. The program prints every
 * balanced fixed point (digit sum 9*ceil(n/2)) with its overflow bit, and the total.
 * It is independent of the chart equations used in verify_overflow_residue.py.
 *
 *   gcc -O2 -o fixed_points_at_width fixed_points_at_width.c
 *   ./fixed_points_at_width 55 1      # expect no balanced fixed point
 */
#include <stdio.h>
#include <stdlib.h>

static int n, m, c, asc[64], zin[10];
static long long words, fixed, balanced;

static void test(void) {
    int desc[64];
    words++;
    for (int i = 0; i < m; i++) desc[i] = asc[m - 1 - i];
    int out[128], q = 0, cnt[10] = {0}, sum = 0;
    for (int j = 0; j < n; j++) {
        int u = j < m ? c - desc[j] : j >= n - m ? c + desc[n - 1 - j] : c;
        int t = u + q;
        q = (t >= 10) - (t < 0);
        t -= 10 * q;
        out[j] = t;
        cnt[t]++;
        sum += t;
    }
    int zout[10] = {0}, lo = 0, hi = 9;
    for (int k = 0; k < m; k++) {
        while (!cnt[lo]) lo++;
        cnt[lo]--;
        while (!cnt[hi]) hi--;
        cnt[hi]--;
        zout[hi - lo]++;
    }
    for (int d = 0; d < 10; d++)
        if (zout[d] != zin[d]) return;
    fixed++;
    if (sum == 9 * ((n + 1) / 2)) {
        balanced++;
        printf("balanced n=%d c=%d overflow=%d ", n, c, q);
        for (int j = n - 1; j >= 0; j--) putchar('0' + out[j]);
        putchar('\n');
    }
}

static void rec(int pos, int from) {
    if (pos == m) {
        if (asc[m - 1] > 0) test();     /* skip the all-zero gap word */
        return;
    }
    for (int d = from; d < 10; d++) {
        asc[pos] = d; zin[d]++;
        rec(pos + 1, d);
        zin[d]--;
    }
}

int main(int argc, char **argv) {
    if (argc != 3) { fprintf(stderr, "usage: %s width shift\n", argv[0]); return 2; }
    n = atoi(argv[1]); c = atoi(argv[2]); m = n / 2;
    if (n < 2 || n > 120 || c < 0 || c > 9) { fprintf(stderr, "out of range\n"); return 2; }
    rec(0, 0);
    printf("n=%d c=%d: %lld gap words, %lld non-repdigit fixed points, %lld balanced\n",
           n, c, words, fixed, balanced);
    return 0;
}

#!/usr/bin/env python3
"""Near-repdigit defect dynamics for F_{n,c}, c = 1..9 (Theorem 6.1 of
notes/structural-analysis.md).

A state whose nonzero paired differences are D = (d_0 >= ... >= d_{k-1} > 0) writes
2k+1 digits that depend only on D and c: k low-half digits, k high-half digits and
the first zero column.  Let U and W be those above and below c.  The nonzero part
of the image is width independent when m = floor(n/2) >= max(k+1, |U|, |W|), that
is when n >= threshold(D) = 2*max(k+1, |U|, |W|); n >= 4k+2 always suffices.
Below the threshold the image can depend on n: for c = 1 and D = (2,1,1), |U| = 6,
n = 10 gives (9,8,8,2) and every n >= 12 gives (9,8,8,2,1,1).

The script
  1. checks the defect map against the real map for every D with k <= K and every
     c, at five widths from the threshold upward;
  2. counts the patterns whose real image differs at some width between 2k+2 and
     the threshold, so the bound is needed;
  3. lists the fixed patterns and cycles of the defect map with k <= K, and checks
     each one on the real map at its realisation threshold (both parities).
     These are statements about defect size at most K only.
Exits with status 1 if any comparison or cycle check fails.
Usage: near_repdigit.py [K]   (default 9)"""
import sys, itertools

def defect_digits(D, c):
    low, b = [], 0
    for d in D:
        v = c - d - b
        low.append(v % 10); b = 1 if v < 0 else 0
    extra = c - b                      # first zero column; c >= 1 absorbs the borrow
    high, g = [], 0
    for d in reversed(D):
        v = c + d + g
        high.append(v % 10); g = 1 if v >= 10 else 0
    return low + [extra] + high

def defect_image(D, c):
    digits = defect_digits(D, c)
    U = sorted([x for x in digits if x > c], reverse=True)
    W = sorted([x for x in digits if x < c])
    out = [(U[i] if i < len(U) else c) - (W[i] if i < len(W) else c)
           for i in range(max(len(U), len(W)))]
    return tuple(sorted(out, reverse=True)), U, W

def threshold(D, c):
    _, U, W = defect_image(D, c)
    return 2 * max(len(D) + 1, len(U), len(W))

def F(digs, c):
    n = len(digs); s = sorted(digs, reverse=True)
    D = int(''.join(map(str, s))); A = int(''.join(map(str, s[::-1])))
    return [int(ch) for ch in str((D - A + c * (10 ** n - 1) // 9) % 10 ** n).zfill(n)]

def real_image(D, c, n):
    y = F(list(D) + [0] * (n - len(D)), c)
    s = sorted(y, reverse=True)
    return tuple(x for x in sorted((s[i] - s[n - 1 - i] for i in range(n // 2)), reverse=True) if x)

K = int(sys.argv[1]) if len(sys.argv) > 1 else 9
patterns = [tuple(sorted(t, reverse=True)) for k in range(1, K + 1)
            for t in itertools.combinations_with_replacement(range(1, 10), k)]

# 1-2. the theorem, on every pattern
agree_bad = 0; needed = 0; checks = 0
for c in range(1, 10):
    for D in patterns:
        Dp = defect_image(D, c)[0]; n0 = threshold(D, c)
        for n in (n0, n0 + 1, n0 + 2, n0 + 3, n0 + 11):
            checks += 1
            if real_image(D, c, n) != Dp: agree_bad += 1
        if any(real_image(D, c, n) != Dp for n in range(2 * len(D) + 2, n0)):
            needed += 1
print(f"Theorem 6.1 on all {len(patterns)} patterns with k <= {K}, c = 1..9: "
      f"{checks} real-map comparisons at or above the threshold, mismatches {agree_bad}")
print(f"patterns whose real image differs somewhere between 2k+2 and the threshold: {needed}")
print("example: c=1, D=(2,1,1): threshold", threshold((2, 1, 1), 1),
      "| n=10:", real_image((2, 1, 1), 1, 10), "| n=12:", real_image((2, 1, 1), 1, 12),
      "| defect map:", defect_image((2, 1, 1), 1)[0])

# 3. fixed patterns and cycles with k <= K
S = set(patterns)
cycle_bad = 0
for c in range(1, 10):
    cycles = set()
    for D in patterns:
        seen = {}; cur = D; i = 0
        while cur in S and cur not in seen:
            seen[cur] = i; cur = defect_image(cur, c)[0]; i += 1
        if cur in seen:
            cyc = [x for x, j in sorted(seen.items(), key=lambda t: t[1]) if j >= seen[cur]]
            j0 = min(range(len(cyc)), key=lambda j: cyc[j])
            cycles.add(tuple(cyc[j0:] + cyc[:j0]))
    cycles = sorted(cycles, key=lambda t: (len(t), t))
    nfix = sum(1 for t in cycles if len(t) == 1)
    print(f"c={c}: {nfix} fixed patterns, {len(cycles) - nfix} cycles (defect size <= {K}; larger defects not searched)")
    for cyc in cycles:
        n0 = max(threshold(D, c) for D in cyc)
        ok = True
        for n in (n0, n0 + 1):
            for i, D in enumerate(cyc):
                ok &= real_image(D, c, n) == cyc[(i + 1) % len(cyc)]
        cycle_bad += not ok
        print(f"   length {len(cyc):2d}  first {cyc[0]}  realised for n >= {n0}  real map at n0, n0+1: {'OK' if ok else 'FAIL'}")
print(f"comparison mismatches: {agree_bad}; cycle checks failed: {cycle_bad}")
print('RESULT:', 'PASS' if agree_bad == 0 and cycle_bad == 0 else 'FAIL')
sys.exit(0 if agree_bad == 0 and cycle_bad == 0 else 1)

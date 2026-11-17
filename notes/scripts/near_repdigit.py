#!/usr/bin/env python3
"""Near-repdigit defect dynamics for F_{n,c}, c=1..9.

A state with k nonzero paired differences D=(d_0>=...>=d_{k-1}>0) and at least
two zero pairs has, for every width n >= 2k+4, an image whose non-c digits depend
only on D (not on n): the units-side borrow chain, one 'first zero column' digit,
and the top carry chain.  This file computes that finite map, its fixed points and
cycles, and cross-checks each one against the real map at several widths.
"""
import sys, itertools
from functools import lru_cache

def defect_image(D, c):
    low, b = [], 0
    for d in D:
        v = c - d - b
        low.append(v % 10); b = 1 if v < 0 else 0
    extra = c - b                       # first zero column (c>=1 so no further borrow)
    high, g = [], 0
    for d in reversed(D):
        v = c + d + g
        high.append(v % 10); g = 1 if v >= 10 else 0
    digits = low + [extra] + high
    U = sorted([x for x in digits if x > c], reverse=True)
    W = sorted([x for x in digits if x < c])
    out = []
    for i in range(max(len(U), len(W))):
        top = U[i] if i < len(U) else c
        bot = W[i] if i < len(W) else c
        out.append(top - bot)
    return tuple(sorted([d for d in out if d > 0], reverse=True)), g

def F_digits(xs, c):
    n = len(xs); s = sorted(xs, reverse=True)
    D = int(''.join(map(str, s))); A = int(''.join(map(str, s[::-1])))
    y = (D - A + c * int('1' * n)) % 10**n
    return [int(ch) for ch in str(y).zfill(n)]

def realize_D(D, c, n):
    # build a digit string whose paired differences are D followed by zeros, with
    # middle digits equal to c (any realisation works: F depends only on z)
    m = n // 2
    hi, lo = [], []
    for d in D:
        # choose pair (a, a-d) with a in [d, 9]; pick a = max(d, c) clipped
        a = min(9, max(d, c)); hi.append(a); lo.append(a - d)
    k = len(D)
    xs = hi + [c] * (n - 2 * k) + lo
    return xs

def pd(xs):
    s = sorted(xs, reverse=True); n = len(s)
    return tuple(sorted([s[i] - s[n - 1 - i] for i in range(n // 2) if s[i] - s[n - 1 - i] > 0], reverse=True))

def check_real(D, c, widths):
    ok = True
    for n in widths:
        xs = realize_D(D, c, n)
        assert pd(xs) == D, (D, xs)
        nxt = pd(F_digits(xs, c))
        if nxt != defect_image(D, c)[0]:
            ok = False
    return ok

K = int(sys.argv[1]) if len(sys.argv) > 1 else 9
for c in range(1, 10):
    states = [()]
    for k in range(1, K + 1):
        states += [tuple(sorted(t, reverse=True)) for t in itertools.combinations_with_replacement(range(1, 10), k)]
    S = set(states)
    fixed, cycles = [], set()
    for D in states:
        # follow orbit while it stays within size K
        seen = {}
        cur = D; i = 0
        while cur in S and cur not in seen:
            seen[cur] = i; cur = defect_image(cur, c)[0]; i += 1
        if cur in seen:
            cyc = [x for x, j in sorted(seen.items(), key=lambda t: t[1]) if j >= seen[cur]]
            mn = min(range(len(cyc)), key=lambda j: cyc[j])
            cyc = tuple(cyc[mn:] + cyc[:mn])
            cycles.add(cyc)
    cycles = sorted(cycles, key=lambda t: (len(t), t))
    desc = []
    for cyc in cycles:
        if cyc == ((),):
            continue
        real = all(check_real(D, c, [2 * len(D) + 6, 2 * len(D) + 7, 2 * len(D) + 12]) for D in cyc)
        desc.append((len(cyc), cyc, real))
    print(f"c={c}: {len([d for d in desc if d[0]==1])} fixed, {len([d for d in desc if d[0]>1])} cycles (defect size <= {K})")
    for L, cyc, real in desc:
        sizes = [len(D) for D in cyc]
        print(f"   len {L}  real-map check {'OK' if real else 'FAIL'}  first: {cyc[0]}  sizes {sizes}")

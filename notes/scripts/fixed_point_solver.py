#!/usr/bin/env python3
"""Complete fixed-point solver for Phi_c (c = 1..9) in mirror-sum coordinates.

Three regimes cover every non-repdigit state z (v_max = largest, v_min = smallest
paired difference present, v_f = largest present value < c, v_g = smallest present
value >= 10-c):

  A  v_max > c > v_min   h = bulk(s) + B1(v_max) + B2(v_f) + B6(v_g)
  B  v_max <= c          h = bulk(s) with the z_c digits of the d=c run written as
                         0 instead of 9 (B3), + B6(v_g)
  C  v_min >= c, v_max > c (the borrow chain crosses the middle): enumerated directly;
     the support lies in {c,...,9}, so this regime is small.

bulk(s)[k] = s_{dist9(k,c)} for k != c and 2*s_0 + e for k = c (k = 1..9).
B1 moves one digit r(c-v_max) -> +1, B2 moves r(c-v_f) -> -1, B6 moves r(c+v_g) -> -1,
with r(k) = ((k-1) mod 9) + 1.  Regimes A and B are solved over all mirror-sum
vectors s (C(m+4,4) of them) and the few boundary values, instead of over all
C(m+9,9) states.  Every solution is re-checked with the numeric map.

Usage:  fixed_point_solver.py C N [N ...]      list all fixed points
        fixed_point_solver.py validate          compare with the exhaustive dumps
"""
import os, sys, gzip, json, itertools
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, '..', '..', 'independent-checks')]
from indep_core import realize, F, Q

def r(k): return (k - 1) % 9 + 1

def compositions(m, parts):
    if parts == 1:
        yield (m,); return
    for first in range(m + 1):
        for rest in compositions(m - first, parts - 1):
            yield (first,) + rest

def pair(h, m):
    """paired differences of a digit histogram (largest with smallest), m pairs"""
    z = [0] * 10; top = list(h); bot = list(h); i = 0; a = 9; b = 0
    while i < m:
        while top[a] == 0: a -= 1
        while bot[b] == 0: b += 1
        k = min(top[a], bot[b], m - i)
        z[a - b] += k; top[a] -= k; bot[b] -= k; i += k
    return z

def bulk(s, e, c):
    h = [0] * 10
    for k in range(1, 10):
        h[k] = (2 * s[0] + e) if k == c else s[min((k - c) % 9, (c - k) % 9)]
    return h

def boundary(z, c):
    S = [v for v in range(10) if z[v]]
    lo = [v for v in S if v < c]; hi = [v for v in S if v >= 10 - c]
    return max(S), min(S), (max(lo) if lo else None), (min(hi) if hi else None)

def mirror(z): return tuple(z[j] + z[9 - j] for j in range(5))

def hist_A(s, e, c, vmax, vf, vg):
    h = bulk(s, e, c)
    u = r(c - vmax); h[u] -= 1; h[u + 1] += 1
    u = r(c - vf); h[u] -= 1; h[u - 1] += 1
    if vg is not None:
        w = r(c + vg); h[w] -= 1; h[w - 1] += 1
    return h

def hist_B(s, e, c, zc, vg):
    h = bulk(s, e, c); h[9] -= zc; h[0] += zc
    if vg is not None:
        w = r(c + vg); h[w] -= 1; h[w - 1] += 1
    return h

def hist_C(s, e, c, vmax, vmin, vg, z):
    """Regime C (v_min >= c < v_max): the borrow chain crosses the middle.
    Needs z itself only in the sub-case e = 0, v_min = 10 - c, where every present
    difference is >= 10 - c, its mirror partner is absent, and z is fixed by s."""
    h = bulk(s, e, c)
    u = r(c - vmax); h[u] -= 1; h[u + 1] += 1                 # B1
    if e == 1:
        h[c] -= 1; h[c - 1] += 1                               # middle absorbs the borrow
        if vg is not None:
            w = r(c + vg); h[w] -= 1; h[w - 1] += 1            # B6
        return h
    t = c + vmin                                               # first high column gets c+v_min-1
    if t <= 9:
        h[t] -= 1; h[t - 1] += 1
        if vg is not None:
            w = r(c + vg); h[w] -= 1; h[w - 1] += 1
    elif t == 10:
        h[1] -= 1; h[9] += 1                                   # writes 9, no carry
        nxt = vmin if z[vmin] >= 2 else next((v for v in range(vmin + 1, 10) if z[v]), None)
        if nxt is not None:
            w = r(c + nxt); h[w] -= 1; h[w - 1] += 1           # carry starts one column later
    else:
        w = r(t); h[w] -= 1; h[w - 2] += 1                     # borrow and carry start together
    return h

def is_fixed(z, c, e):
    return sum(z[1:]) > 0 and tuple(Q(F(realize(tuple(z), e), c))) == tuple(z)

def regime_A(n, c, rigid_only=False):
    m, e = n // 2, n % 2; out = set()
    for s in compositions(m, 5):
        for vmax in ([9] if rigid_only else range(c + 1, 10)):
            for vf in range(0, c):
                for vg in [None] + list(range(10 - c, 10)):
                    if rigid_only and vf != c - 1 and vg != 10 - c:
                        continue            # a rigid state needs a zero digit (Prop. 4)
                    h = hist_A(s, e, c, vmax, vf, vg)
                    if min(h) < 0: continue
                    z = pair(h, m)
                    if mirror(z) != s or sum(z[1:]) == 0: continue
                    bm, bn, bf, bg = boundary(z, c)
                    if bm == vmax and bn < c and bf == vf and bg == vg:
                        out.add(tuple(z))
    return {z for z in out if is_fixed(z, c, e)}

def regime_B(n, c):
    m, e = n // 2, n % 2; out = set(); jc = min(c % 9, (-c) % 9)
    for s in compositions(m, 5):
        for zc in range(0, s[jc] + 1):
            for vg in [None] + list(range(10 - c, c + 1)):
                h = hist_B(s, e, c, zc, vg)
                if min(h) < 0: continue
                z = pair(h, m)
                if mirror(z) != s or sum(z[1:]) == 0: continue
                bm, bn, bf, bg = boundary(z, c)
                if bm <= c and z[c] == zc and bg == vg:
                    out.add(tuple(z))
    return {z for z in out if is_fixed(z, c, e)}

def regime_C(n, c):
    m, e = n // 2, n % 2; out = set()
    for comb in itertools.combinations_with_replacement(range(c, 10), m):
        z = [0] * 10
        for v in comb: z[v] += 1
        if max(comb) > c and is_fixed(z, c, e): out.add(tuple(z))
    return out

def all_fixed(n, c, with_C=True):
    res = regime_A(n, c) | regime_B(n, c)
    if with_C: res |= regime_C(n, c)
    return res

def validate():
    rows = []
    with gzip.open(os.path.join(HERE, '..', 'data', 'attractors_c1-9_n5-37.jsonl.gz'), 'rt') as fh:
        rows += [json.loads(l) for l in fh]
    rows += [json.loads(l) for l in open(os.path.join(HERE, '..', 'data', 'attractors_c7_n38-47.jsonl'))]
    exact = {}
    for rr in rows:
        exact.setdefault((rr['c'], rr['n']), set())
        if rr['len'] == 1: exact[(rr['c'], rr['n'])].add(tuple(rr['members'][0]))
    bad = 0
    for (c, n), fx in sorted(exact.items()):
        got = all_fixed(n, c)
        if got != fx:
            bad += 1; print('MISMATCH', c, n, sorted(fx - got), sorted(got - fx))
    print(f'validated {len(exact)} (c,n) cases against exhaustive enumeration: mismatches = {bad}')
    return bad

if __name__ == '__main__':
    if sys.argv[1] == 'validate':
        sys.exit(1 if validate() else 0)
    c = int(sys.argv[1])
    for n in map(int, sys.argv[2:]):
        fx = sorted(all_fixed(n, c, with_C=(c != 7)))
        print(n, len(fx), ' '.join('(' + ','.join(map(str, z)) + ')' for z in fx), flush=True)

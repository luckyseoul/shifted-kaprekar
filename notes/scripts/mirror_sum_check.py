#!/usr/bin/env python3
"""Theorem 1 check: for c = 1..9 the next state Phi_c(z) depends only on the mirror sums
s_j = z_j + z_{9-j} and the boundary key (v_min, v_max, v_f, v_g, [z_c>0], z_c if v_max<=c).
Exhaustive over all non-repdigit states with m <= M, both parities.  c = 0 needs z_0 as well."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "independent-checks")]
from indep_core import num_next
def comps(m, k=10):
    if k == 1: yield (m,); return
    for a in range(m + 1):
        for rest in comps(m - a, k - 1): yield (a,) + rest
def s_of(z): return tuple(z[j] + z[9 - j] for j in range(5))
def key(z, c):
    S = [v for v in range(10) if z[v]]
    vmax, vmin = max(S), min(S)
    vf = max([v for v in S if v < c], default=None)
    vg = min([v for v in S if v >= 10 - c], default=None)
    return (s_of(z), vmin, vmax, vf, vg, z[c] > 0, z[c] if vmax <= c else None)
M = int(sys.argv[1]) if len(sys.argv) > 1 else 9; tot = 0; tot1 = 0
for c in range(10):
    for e in (0, 1):
        img = {}; bad = 0; ns = 0
        for m in range(1, M + 1):
            for z in comps(m):
                if sum(z[1:]) == 0: continue
                ns += 1; w = num_next(z, c, e); k = key(z, c)
                if img.setdefault(k, w) != w: bad += 1
        tot += bad; tot1 += bad if c >= 1 else 0
        print(f"c={c} e={e} states={ns} keys={len(img)} conflicts={bad}", flush=True)
print("TOTAL CONFLICTS (all c)", tot)
print("CONFLICTS FOR c = 1..9:", tot1, "->", "PASS" if tot1 == 0 else "FAIL")
sys.exit(1 if tot1 else 0)

#!/usr/bin/env python3
"""Certify the ray families quoted in notes/structural-analysis.md §9, find their exact
parameter domains, and count certified fixed points of F_{n,4} for 48 <= n <= 140.

A ray is a count vector z(t) that is affine in an integer parameter t.
independent-checks/indep_core.check_edge proves Phi_c(z(t)) = z(t) for every integer
t >= T: symbolically beyond the evaluator's threshold and numerically below it.  The
domain start is the least T for which that proof goes through.  Every smaller t with
nonnegative coordinates is checked to fail.

Shift-4 widths are then covered by these rays together with the paper's shift-4 cone
(proved in the paper for its whole parameter range).  Every fixed point counted is also
checked numerically at its width.  Exits with status 1 if any check fails.
Usage: certify_rays.py"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "independent-checks")]
from indep_core import check_edge, num_next, val

def ray(*coords):
    """coords: per difference 0..9, either an int b (constant) or (a, b) meaning a*t+b"""
    return tuple(x if isinstance(x, tuple) else (0, x) for x in coords)

# (name, shift, parity e, z(t), how the note writes it)
RAYS = [
    ('4A', 4, 1, ray(1, (1, 0), 1, 2, 1, (1, 2), 0, (1, 0), 2, 1),  '(1,k,1,2,1,k+2,0,k,2,1), n = 6k+21'),
    ('4B', 4, 0, ray(1, (1, 0), 1, 1, 1, (1, 1), 0, (1, 0), 1, 1),  '(1,k,1,1,1,k+1,0,k,1,1), n = 6k+14'),
    ('4C', 4, 1, ray(0, (1, 0), 1, 0, 2, (1, 0), 1, (1, -1), 1, 1), '(0,k,1,0,2,k,1,k-1,1,1), n = 6k+11'),
    ('7D', 7, 1, ray(0, (1, 0), 3, 1, 1, (1, 0), 1, (1, 1), 0, 2),  '(0,k,3,1,1,k,1,k+1,0,2), n = 6k+19'),
    # the five shift-3 rays that transfer to shift 4 (Theorem 3.1), checked directly for c = 4
    ('3to4 e0r0', 4, 0, ray(0, (1, 0), 0, 0, 0, (1, 0), 0, (1, -1), 1, 0), '(0,t,0,0,0,t,0,t-1,1,0), n = 6t'),
    ('3to4 e0r1', 4, 0, ray(2, (1, -3), 0, 0, 4, (1, -3), 0, (1, 0), 1, 0), '(2,t-3,0,0,4,t-3,0,t,1,0), n = 6t+2'),
    ('3to4 e0r2', 4, 0, ray(1, (1, -1), 0, 0, 2, (1, -1), 0, (1, 0), 1, 0), '(1,t-1,0,0,2,t-1,0,t,1,0), n = 6t+4'),
    ('3to4 e1r1', 4, 1, ray(1, (1, -2), 0, 0, 3, (1, -2), 0, (1, 0), 1, 0), '(1,t-2,0,0,3,t-2,0,t,1,0), n = 6t+3'),
    ('3to4 e1r2', 4, 1, ray(0, (1, 0), 0, 0, 1, (1, 0), 0, (1, 0), 1, 0), '(0,t,0,0,1,t,0,t,1,0), n = 6t+5'),
]

def at(z, t): return tuple(val(x, t) for x in z)
def width(z, e, t): return 2 * sum(at(z, t)) + e

fails = 0
domain = {}
print("ray domains (least T with check_edge proving Phi_c(z(t)) = z(t) for all t >= T):")
for name, c, e, z, text in RAYS:
    start = None
    for T in range(0, 15):
        if min(at(z, T)) < 0 or sum(at(z, T)[1:]) == 0:
            continue
        try:
            check_edge(z, z, c, e, T, name)
            start = T; break
        except AssertionError:
            continue
    if start is None:
        fails += 1; print(f"  {name}: no domain found  FAIL"); continue
    below = [t for t in range(0, start) if min(at(z, t)) >= 0 and sum(at(z, t)[1:]) > 0]
    bad_below = [t for t in below if num_next(at(z, t), c, e) == at(z, t)]
    fails += len(bad_below)
    domain[name] = start
    note = (f"; t = {below} have nonnegative coordinates and are not fixed" if below else "")
    print(f"  {name:10s} c={c}  {text:40s} certified for t >= {start} (first width {width(z, e, start)}){note}"
          + (f"  FAIL: fixed below start at {bad_below}" if bad_below else ""))

# certified fixed points of F_{n,4}: the shift-4 rays and transferred rays above, plus cone points
def cone4(m, e):
    for a in range(1, m):
        b = m - 7 * a - 5 - 3 * e
        if b < 1: break
        if b <= 2 * a + e:
            d = 2 * a - b + 1 + e
            yield (a, 2, b, d, b, d, b, 0, 2 * a - 1 + e, 2)

short = []
for n in range(48, 141):
    e, m = n % 2, n // 2
    pts = set(cone4(m, e))
    for name, c, ee, z, text in RAYS:
        if c != 4 or ee != e: continue
        for t in range(domain[name], m + 1):
            zt = at(z, t)
            if sum(zt) == m: pts.add(zt)
            if sum(zt) >= m: break
    for zt in pts:
        if num_next(zt, 4, e) != zt:
            fails += 1; print('  FAIL: not fixed', n, zt)
    if len(pts) < 2: short.append(n)
print("shift 4, 48 <= n <= 140: widths with fewer than two certified fixed points:", short)
by = {}
for n in short: by.setdefault(n % 6, []).append(n)
for r in range(6):
    print(f"   n = {r} (mod 6): {by.get(r, [])}")
print('RESULT:', 'PASS' if fails == 0 else f'FAIL ({fails})')
sys.exit(1 if fails else 0)

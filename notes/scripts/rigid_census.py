#!/usr/bin/env python3
"""Census of rigid fixed points (digit range 0..9, i.e. z_9 >= 1, in regime A) for
c = 4 and c = 7, marking membership in the paper's two-parameter cones.
Regime C (all d >= c) contains no fixed point for c = 7 (every output digit is >= 3)
and none for c = 4 at n <= 47 (exhaustive), so for c = 7 this is the full rigid list.
Usage: rigid_census.py C NMIN NMAX"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "independent-checks")]
from fixed_point_solver import regime_A

def in_cone4(z, e):
    a, z1, b, d, b2, d2, b3, z7, z8, z9 = z
    return (z1 == 2 and z9 == 2 and z7 == 0 and b == b2 == b3 and d == d2 and a >= 1
            and 1 <= b <= 2 * a + e and d == 2 * a - b + 1 + e and z8 == 2 * a - 1 + e)

def in_cone7(z, e):
    a, z1, b, z3, z4, z5, b2, z7, b3, z9 = z
    return (z3 == 4 and z7 == 2 and z9 == 2 and b == b2 == b3 and a >= 1 - e
            and b >= max(1, 2 * a - 1 + e) and z1 == b - 2 * a + 2 - e
            and z4 == 2 * a - 1 + e and z5 == b - 2 * a + 1 - e)

c, lo, hi = map(int, sys.argv[1:4])
cone = in_cone4 if c == 4 else in_cone7
for n in range(lo, hi + 1):
    sols = sorted(regime_A(n, c, rigid_only=True))
    tags = ['cone' if cone(z, n % 2) else ''.join(f'{x:x}' if x < 16 else '*' for x in z) for z in sols]
    print(n, len(sols), 'cone:', tags.count('cone'), 'other:', [t for t in tags if t != 'cone'], flush=True)

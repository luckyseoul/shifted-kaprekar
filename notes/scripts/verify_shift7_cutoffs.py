#!/usr/bin/env python3
"""Reproduce Theorem 9.3 and Corollary 9.4 of notes/structural-analysis.md (shift 7).

 1. Cone lemma.  At mass m and parity e the paper's shift-7 cone has lattice
    points a = a0, a0+5, ... with 1-e <= a <= (m-5-4e)/9, where a0 is the least
    a >= 1-e with a = 10-e-m (mod 5).  So it has two points exactly when
    m >= 9*a0 + 50 + 4e.  Checked against direct enumeration for 48 <= n <= 400,
    with every cone point checked numerically.  Among even n >= 172 only 180 has
    a single cone point; no odd n >= 173 does.
 2. Rays.  U7, both parity slices of W, and 7D are certified on exact domains
    with indep_core.check_edge.  U7 at t = 30 is the second fixed point at
    width 180.
 3. Sharpness.  fixcount.c (complete mirror-sum solver, every hit re-checked by
    column arithmetic) is compiled and run at widths 170 and 171.  Each has
    exactly one non-repdigit fixed state, the cone point.
 4. With --full: rerun fixcount.c at every width 48..181 and compare with
    ../data/shift7_fixed_point_counts_n5-181.json (about 10 minutes).
Exits with status 1 if any check fails."""
import os, sys, json, shutil, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "independent-checks")]
from indep_core import check_edge, num_next, val

fails = 0
def ok(cond, msg):
    global fails
    if not cond:
        fails += 1; print("FAIL:", msg)

def cone7(m, e):
    out = []
    for a in range(1 - e, m + 1):
        if (m + a - 10 + e) % 5: continue
        b = (m + a - 10 + e) // 5
        if b < max(1, 2 * a - 1 + e): continue
        z = (a, b - 2 * a + 2 - e, b, 4, 2 * a - 1 + e, b - 2 * a + 1 - e, b, 2, b, 2)
        if min(z) >= 0: out.append(z)
    return out

# 1. cone lemma
for n in range(48, 401):
    e, m = n % 2, n // 2
    pts = cone7(m, e)
    a0 = next(a for a in range(1 - e, 6 - e) if (m + a - 10 + e) % 5 == 0)
    pred = 2 if m >= 9 * a0 + 50 + 4 * e else (1 if m >= 9 * a0 + 5 + 4 * e else 0)
    ok(min(len(pts), 2) == pred, f"cone count at n={n}")
    for z in pts: ok(sum(z) == m and num_next(z, 7, e) == z, f"cone point not fixed n={n} {z}")
short_even = [n for n in range(172, 401, 2) if len(cone7(n // 2, 0)) < 2]
short_odd = [n for n in range(173, 401, 2) if len(cone7(n // 2, 1)) < 2]
ok(short_even == [180] and short_odd == [], f"cone gaps {short_even} {short_odd}")
print("cone lemma checked for 48 <= n <= 400; even n >= 172 with one cone point:", short_even, "| odd n >= 173:", short_odd)

# 2. rays
def ray(*coords): return tuple(x if isinstance(x, tuple) else (0, x) for x in coords)
def at(z, t): return tuple(val(x, t) for x in z)
RAYS = [('U7  (1,t-2,1,0,1,t-1,0,t-2,2,0), n = 6t', 0, ray(1, (1, -2), 1, 0, 1, (1, -1), 0, (1, -2), 2, 0), 2),
        ('W   (j,2,2j+1,1,2j+2,1,2j+2,1,2j,2), n = 18j+24', 0, ray((1, 0), 2, (2, 1), 1, (2, 2), 1, (2, 2), 1, (2, 0), 2), 0),
        ('W   (j-1,2,2j,1,2j+1,1,2j+1,1,2j-1,2), n = 18j+15', 1, ray((1, -1), 2, (2, 0), 1, (2, 1), 1, (2, 1), 1, (2, -1), 2), 1),
        ('7D  (0,k,3,1,1,k,1,k+1,0,2), n = 6k+19', 1, ray(0, (1, 0), 3, 1, 1, (1, 0), 1, (1, 1), 0, 2), 0)]
for name, e, z, start in RAYS:
    try:
        check_edge(z, z, 7, e, start, name); good = True
    except AssertionError:
        good = False
    ok(good, f"{name} not certified from {start}")
    below = [t for t in range(start) if min(at(z, t)) >= 0 and sum(at(z, t)[1:]) > 0]
    ok(all(num_next(at(z, t), 7, e) != at(z, t) for t in below), f"{name} fixed below {start}")
    print(f"ray {name}: certified for t >= {start}")
u = at(RAYS[0][2], 30)
ok(2 * sum(u) == 180 and u not in cone7(90, 0) and len(cone7(90, 0)) == 1, "width 180")
print("width 180: cone point", cone7(90, 0)[0], "and U7(30)", u)

# 3. sharpness at 170 and 171, and 4. optional full scan
cc = shutil.which('gcc') or shutil.which('cc')
ok(cc is not None, "no C compiler found")
if cc:
    tmp = tempfile.mkdtemp()
    exe = os.path.join(tmp, 'fixcount')
    subprocess.run([cc, '-O2', '-o', exe, os.path.join(HERE, 'fixcount.c')], check=True)
    def states(n):
        out = subprocess.run([exe, '7', str(n), str(n)], capture_output=True, text=True, check=True).stdout
        return [tuple(map(int, l.split()[2:])) for l in out.splitlines() if l.split()[1] != 'total']
    for n in (170, 171):
        st = states(n)
        ok(len(st) == 1 and st[0] in cone7(n // 2, n % 2), f"width {n}: {st}")
        print(f"width {n}: exactly one non-repdigit fixed state, the cone point {st}")
    if '--full' in sys.argv:
        ref = json.load(open(os.path.join(HERE, '..', 'data', 'shift7_fixed_point_counts_n5-181.json')))['counts']
        for n in range(48, 182):
            k = len(states(n))
            ok(k == ref[str(n)], f"count at {n}: {k} vs {ref[str(n)]}")
        print("full scan 48..181 matches the stored counts")
print('RESULT:', 'PASS' if fails == 0 else f'FAIL ({fails})')
sys.exit(1 if fails else 0)

"""Independent re-verification of the shifted-Kaprekar classification certificates.

Written from scratch; imports nothing from the submission. Reads only the JSON
certificates (directory passed as argv[1]).

  * numeric map F and quotient Q implemented directly on decimal strings
  * unbounded identities re-proved with an independent symbolic evaluator:
      - column runs: explicit columns until the carry is a fixed point of the
        carry map, then an affine number of steady columns
      - pairing: cumulative-count interval intersections (not greedy pairing),
        with min/max over affine functions resolved by explicit sign thresholds
  * every parameter below the symbolic threshold checked numerically
  * coverage recomputed: every n>=5, every c, either a certified tail or a
    numerically re-verified finite witness, excluding exactly the positives
"""
import json, sys
from pathlib import Path



# ---------- numeric ----------
def F(xs, c):
    n = len(xs); s = sorted(xs)
    M = 10 ** n
    return str((int(''.join(reversed(s))) - int(''.join(s)) + c * ((M - 1) // 9)) % M).zfill(n)

def Q(xs):
    n = len(xs); s = sorted(map(int, xs)); z = [0] * 10
    for i in range(n // 2): z[s[n - 1 - i] - s[i]] += 1
    return tuple(z)

def realize(z, e):
    m = sum(z); n = 2 * m + e
    return ''.join(str(v) * z[v] for v in range(9, -1, -1)) + '0' * (n - m)

def num_next(z, c, e):
    return Q(F(realize(z, e), c))

# ---------- affine helpers: (a,b) = a*t+b ----------
def add(f, g): return (f[0] + g[0], f[1] + g[1])
def sub(f, g): return (f[0] - g[0], f[1] - g[1])
def val(f, t): return f[0] * t + f[1]
def le_from(f, g):
    """smallest t>=0 with f(t)<=g(t) for all larger t, or None."""
    da, db = g[0] - f[0], g[1] - f[1]
    if da < 0: return None
    if da == 0: return 0 if db >= 0 else None
    return max(0, -(db // da))
def emin(fs):
    f = min(fs); t = 0
    for g in fs:
        r = le_from(f, g); assert r is not None; t = max(t, r)
    return f, t
def emax(fs):
    f = max(fs); t = 0
    for g in fs:
        r = le_from(g, f); assert r is not None; t = max(t, r)
    return f, t

def sym_next(z, c, e):
    """Affine image of affine state z, plus threshold beyond which it is exact."""
    need = 0
    h = [(0, 0)] * 10
    runs = [(c - d, z[d]) for d in range(9, -1, -1)]
    if e: runs.append((c, (0, 1)))
    runs += [(c + d, z[d]) for d in range(10)]
    g = 0
    for A, (a, b) in runs:
        assert a >= 0
        if a == 0 and b == 0: continue
        k = 0
        while a > 0 or k < b:
            v = A + g; g2 = v // 10
            if g2 == g: break
            h[v % 10] = add(h[v % 10], (0, 1)); g = g2; k += 1
            assert k <= 3
        if a == 0 and k >= b: continue
        rem = (a, b - k)
        r = le_from((0, 0), rem); assert r is not None; need = max(need, r)
        h[(A + g) % 10] = add(h[(A + g) % 10], rem)
    m = (sum(x[0] for x in z), sum(x[1] for x in z))
    n = (2 * m[0], 2 * m[1] + e)
    tot = (sum(x[0] for x in h), sum(x[1] for x in h)); assert tot == n
    H = [(0, 0)]
    for v in range(10): H.append(add(H[-1], h[v]))
    out = []
    for d in range(10):
        acc = (0, 0)
        for lo in range(10 - d):
            hi = lo + d
            up, t1 = emin([H[lo + 1], sub(n, H[hi]), m])
            dn, t2 = emax([H[lo], sub(n, H[hi + 1]), (0, 0)])
            w, t3 = emax([sub(up, dn), (0, 0)])
            need = max(need, t1, t2, t3)
            acc = add(acc, w)
        out.append(acc)
    return tuple(out), need

def check_edge(src, dst, c, e, T, label):
    """Prove num_next(src(t)) == dst(t) for every integer t >= T."""
    for x in src:
        r = le_from((0, 0), x); assert r is not None and r <= T, (label, 'negative count')
    nz = (sum(x[0] for x in src[1:]), sum(x[1] for x in src[1:]))
    r = le_from((0, 1), nz); assert r is not None and r <= T, (label, 'zero state')
    img, need = sym_next(src, c, e)
    assert tuple(img) == tuple(dst), (label, 'symbolic mismatch', img, dst)
    for t in range(T, max(T, need) + 3):   # finite range below threshold + 3 overlap samples
        zt = tuple(val(x, t) for x in src)
        assert num_next(zt, c, e) == tuple(val(x, t) for x in dst), (label, 'numeric mismatch', t)
    return need

def distinct_from(a, b, T):
    for x, y in zip(a, b):
        d = sub(x, y)
        if d == (0, 0): continue
        if d < (0, 0): d = (-d[0], -d[1])
        r = le_from((0, 1), d)
        if r is not None and r <= T: return True
    return False

def A(raw): return tuple(tuple(v) for v in raw)


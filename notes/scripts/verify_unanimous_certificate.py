#!/usr/bin/env python3
"""Independent check of notes/data/unanimous-cycles-certificate.json.

Self-contained: implements F_{n,c} directly with Python integers and does not
import any other file from this repository.

Checks
 1. every 'fixed' witness: the realiser of z (digits d_0..d_{m-1} then n-m zeros)
    maps to a non-repdigit number whose paired differences are exactly z;
 2. every 'two_cycles' witness: each listed state returns to itself after exactly
    `length` steps (and not earlier), and the two orbits are disjoint;
 3. the even-width c=1 family (6, 3^(m-2), 2) is fixed for c = 0, 1, 2 at every
    even n from 4 to 400;
 4. the witness list covers every width 48 <= n < cutoff for c = 4 and c = 7.
"""
import json, os, sys

def F(digits, c):
    n = len(digits); s = sorted(digits, reverse=True)
    D = int(''.join(map(str, s))); A = int(''.join(map(str, s[::-1])))
    y = (D - A + c * (10 ** n - 1) // 9) % 10 ** n
    return [int(ch) for ch in str(y).zfill(n)]

def pdiff(digits):
    s = sorted(digits, reverse=True); n = len(s); z = [0] * 10
    for i in range(n // 2): z[s[i] - s[n - 1 - i]] += 1
    return z

def realise(z, n):
    d = [v for v in range(9, -1, -1) for _ in range(z[v])]
    return d + [0] * (n - len(d))

def step(z, n, c): return pdiff(F(realise(z, n), c))

here = os.path.dirname(os.path.abspath(__file__))
cert = json.load(open(os.path.join(here, '..', 'data', 'unanimous-cycles-certificate.json')))
fails = 0
seen = set()
for w in cert['witnesses']:
    c, n = w['c'], w['n']; seen.add((c, n))
    if w['type'] == 'fixed':
        z = w['z']
        y = F(realise(z, n), c)
        ok = sum(z) == n // 2 and pdiff(y) == z and len(set(y)) > 1 and sum(z[1:]) > 0
    else:
        orbits = []
        ok = True
        for cyc in w['cycles']:
            z0 = cyc['state']; L = cyc['length']; z = z0; orb = []
            for k in range(L):
                orb.append(tuple(z)); z = step(z, n, c)
                if k < L - 1 and z == z0: ok = False
            ok &= (z == z0) and sum(z0[1:]) > 0
            orbits.append(set(orb))
        ok &= orbits[0].isdisjoint(orbits[1])
    if not ok:
        fails += 1; print('FAIL', w)
cut = {4: {0: 124, 1: 131}, 7: {0: 182, 1: 173}}
need = {(c, n) for c in (4, 7) for n in range(48, 182) if n < cut[c][n % 2]}
missing = need - seen
for m in range(2, 201):
    n = 2 * m; z = [0] * 10; z[6] += 1; z[3] += m - 2; z[2] += 1
    for c in (0, 1, 2):
        y = F(realise(z, n), c)
        if pdiff(y) != z or len(set(y)) == 1:
            fails += 1; print('FAIL c1-family', n, c)
print(f"witnesses checked: {len(cert['witnesses'])}; widths required: {len(need)}; missing: {sorted(missing)}")
print(f"even-width family checked for n = 4..400, c = 0,1,2")
print('RESULT:', 'PASS' if fails == 0 and not missing else f'FAIL ({fails} failures)')
sys.exit(0 if fails == 0 and not missing else 1)

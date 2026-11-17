#!/usr/bin/env python3
"""Build ../data/unanimous-cycles-certificate.json (see verify_unanimous_certificate.py).

For c = 4 and c = 7 and every width 48 <= n < tail cutoff, record one explicit
non-repdigit fixed state (cone point, shift-transferred c = 3 ray, a rigid fixed point
from the mirror-sum solver, or the unit-sector ray), or, where no fixed state exists,
two distinct cycles found from random starts."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "independent-checks")]
import json
from indep_core import realize, F, Q
from fixed_point_solver import regime_A
from search_cycles import find as find_cycles

def is_fixed(z, c, e):
    return min(z) >= 0 and sum(z[1:]) > 0 and tuple(Q(F(realize(tuple(z), e), c))) == tuple(z)

def cone4(m, e):
    for a in range(1, m):
        b = m - 7 * a - 5 - 3 * e
        if b < 1: break
        if b <= 2 * a + e:
            d = 2 * a - b + 1 + e
            yield 'shift-4 cone', (a, 2, b, d, b, d, b, 0, 2 * a - 1 + e, 2)

def cone7(m, e):
    for a in range(1 - e, m):
        num = m + a - 10 + e
        if num % 5: continue
        b = num // 5
        if b < max(1, 2 * a - 1 + e): continue
        yield 'shift-7 cone', (a, b - 2 * a + 2 - e, b, 4, 2 * a - 1 + e, b - 2 * a + 1 - e, b, 2, b, 2)

def rays3(m, e):
    t, r = divmod(m, 3)
    cand = {(0, 0): (0, t, 0, 0, 0, t, 0, t - 1, 1, 0), (0, 1): (2, t - 3, 0, 0, 4, t - 3, 0, t, 1, 0),
            (0, 2): (1, t - 1, 0, 0, 2, t - 1, 0, t, 1, 0), (1, 1): (1, t - 2, 0, 0, 3, t - 2, 0, t, 1, 0),
            (1, 2): (0, t, 0, 0, 1, t, 0, t, 1, 0)}
    if (e, r) in cand: yield 'shift-3 ray transferred to c = 4', cand[(e, r)]

def main():
    cut = {4: {0: 124, 1: 131}, 7: {0: 182, 1: 173}}
    rec = []
    for c in (4, 7):
        for n in range(48, 182):
            e, m = n % 2, n // 2
            if n >= cut[c][e]: continue
            wit = None
            for src, z in (list(cone4(m, e)) + list(rays3(m, e)) if c == 4 else list(cone7(m, e))):
                if sum(z) == m and is_fixed(z, c, e):
                    wit = dict(c=c, n=n, type='fixed', source=src, z=list(z)); break
            if wit is None and c == 7:
                sols = sorted(regime_A(n, 7, rigid_only=True))
                if sols: wit = dict(c=c, n=n, type='fixed', source='mirror-sum solver (rigid)', z=list(sols[0]))
            if wit is None and c == 7 and n % 6 == 0:
                t = n // 6; z = (1, t - 2, 1, 0, 1, t - 1, 0, t - 2, 2, 0)
                if is_fixed(z, 7, e): wit = dict(c=c, n=n, type='fixed', source='unit-sector ray (1,t-2,1,0,1,t-1,0,t-2,2,0), n=6t', z=list(z))
            if wit is None:
                cyc = find_cycles(n, c)
                assert len(cyc) >= 2, (c, n)
                wit = dict(c=c, n=n, type='two_cycles', cycles=[dict(length=L, state=list(z)) for L, _, z in cyc[:2]])
            rec.append(wit)
    out = {
     'claim': 'For every n >= 48 and every c in 0..9, F_{n,c} has a non-repdigit fixed point or two distinct attractors; hence no unanimous cycle exists for n >= 48, and the exhaustive list for 5 <= n <= 47 is complete.',
     'cited_from_release': {
      'c in {0,2,3,5,6,8,9}': 'two-fixed-point tails from n >= 28 (release/global-mod3-obstruction-certificate.json)',
      'c = 1, odd n': 'two-fixed-point tail from n >= 25 (release/odd-c1-obstruction-certificate.json)',
      'c = 4, n >= 124 even / 131 odd': 'two fixed points on the shift-4 cone (release/compact-remaining-tail-cover.json)',
      'c = 7, n >= 182 even / 173 odd': 'two fixed points on the shift-7 cone (release/compact-remaining-tail-cover.json)'},
     'c1_even_family': {'description': 'paired differences (6, 3^(m-2), 2), m = n/2 >= 2: the classical 6174 family plus R_n; fixed for c = 0, 1, 2',
                        'examples': {'4': '7285', '6': '742875', '8': '74428775'}},
     'witnesses': rec}
    json.dump(out, open(os.path.join(HERE, '..', 'data', 'unanimous-cycles-certificate.json'), 'w'), indent=1)
    from collections import Counter
    print(Counter((w['c'], w['type']) for w in rec), 'two-cycle widths:', [w['n'] for w in rec if w['type'] == 'two_cycles'])

if __name__ == '__main__':
    main()

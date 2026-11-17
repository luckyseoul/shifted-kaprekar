#!/usr/bin/env python3
"""Random-start search for distinct attractors of Phi_c at given widths; every cycle
is re-verified by iterating the exact numeric map around it."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "independent-checks")]
import sys, random
from indep_core import realize, F, Q

def nxt(z, c, e): return tuple(Q(F(realize(z, e), c)))

def find(n, c, tries=600, seed=7):
    rng = random.Random(seed * 100003 + n * 101 + c)
    e = n % 2; cyc = {}
    for _ in range(tries):
        xs = [rng.randrange(10) for _ in range(n)]
        if len(set(xs)) == 1: continue
        z = tuple(Q(xs)); seen = {}; k = 0
        while z not in seen:
            seen[z] = k; z = nxt(z, c, e); k += 1
        L = k - seen[z]
        states = [z]
        for _ in range(L - 1): states.append(nxt(states[-1], c, e))
        key = min(states)
        cyc.setdefault(key, [L, 0])[1] += 1
    # re-verify each cycle independently
    out = []
    for key, (L, hits) in cyc.items():
        z = key
        for _ in range(L): z = nxt(z, c, e)
        assert z == key
        out.append((L, hits, key))
    return sorted(out, key=lambda t: -t[1])

if __name__ == '__main__':
    c = int(sys.argv[1])
    for n in map(int, sys.argv[2:]):
        res = find(n, c)
        print(n, len(res), 'attractors:', ', '.join(f'len {L} ({h} hits)' for L, h, _ in res), flush=True)

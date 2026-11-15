#!/usr/bin/env python3
"""Verify all three positive cases from scratch; no certificate or input files are needed."""
from itertools import combinations_with_replacement
from math import comb

def check(condition, message):
    """Explicit check that still runs under python -O."""
    if not condition:
        raise RuntimeError('Verification failed: ' + message)

def verify(n, c, fixed, witness):
    m = n // 2
    modulus = 10 ** n
    shift = c * ((modulus - 1) // 9)
    def step(x):
        text = ''.join(sorted(str(x).zfill(n)))
        return (int(text[::-1]) - int(text) + shift) % modulus
    def shape(x):
        a = sorted(map(int, str(x).zfill(n)), reverse=True)
        return tuple(a[i] - a[-1-i] for i in range(m))
    def realize(d):
        return int(''.join(map(str, d)) + '0' * (n-m))
    states = [s[::-1] for s in
              combinations_with_replacement(range(10), m)]
    check(len(states) == comb(m+9, 9), 'state count')
    check(states[0] == (0,) * m, 'zero state first')
    image = {d: step(realize(d)) for d in states[1:]}
    edge = {d: shape(y) for d, y in image.items()}
    root = shape(fixed)
    check(step(fixed) == image[root] == fixed, 'stated fixed point')
    check(edge[root] == root, 'fixed quotient root')
    depth = {root: 0}
    for start in states[1:]:
        current, path, seen = start, [], set()
        while current not in depth:
            check(current in edge, 'Escape to repdigits')
            check(current not in seen, 'Competing cycle')
            seen.add(current)
            path.append(current)
            current = edge[current]
        for d in reversed(path):
            depth[d] = depth[edge[d]] + 1
    maximum_depth = max(depth.values())
    bound = maximum_depth + 1
    current, steps = witness, 0
    while current != fixed and steps <= bound:
        current, steps = step(current), steps + 1
    check(current == fixed and steps == bound, 'sharp witness')
    print(n, c, len(image), maximum_depth, bound, steps)
    return len(image), maximum_depth, bound

if __name__ == '__main__':
    if not __debug__: raise SystemExit('Run without -O')
    check(verify(7, 4, 3974085, 1000000) == (219, 21, 22), 'n=7, c=4')
    check(verify(13, 7, 7642097543088, 1111110000000) == (5004, 26, 27), 'n=13, c=7')
    check(verify(22, 7, 7654332108776443220988, 7777777775000000000000) == (167959, 48, 49), 'n=22, c=7')

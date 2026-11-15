#!/usr/bin/env python3
"""Exhaustively verify the small widths n=1,...,4 for every shift c=0,...,9.

Universal means every non-repdigit start reaches the same non-repdigit fixed point.
The image of every one of the 10^n starts is computed with ordinary integer arithmetic; no
quotient, certificate or input file is used. Expected result: for n<=4 the
universal pairs are exactly (3,0) -> 495 and (4,0) -> 6174. For n=1 there are no
non-repdigit starts, so no pair is universal.
"""
import json

def check(condition, message):
    """Explicit check that still runs under python -O."""
    if not condition:
        raise RuntimeError('Verification failed: ' + message)

def step(x, n, c):
    text = ''.join(sorted(str(x).zfill(n)))
    return (int(text[::-1]) - int(text) + c * ((10 ** n - 1) // 9)) % 10 ** n

def is_repdigit(x, n):
    return len(set(str(x).zfill(n))) == 1

def classify(n, c, counter):
    """Return (attractor, sharp maximum steps) if (n,c) is universal, else None.

    The image of every one of the 10^n starts is computed first, for every (n,c),
    before any early return; counter[0] is increased by the number computed.
    """
    image = [step(x, n, c) for x in range(10 ** n)]
    counter[0] += len(image)
    starts = [x for x in range(10 ** n) if not is_repdigit(x, n)]
    if not starts:
        return None
    fixed = [x for x in starts if image[x] == x]
    if len(fixed) != 1:
        return None
    root = fixed[0]
    depth = {root: 0}
    for x in starts:
        path, seen, y = [], set(), x
        while y not in depth:
            if y in seen or is_repdigit(y, n):
                return None          # competing cycle, or escape to a repdigit
            seen.add(y); path.append(y); y = image[y]
        for v in reversed(path):
            depth[v] = depth[image[v]] + 1
    return root, max(depth[x] for x in starts)

def verify():
    universal = {}
    counter = [0]
    for n in range(1, 5):
        for c in range(10):
            result = classify(n, c, counter)
            if result is not None:
                universal[(n, c)] = result
    check(set(universal) == {(3, 0), (4, 0)}, 'small-width universal pairs')
    check(universal[(3, 0)][0] == 495 and universal[(4, 0)][0] == 6174, 'small-width attractors')
    check(counter[0] == 10 * sum(10 ** n for n in range(1, 5)) == 111100, 'every image computed')
    return dict(theorem='For n<=4 and c in {0,...,9}, universality holds exactly at (3,0) and (4,0).',
                widths=[1, 2, 3, 4], shifts_per_width=10, parameter_pairs=40,
                images_computed=counter[0],
                universal_pairs=[dict(n=n, c=c, attractor=str(a).zfill(n), sharp_maximum_steps=s)
                                 for (n, c), (a, s) in sorted(universal.items())],
                n1_note='n=1 has no non-repdigit starts, so no pair is universal.',
                verification='PASS')

if __name__ == '__main__':
    print(json.dumps(verify(), indent=2))

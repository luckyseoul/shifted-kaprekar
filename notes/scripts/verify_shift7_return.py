"""Certify the three-step shift-7 return on an unbounded region of gap counts."""
import argparse
import csv
from itertools import combinations
from math import gcd
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parents[1] / "release"))
from multiplicity_map import transition
from verify_balance_obstruction import balanced_starts, Orbits, require
from verify_balanced_cycle_entry import gap_counts, paired_counts, endpoints
from verify_descending_runs import literal_step
from verify_probe_merger import column_histogram, next_gap_ray, probe_gap_ray

# (seed, parity, entry time, a, b). S is the spread start defined in balance-obstruction.md.
ENTRIES = ((2, 1, 9, 10, 47), ("S", 1, 9, 10, 47), (8, 1, 16, 567, 2392),
           (2, 0, 15, 169, 734), ("S", 0, 15, 136, 587), (8, 0, 13, 88, 407))
BULK = (4, 1, 2, 4)
LOW = tuple(map(endpoints, ("3222222110", "6665432210", "6555543210")))


def parameters_after_return(a, b, e):
    return a+b-3, 2*a+5*b-6+e


def costs(a, b, e):
    return (a+8*b, 3*a+15*b-4+e, 5*a+24*b-12+2*e, 17*a+41*b-51+8*e)


def phase(i, a, b, e, m):
    d0, d1, d2, _ = costs(a, b, e)
    if i == 0:
        return (a, 2*b-2*a+1-e, 2*a-3+e, 2*b+2, m-d0, b, b, b, b-2, 2)
    if i == 1:
        return (a+4*b-2, m-d1, 3*b+2, 2*a+b-3+e, 3*b-2*a-1-e,
                2*a+3+e, b-5, 2*b-2*a+5-e, 2*a+b-5+e, 2)
    if i == 2:
        return (a+b-6, 2*a+8*b-1+e, m-d2, 5*b-2*a+7-e, 2*a+2*b-8+e,
                3*b+2, 4*a-13+2*e, 3*b-4*a+15-2*e, 2*a+2*b-10+e, 2)
    if i != 3:
        raise ValueError("phase index must be 0, 1, 2 or 3")
    a1, b1 = parameters_after_return(a, b, e)
    return phase(0, a1, b1, e, m)


def affine_coefficients(function):
    """For the affine formulas above, return the intercept and three coefficient rows."""
    base = function(0, 0, 0)
    slopes = []
    for point in ((1, 0, 0), (0, 1, 0), (0, 0, 1)):
        slopes.append(tuple(v-w for v, w in zip(function(*point), base)))
    return tuple(base), tuple(slopes)


def mirror_histogram(z, e):
    s0, s1, s2, s3, s4 = (z[i]+z[9-i] for i in range(5))
    return (2, s3-2, s4, s4, s3, s2, s1, 2*s0+e-1, s1+1, s2)


def check_region(e, i):
    # x,y,w >= 0 parametrize exactly a >= 4, b >= 2a, m >= destination cost.
    def inputs(x, y, w):
        a = 4+x
        b = 2*a+y
        return a, b, costs(a, b, e)[i+1]+w

    def state(j, x, y, w):
        a, b, m = inputs(x, y, w)
        return phase(j, a, b, e, m)

    source, increments = affine_coefficients(lambda x, y, w: state(i, x, y, w))
    target, growth = affine_coefficients(lambda x, y, w: state(i+1, x, y, w))
    require(min(source) >= 1 and min(target) >= 0 and
            all(min(row) >= 0 for row in increments+growth), "sign boundary in region")
    h, dh = column_histogram(source, increments, 7, e)
    expected = affine_coefficients(lambda x, y, w: mirror_histogram(state(i, x, y, w), e))
    require((h, dh) == expected, "full-support column formula failed")
    require(paired_counts(target, LOW[i], e) == h and
            all(paired_counts(row, LOW[i], 0) == d for row, d in zip(growth, dh)),
            "nested sorted pairs failed on the unbounded region")
    require(target[BULK[i+1]] == 0 and tuple(r[BULK[i+1]] for r in growth) == (0, 0, 1),
            "sharp boundary cost failed")


def check_first_change(e, i):
    # The mirror histogram remains correct when the source bulk count reaches zero.
    def source(x, y, w):
        a = 4+x
        b = 2*a+y
        return phase(i, a, b, e, costs(a, b, e)[i]+w)

    base, growth = affine_coefficients(source)
    expected = affine_coefficients(lambda x, y, w: mirror_histogram(source(x, y, w), e))
    require(column_histogram(base, growth, 7, e) == expected, "source boundary carry changed")
    r = BULK[i+1]
    old = LOW[i]
    new = list(old)
    new[r] = old[r-1]+old[r+1]-old[r]
    new = endpoints(''.join(map(str, new)))
    require(abs(new[r]-old[r]) == 1, "opposite corner of the sorted pairs is missing")

    def pair(d, low):
        z = tuple(int(j == d) for j in range(10))
        return paired_counts(z, low, 0)

    outside = [a+b for a, b in zip(pair(r-1, old), pair(r+1, old))]
    inside = [a+b for a, b in zip(pair(r, old), pair(r, new))]
    require(outside == inside, "rectangle of sorted endpoints failed")


def reflected(i, a, b, e, m):
    r = BULK[i+1]
    bound = costs(a, b, e)[i+1]
    j = bound-m
    z = list(phase(i+1, a, b, e, bound))
    z[r] += j
    z[r-1] -= j
    z[r+1] -= j
    return tuple(z)


def literal_gap_step(z, e):
    # Realize the gaps with a zero low half and perform ordinary sorted decimal subtraction.
    word = ''.join(str(d)*k for d, k in enumerate(z))+'0'*(sum(z)+e)
    return tuple(gap_counts(literal_step(word, 7)))


def check_entrances():
    for seed, e, t, a, b in ENTRIES:
        m = a+8*b
        ray = probe_gap_ray(seed, e, m)
        for _ in range(t):
            ray = next_gap_ray(ray, 7, e)
        require(ray == (phase(0, a, b, e, m), tuple(int(i == 4) for i in range(10))),
                f"entrance failed at {seed=}, {e=}, {t=}")
        require(a >= 4 and b >= 2*a, "entrance outside the return region")


def direct_checks():
    for e in (0, 1):
        for a, b in ((4, 8), (4, 19), (10, 47)):
            for i, threshold in enumerate(costs(a, b, e)[1:]):
                for offset in (-1, 0, 1):
                    m = threshold+offset
                    z = phase(i, a, b, e, m)
                    after = literal_gap_step(z, e)
                    require((after == phase(i+1, a, b, e, m)) == (offset >= 0), "literal boundary failed")
                edge = phase(i+1, a, b, e, threshold)
                r = BULK[i+1]
                cap = min(edge[r-1], edge[r+1], threshold-costs(a, b, e)[i])
                for j in (0, 1, cap, cap+1):
                    m = threshold-j
                    if m >= costs(a, b, e)[i]:
                        after = literal_gap_step(phase(i, a, b, e, m), e)
                        require((after == reflected(i, a, b, e, m)) == (j <= cap), "literal reflection failed")
    for n in (773, 775, 4109):
        m = n//2
        word = balanced_starts(n)[1]
        for _ in range(9):
            word = literal_step(word, 7)
        a, b = 10, 47
        step = 9
        while True:
            for i in range(3):
                require(tuple(gap_counts(word)) == phase(i, a, b, 1, m), f"literal phase at {n=}, {step=}")
                word = literal_step(word, 7)
                step += 1
                if m < costs(a, b, 1)[i+1]:
                    break
            else:
                a, b = parameters_after_return(a, b, 1)
                continue
            break
    a, b = 10, 47
    for _ in range(30):
        u, v = 2*a+7, 2*b-6
        a, b = parameters_after_return(*parameters_after_return(a, b, 1), 1)
        require(gcd(2*a+7, 2*b-6) == 3*gcd(u, v), "six-step gcd identity failed")


def departure(n, probe):
    e, m = n % 2, n//2
    _, _, t, a, b = next(row for row in ENTRIES if row[:2] == (probe, e))
    if m < a+8*b:
        raise ValueError(f"this entrance for {probe} requires a width of at least {2*(a+8*b)+e}")
    while m >= costs(a, b, e)[3]:
        a, b = parameters_after_return(a, b, e)
        t += 3
    for i in range(3):
        if m < costs(a, b, e)[i+1]:
            z = phase(i, a, b, e, m)
            following = transition(z, 7, e)
            return t+i+1, following
    raise ArithmeticError("unreachable departure phase")


def check_census():
    data = Path(__file__).resolve().parents[1]/'data'/'shift7-merged-orbits.csv'
    with data.open() as source:
        rows = list(csv.DictReader(source))
    require([int(r['width']) for r in rows] == list(range(49, 12002, 2)), "census widths differ")
    hits = []
    known = {87: (3, 2, 8, 1, 9, 1, 9, 1, 7, 2)}  # W, odd, j = 4
    for n, a, b in ((119, 0, 10), (339, 10, 34), (1275, 7, 127)):
        known[n] = (a, b-2*a+1, b, 4, 2*a, b-2*a, b, 2, b, 2)
    continuations = {2*b-a for a, b in combinations(known, 2)}
    for row in rows:
        n = int(row['width'])
        tail, period = int(row['steps_from_merger']), int(row['period'])
        require(tail > 0 and period > 0, f"invalid census entry at {n}")
        if period == 1:
            hits.append(n)
            require(tuple(map(int, row['fixed_gap_counts'].split())) == known.get(n), "wrong fixed family")
        else:
            require(not row['fixed_gap_counts'], "cycle labeled fixed")
        if n <= 181 or n in continuations or n in (233, 339, 773, 1273, 1275, 1277):
            merged = balanced_starts(n)[1]
            for _ in range(6):
                merged = literal_step(merged, 7)
            t, p, entry = Orbits(7).first_repeat(merged)
            require((t, p) == (tail, period), f"literal orbit disagrees at width {n}")
            if p == 1:
                require(tuple(gap_counts(entry)) == tuple(map(int, row['fixed_gap_counts'].split())),
                        f"fixed point differs at width {n}")
    require(hits == list(known), "fixed-width list changed")
    require(continuations.isdisjoint(hits), "an arithmetic continuation also hits")
    half_hits = {n//2 for n in hits}

    def fits_modulus(k):
        return all(m in half_hits for h in half_hits for m in range(24+(h-24)%k, 6001, k))

    require(next(k for k in range(1, 6001) if fits_modulus(k)) == 5958,
            "least half-width modulus consistent with the observed cases differs")
    longest = max(rows, key=lambda row: int(row['period']))
    require((longest['width'], longest['period']) == ('8675', '367578'), "largest period changed")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--width', type=int, help='predict the first step outside the return formulas')
    parser.add_argument('--probe', choices=('2', '8', 'S'), help='which balanced start (default 2P)')
    args = parser.parse_args()
    if args.width is not None:
        seed = 'S' if args.probe == 'S' else int(args.probe or '2')
        try:
            t, z = departure(args.width, seed)
        except ValueError as err:
            parser.error(str(err))
        print(f'First step outside the return formulas: {t}')
        print('Actual gap counts:', *z)
        return
    if args.probe:
        parser.error('--probe requires --width')
    for e in (0, 1):
        for i in range(3):
            check_region(e, i)
            check_first_change(e, i)
    check_entrances()
    direct_checks()
    check_census()
    for n, t in ((1275, 10), (4109, 13), (10**6+1, 22), (10**12+1, 47)):
        step, result = departure(n, 2)
        initial = (0, 0, n//2, 0, 0, 0, 0, 0, 0, 0)
        word_gaps = transition(initial, 0, 1)
        for _ in range(t):
            word_gaps = transition(word_gaps, 7, 1)
        require((step, result) == (t, word_gaps), f"departure failed at width {n}")
    print('PASS. Three unbounded carry identities at each parity, six probe entrances and sharp boundaries.')
    print('PASS. Sorted-pair switch and direct decimal audits of the merged-orbit census.')


if __name__ == '__main__':
    main()

"""Audit the static width formula, its four-dimensional image, and the C++ solver."""
import argparse
from collections import Counter, deque
import csv
from fractions import Fraction
import gzip
from itertools import combinations_with_replacement
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_balance_obstruction import balanced_starts, require
from verify_balanced_cycle_entry import gap_counts
from verify_descending_runs import literal_step


def determinant(rows):
    """Fraction-free Gaussian elimination over the integers, including row exchanges."""
    a = [list(row) for row in rows]
    if not a:
        return 1
    previous, sign = 1, 1
    for k in range(len(a)-1):
        pivot = next((i for i in range(k, len(a)) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign = -sign
        p = a[k][k]
        for i in range(k+1, len(a)):
            factor = a[i][k]
            for j in range(k+1, len(a)):
                numerator = p*a[i][j]-factor*a[k][j]
                a[i][j], rem = divmod(numerator, previous)
                require(rem == 0, 'inexact determinant step')
        previous = p
    return sign*a[-1][-1]


def decode(value):
    # The reduced denominator is 2^p-1 and the numerator is 2^(2*mu+p+1).
    numerator, denominator = value.numerator, value.denominator
    p = denominator.bit_length()
    exponent = numerator.bit_length()-1
    remainder = exponent-p-1
    require(numerator > 0 and numerator == 1 << exponent and denominator == (1 << p)-1
            and remainder >= 0 and remainder % 2 == 0, 'cofactor has an invalid binary form')
    return remainder//2, p


def by_cofactor(next_ids, seed):
    size = len(next_ids)
    m = [[int(i == j) for j in range(size)] for i in range(size)]
    for i, j in enumerate(next_ids):
        m[j][j] += 4
        m[j][i] -= 2
        m[i][j] -= 2
    minor = [row[:seed]+row[seed+1:] for i, row in enumerate(m) if i != seed]
    return 1+Fraction(3*determinant(minor), determinant(m))


def sparse_fraction(binary, n):
    # Form L = (I-2A)(I-2A)^T from unordered one-step constraints.
    # Eliminate unmarked vertices by symmetric Schur complements using exact rationals.
    lines = subprocess.check_output([str(binary), str(n), '--edges'], text=True).splitlines()
    size, seed = map(int, lines[0].split())
    require(len(lines) == size+1 and 0 <= seed < size, 'invalid width graph')
    diagonal = [1]*size
    rows = [{} for _ in range(size)]
    for i, line in enumerate(lines[1:]):
        j = int(line)
        require(0 <= j < size, 'edge outside the graph')
        if i != j:
            diagonal[j] += 4
            rows[i][j] = rows[j][i] = rows[i].get(j, 0)-2
        # A loop contributes +4-2-2 to its vertex.
    del lines
    leaves, pairs = deque(), deque()
    def queue(i):
        if i != seed and len(rows[i]) <= 2:
            (leaves if len(rows[i]) <= 1 else pairs).append(i)
    for i in range(size):
        queue(i)
    removed = 0
    while leaves or pairs:
        i = (leaves or pairs).pop()
        if rows[i] is None:
            continue
        neighbors = list(rows[i].items())
        pivot = diagonal[i]
        require(pivot > 0 and len(neighbors) <= 2, 'invalid positive definite pivot')
        for j, weight in neighbors:
            diagonal[j] -= weight*weight if pivot == 1 else Fraction(weight*weight, pivot)
            del rows[j][i]
        if len(neighbors) == 2:
            (j, a), (k, b) = neighbors
            rows[j][k] = rows[k][j] = rows[j].get(k, 0)-Fraction(a*b, pivot)
        rows[i] = None
        removed += 1
        for j, _ in neighbors:
            queue(j)
    require(removed == size-1 and not rows[seed] and diagonal[seed] > 0, 'incomplete elimination')
    return 1+Fraction(3, diagonal[seed])


def numeric_image(z, n):
    realizer = ''.join(str(d)*count for d, count in enumerate(z))+'0'*(n-n//2)
    return literal_step(realizer, 7)


def tiny_graph(n):
    m = n//2
    def step(z):
        return tuple(gap_counts(numeric_image(z, n)))
    first = set()
    for digits in combinations_with_replacement(range(10), m):
        if digits[-1]:
            first.add(step(tuple(digits.count(d) for d in range(10))))
    vertices = sorted({step(z) for z in first})
    index = {z:i for i, z in enumerate(vertices)}
    x = balanced_starts(n)[1]
    for _ in range(5):
        x = literal_step(x, 7)
    return [index[step(z)] for z in vertices], index[tuple(gap_counts(x))]


def rank_certificate():
    # Homogeneous prefix sums, omitting constant offsets before taking slopes.
    m = 12
    def prefixes(r):
        x, y, z, w = r
        return (0, z-w, z, z+w, 2*z, z+y, z+x, 2*m+z-x, 2*m+z-y)
    r = (10, 7, 3, 2)
    for target, expected_det in (((11, 9, 4, 2), 3), ((11, 7, 4, 2), -1)):
        c = prefixes(r)
        u = [min(v, 2*m-v) for v in c]
        require(len(set(u)) == 9 and max(u) < m, 'rank certificate has a tie')
        order = sorted(range(9), key=u.__getitem__, reverse=True)
        out = tuple(u[order[i]]-u[order[8-i]] for i in range(4))
        derivatives = []
        for j in range(4):
            p = list(r)
            p[j] += 1
            slopes = [(b-a)*(1 if a < m else -1) for a, b in zip(c, prefixes(p))]
            derivatives.append([slopes[order[i]]-slopes[order[8-i]] for i in range(4)])
        require(out == target and determinant(derivatives) == expected_det, 'image rank changed')
        r = out


def explicit_orbit(word):
    seen = {}
    while word not in seen:
        seen[word] = len(seen)
        word = literal_step(word, 7)
    start = seen[word]
    return start, list(seen)[start:]


def read_solver(binary, n):
    raw = subprocess.check_output([str(binary), str(n)], text=True).splitlines()
    stats = {k:int(v) for k, v in (s.split('=') for s in raw[0].split())}
    entry, anchor = [tuple(map(int, line.split('=')[1].split(','))) for line in raw[1:3]]
    spectrum = dict(tuple(map(int, pair.split(':'))) for pair in raw[3].split('=')[1].split(','))
    require(stats['width'] == n and sum(spectrum.values()) == stats['components'], 'malformed result')
    return stats, entry, anchor, spectrum


def census_checks(binary):
    data = HERE.parent/'data'
    census = {}
    for name in ('attractors_c1-9_n5-37.jsonl.gz', 'attractors_c7_n38-47.jsonl'):
        opener = gzip.open if name.endswith('.gz') else open
        with opener(data/name, 'rt') as f:
            for line in f:
                row = json.loads(line)
                if row['c'] == 7:
                    census.setdefault(row['n'], Counter())[row['len']] += 1
    with (data/'shift7-merged-orbits.csv').open() as f:
        recorded = {int(r['width']):(int(r['steps_from_merger']), int(r['period'])) for r in csv.DictReader(f)}
    for n in range(5, 120, 2):
        stats, entry, anchor, spectrum = read_solver(binary, n)
        starts = balanced_starts(n)
        word = starts[1]
        t0, _ = explicit_orbit(word)
        require(t0 == stats['steps_from_2P'], f'2P time at {n}')
        for _ in range(6):
            word = literal_step(word, 7)
        tail, cycle = explicit_orbit(word)
        result = stats['steps_after_six'], stats['period']
        require((tail, len(cycle)) == result and numeric_image(entry, n) == cycle[0], f'entry at {n}')
        require(min(tuple(gap_counts(w)) for w in cycle) == anchor, f'cycle identity at {n}')
        if n >= 49:
            require(recorded[n] == result and explicit_orbit(starts[9])[0] == stats['steps_from_S'], f'S time at {n}')
        if n <= 47:
            require(spectrum == census[n], f'full period spectrum at {n}')
        if n == 49:
            require(spectrum == {1:2, 2:1, 4:1, 7:1, 51:1}, 'full width-49 spectrum')
        if n <= 9:
            succ, seed = tiny_graph(n)
            require(decode(by_cofactor(succ, seed)) == result, f'exact determinant at width {n}')


def run(binary, width):
    if width is not None:
        value = sparse_fraction(binary, width)
        tail, period = decode(value)
        print(f'Width {width}, additional steps from the sixth word {tail}, period {period}.')
        print(f'Reduced fraction = 2^{value.numerator.bit_length()-1} / (2^{period} - 1)')
        if value.numerator.bit_length() <= 512:
            print(value)
        return
    census_checks(binary)
    for n, expected in ((49, (15,51)), (61, (4,10))):
        require(decode(sparse_fraction(binary, n)) == expected, f'direct sparse cofactor at width {n}')
    print('PASS. Static formula, four-dimensional image certificate, 58 odd widths from 5 to 119, and full odd-width spectra through 49.')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--solver', type=Path, help='use an existing shift7_width_graph executable')
    parser.add_argument('--width', type=int, help='evaluate just the exact sparse cofactor at an odd width')
    args = parser.parse_args()
    if args.width is not None and (args.width < 5 or args.width % 2 == 0):
        parser.error('--width must be an odd integer of at least five')
    rank_certificate()
    # Isolate loops, two-cycles, zero transient, multiple components, and a longer tail.
    for graph, seed, expected in (([0], 0, (0,1)), ([1,0,2], 0, (0,2)), ([1,2,3,2,4], 0, (2,2))):
        require(decode(by_cofactor(graph,seed)) == expected, 'cofactor control')
    if args.solver:
        run(args.solver.resolve(), args.width)
    else:
        with tempfile.TemporaryDirectory() as folder:
            solver = Path(folder)/'width_graph'
            subprocess.run(['c++','-O3','-std=c++17',str(HERE/'shift7_width_graph.cpp'),'-o',str(solver)],check=True)
            run(solver, args.width)


if __name__ == '__main__':
    main()

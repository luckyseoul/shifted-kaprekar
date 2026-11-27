"""Exact digit-reversal, last-step, square-spiral and first-agreement maps."""

import argparse
import csv
import io
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from math import comb, factorial, isqrt, prod
from pathlib import Path


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from named_constant_shifts import DATA, check, read_digits, states
from multiple_shift_constants import subtraction


@dataclass(frozen=True)
class Case:
    label: str
    n: int
    offset: int
    root: int
    witness: int
    bound: int
    exclude_repdigits: bool


def cases():
    original = [(3, 0, 495, 1, 6), (4, 0, 6174, 14, 7),
                (7, 4, 3974085, 1000000, 22),
                (13, 7, 7642097543088, 1111110000000, 27),
                (22, 7, 7654332108776443220988, 7777777775000000000000, 49)]
    for n, c, root, witness, bound in original:
        yield Case(f"shift {c}", n, c*((10**n - 1)//9), root, witness, bound, True)
    with (DATA / "named-constant-attractors.csv").open() as file:
        for row in csv.DictReader(file):
            if row["scope"] == "prefix":
                label = f"{row['constant']} {row['role']} {row['start_index']}"
                yield Case(label, int(row["width"]), int(row["additive_offset"]),
                           int(row["attractor"]), int(row["witness"]), int(row["sharp_steps"]), False)


def reverse(a, width):
    return int(str(a).zfill(width)[::-1])


def gaps(word):
    digits = sorted(map(int, word))
    return "".join(str(digits[-1-i] - digits[i]) for i in range(len(digits)//2))


def spiral(value):
    """Ulam coordinates. 1 is central, 2 is east, 3 is northeast."""
    if value < 1:
        raise ValueError("the square spiral begins at 1")
    r = (isqrt(value - 1) + 1) // 2
    back = (2*r + 1)**2 - value
    if back < 2*r:
        return r-back, -r
    if back < 4*r:
        return -r, back-3*r
    if back < 6*r:
        return back-5*r, r
    return r, 7*r-back


class OrbitGraph:
    """A vertex is an ordinary numeric output, labeled by its source gap word."""

    def __init__(self, case):
        self.case = case
        n = case.n
        place = 10**(n - n//2)
        ks = states(n)[int(case.exclude_repdigits):]
        ids = {k: i for i, k in enumerate(ks)}
        self.words = [(u+place-1)//place for u in ks]
        self.reversals = [place*a-u for a, u in zip(self.words, ks)]
        self.values = [(u+case.offset) % 10**n for u in ks]
        self.next = [ids[subtraction(x, n)] for x in self.values]
        self.root = self.values.index(case.root)
        check("fixed numeric root", self.next[self.root], self.root)
        self.depth = [-1] * len(ks)
        self.depth[self.root] = 0
        self.branch = [-1] * len(ks)
        for start in range(len(ks)):
            i = start
            path = []
            while self.depth[i] == -1:
                path.append(i)
                self.depth[i] = -2
                i = self.next[i]
            if self.depth[i] == -2:
                raise ArithmeticError("competing cycle")
            for v in reversed(path):
                self.depth[v] = self.depth[i] + 1
                self.branch[v] = v if i == self.root else self.branch[i]
                i = v
        check("worst-case numeric hitting time", max(self.depth) + 1, case.bound)
        if any(reverse(a, n//2) != r for a, r in zip(self.words, self.reversals)):
            raise ArithmeticError("digit-reversal coordinate mismatch")

    def witness_path(self):
        n = self.case.n
        first = (subtraction(self.case.witness, n) + self.case.offset) % 10**n
        path = [self.values.index(first)]
        while path[-1] != self.root:
            path.append(self.next[path[-1]])
        check("sharp witness trajectory", len(path), self.case.bound)
        return path


@cache
def start_weight(n, word):
    """Number of padded numeric starts having these sorted paired differences."""
    d = tuple(map(int, word))
    counts = [0]*10

    def insert_pair(i, lo, ways):
        hi = lo+d[i]
        counts[lo] += 1
        low_count = counts[lo]
        counts[hi] += 1
        # Update the multinomial for the enlarged histogram, including lo == hi.
        ways = ways*(2*i+1)*(2*i+2) // (low_count*counts[hi])
        if i+1 < len(d):
            result = sum(insert_pair(i+1, v, ways) for v in range(lo, hi-d[i+1]+1))
        elif n % 2:
            result = sum(ways*n//(counts[v]+1) for v in range(lo, hi+1))
        else:
            result = ways
        counts[lo] -= 1
        counts[hi] -= 1
        return result

    return sum(insert_pair(0, lo, 1) for lo in range(10-d[0]))


def last_steps(g):
    case = g.case
    n = case.n
    total = 10**n - (10 if case.exclude_repdigits else 0)
    sizes = Counter(b for b in g.branch if b != -1)
    largest = max(sizes, key=sizes.get)
    mass = Counter()
    for a, b in zip(g.words, g.branch):
        if b != largest:
            mass[b] += start_weight(n, str(a).zfill(n//2))
    # Every start has exactly one first image. Use the known population for
    # the largest group; the separate -1 group maps straight to the root.
    mass[largest] = total - sum(mass.values())
    gateway = max(sizes, key=mass.__getitem__)
    root_digits = sorted(str(case.root).zfill(n))
    anagrams = {b for b in sizes if sorted(str(g.values[b]).zfill(n)) == root_digits}
    permutations = factorial(n) // prod(factorial(v) for v in Counter(root_digits).values())
    return {"population": total, "image_predecessors": len(sizes), "gateway": g.values[gateway],
            "gateway_is_permutation": gateway in anagrams, "gateway_starts": mass[gateway]+1,
            "last_is_permutation": sum(mass[b] for b in anagrams) + permutations-1,
            "root_gap_starts": mass[-1]}


def spiral_statistics(g):
    xy = [spiral(v) if v else None for v in g.values]
    groups = defaultdict(list)
    observed = 0
    for i, j in enumerate(g.next):
        if i == j or xy[i] is None or xy[j] is None:
            continue
        u, v = g.values[i], g.values[j]
        x, y = xy[i]
        a, b = xy[j]
        observed += abs(x-a) == abs(y-b)
        groups[v%9, v//10**(g.case.n-1)].append((u, v, x+y, x-y, a+b, a-b))

    expected = Fraction()
    for rows in groups.values():
        dest = Counter(row[1] for row in rows)
        plus = Counter(row[4] for row in rows)
        minus = Counter(row[5] for row in rows)
        # Shuffle observed targets inside each stratum. An assignment to
        # itself counts as zero, although both diagonal labels would match.
        expected += Fraction(sum(plus[p]+minus[q]-2*dest[u] for u, v, p, q, r, s in rows),
                             len(rows))
    pairs = 0
    for sign in (-1, 1):
        freq = Counter(p[0]+sign*p[1] for p in xy if p is not None)
        pairs += sum(comb(v, 2) for v in freq.values())
        if g.case.exclude_repdigits and g.case.n >= 5:
            x, y = xy[g.root]
            check("shifted root alone on its spiral diagonal", freq[x+sign*y], 1)
    return sum(map(len, groups.values())), observed, expected, pairs


def census():
    rows = []
    for case in cases():
        g = OrbitGraph(case)
        g.witness_path()
        n = case.n
        ds = str(g.words[g.root]).zfill(n//2)
        diagonal_count = len({a-r for a, r in zip(g.words, g.reversals)})
        check("occupied digit-reversal diagonals", diagonal_count, comb(n//4 + 9, 9))
        if n == 22:
            nested_count = sum(gaps(gaps(str(a).zfill(n//2))) == "84" for a in g.words)
            check("eleven-digit gap words nesting to 84", nested_count, 4900)
        edges, observed, expected, pairs = spiral_statistics(g)
        row = {"map": case.label, "width": n, "offset": str(case.offset).zfill(n),
               "root": str(case.root).zfill(n), "root_gaps": ds, "one_step_outputs": len(g.values),
               "native_diagonals": diagonal_count, **last_steps(g)}
        row["gateway"] = str(row["gateway"]).zfill(n)
        x, y = spiral(case.root)
        row.update(root_ulam_x=x, root_ulam_y=y, spiral_edges=edges, diagonal_edges=observed,
                   shuffled_expected=str(expected), available_diagonal_pairs=pairs)
        rows.append(row)
    return rows


@cache
def agreement_sites(alphabet):
    """Shortest numeric agreement at every possible first-agreement gap state."""
    ks = sorted(set(states(5))-{0})
    index = {k: i for i, k in enumerate(ks)}
    moves = [[1 << index[subtraction((k+c*11111)%100000, 5)] for k in ks] for c in alphabet]
    initial = (1 << len(ks))-1
    visited = {initial}
    frontier = {initial}
    first = {}
    length = 0
    while frontier:
        fresh = set()
        for subset in frontier:
            members = []
            bits = subset
            while bits:
                bit = bits & -bits
                members.append(bit.bit_length()-1)
                bits ^= bit
            for move in moves:
                target = 0
                for i in members:
                    target |= move[i]
                if target & (target-1) == 0:
                    k = ks[target.bit_length()-1]
                    first.setdefault((k+999)//1000, length+2)
                elif target not in visited:
                    fresh.add(target)
        visited.update(fresh)
        frontier = fresh
        length += 1
    return first, len(visited)


def sequence_trace(digits):
    """Full five-digit numeric image sizes, final gap word, and first common number."""
    values = set(states(5))-{0}
    counts = [99_990]
    for c in map(int, digits):
        counts.append(len(values))
        if len(values) == 1:
            k = next(iter(values))
            return counts, (k+999)//1000, (k+c*11111)%100000
        values = {subtraction((k+c*11111)%100000, 5) for k in values}
    raise ArithmeticError("no common numeric image in the supplied shifts")


def verify_sequences():
    for alphabet, subsets, sites in [(tuple(range(1, 10)), 58807, 20),
                                     (tuple(range(10)), 214931, 24)]:
        first, visited = agreement_sites(alphabet)
        check("non-singleton subsets and first-agreement sites", (visited, len(first)), (subsets, sites))
        endpoints = set()
        for word in first:
            k = 1000*word - reverse(word, 2)
            endpoints.update((k+c*11111)%100000 for c in alphabet)
        check("distinct first-agreement numbers", len(endpoints), sites*len(alphabet))
    streams = read_digits()
    for seq, result in [(streams["pi"][1], (37, 75, 86054)), (streams["phi"][1], (79, 82, 26416)),
                        (streams["e"][1], (40, 84, 6174)), (streams["sqrt3"][1], (36, 85, 51608)),
                        ("142563789", (9, 84, 83951)), ("12153746", (8, 85, 51608))]:
        sizes, state, number = sequence_trace(seq)
        check("first common numeric image", (len(sizes)-1, state, number), result)


def verify_nested_words():
    expected = [("5",), ("62","4"), ("953","6"), ("986432","752","5"),
                ("98765543310","97431","84","4")]
    for case, tower in zip(cases(), expected):
        word = str(case.root).zfill(case.n)
        for level in tower:
            word = gaps(word)
            check("nested gap word", word, level)
        check("final gap word length", len(word), 1)
    for word, k in [("953",594), ("752",495), ("97431",83952), ("84",36)]:
        check("nested ordinary subtraction", subtraction(int(word), len(word)), k)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", action="store_true", help="write the fixed-map census to stdout")
    args = parser.parse_args()
    rows = census()
    out = io.StringIO()
    writer = csv.DictWriter(out, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    if args.csv:
        sys.stdout.write(out.getvalue())
        return
    check("committed census", out.getvalue(), (DATA / "structural-map-census.csv").read_text())
    check("first spiral ring", [spiral(i) for i in range(1, 10)],
          [(0,0),(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1),(0,-1),(1,-1)])
    for row in rows[2:5]:
        check("shifted gateway anagram", row["gateway_is_permutation"], True)
    check("three published shifted graphs, exact diagonal edges",
          (sum(r["spiral_edges"] for r in rows[2:5]), sum(r["diagonal_edges"] for r in rows[2:5])),
          (173179, 0))
    check("shifted unordered spiral diagonal pairs", [r["available_diagonal_pairs"] for r in rows[2:5]],
          [21, 27, 1])
    check("classical diagonal transition", (subtraction(8532, 4), spiral(8532), spiral(6174)),
          (6174, (-46, -21), (-28, -39)))
    verify_nested_words()
    verify_sequences()
    print("PASS. Twelve fixed maps, exact start weights, spiral controls and five-digit agreement sites.")


if __name__ == "__main__":
    main()

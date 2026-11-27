"""Reproduce the decimal-constant offset, target, window and digit-stream experiments."""

import argparse
import csv
import io
import sys
from collections import Counter
from fractions import Fraction
from functools import cache
from itertools import combinations_with_replacement, pairwise, permutations
from pathlib import Path
from random import Random


HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from multiple_shift_constants import subtraction
from verify_shift_recovery import decode


DATA = HERE.parent / "data"
CATALOG = DATA / "named-constant-attractors.csv"


def check(label, actual, expected):
    if actual != expected:
        raise ArithmeticError(f"{label}: {actual!r} != {expected!r}")


def read_digits():
    constants = {}
    for line in (DATA / "mathematical-constant-digits.txt").read_text().splitlines():
        name, value = line.split()
        integer, fractional = value.split(".")
        check(f"{name} decimal places", len(fractional), 1024)
        constants[name] = (integer, fractional)
    return constants


@cache
def states(n):
    """All possible sorted subtractions, including the repdigit state zero."""
    zeros = "0" * (n - n // 2)
    result = []
    for digits in combinations_with_replacement("0123456789", n // 2):
        high = "".join(reversed(digits)) + zeros
        result.append(int(high) - int(high[::-1]))
    return tuple(result)


@cache
def five_digit_lookup():
    return tuple(subtraction(x, 5) for x in range(100_000))


@cache
def basin(n, offset):
    """Return (universal fixed point, sharp steps, witness), or None for a competing cycle."""
    modulus = 10**n
    small = five_digit_lookup() if n == 5 else None
    depth = {}
    root = None
    for start in states(n):
        if start in depth:
            continue
        u = start
        path, seen = [], set()
        while u not in depth and u not in seen:
            seen.add(u)
            path.append(u)
            x = (u + offset) % modulus
            u = small[x] if small is not None else subtraction(x, n)
        if u not in depth:
            if path[-1] != u or (root is not None and root != u):
                return None
            root = u
            depth[u] = 0
            path.pop()
        h = depth[u]
        for v in reversed(path):
            h += 1
            depth[v] = h
    farthest = max(depth, key=depth.__getitem__)
    place = 10**(n - n // 2)
    witness = ((farthest + place - 1) // place) * place
    return (root + offset) % modulus, depth[farthest] + 1, witness


def test_block(n, block):
    target = int(block)
    forced = (target - subtraction(target, n)) % 10**n
    for role, offset in (("offset", target), ("target", forced)):
        hit = basin(n, offset)
        if hit is not None:
            if role == "target":
                check("forced target", hit[0], target)
            yield role, offset, hit


def origins(integer, fractional):
    significant = (integer if integer != "0" else "") + fractional
    return significant, (0, 1) if integer != "0" else (0,)


def catalog(constants):
    entries = []
    for name, (integer, fractional) in constants.items():
        digits, starts = origins(integer, fractional)
        for scope, widths in (("prefix", range(5, 23)), ("window", (17,))):
            indices = starts if scope == "prefix" else range(1000)
            for n in widths:
                for i in indices:
                    block = digits[i:i+n]
                    for role, offset, (root, steps, witness) in test_block(n, block):
                        entries.append((scope, name, n, i, block, role, f"{offset:0{n}d}",
                                        f"{root:0{n}d}", steps, f"{witness:0{n}d}"))
    return entries


def format_catalog(entries):
    out = io.StringIO()
    writer = csv.writer(out, lineterminator="\n")
    writer.writerow(("scope", "constant", "width", "start_index", "block", "role",
                     "additive_offset", "attractor", "sharp_steps", "witness"))
    writer.writerows(entries)
    return out.getvalue()


def verify_hit(n, offset, root, steps, witness):
    """Independent positive certificate by shrinking ordinary numeric image sets."""
    modulus = 10**n
    weights = [10**(n-1-i) - 10**i for i in reversed(range(n // 2))]
    values = {(sum(d*w for d, w in zip(gaps, weights)) + offset) % modulus
              for gaps in combinations_with_replacement(range(10), n // 2)}
    for i in range(1, steps):
        if len(values) < 2:
            raise ArithmeticError(f"image collapsed early at {n=} {offset=} {i=}")
        values = {(subtraction(x, n) + offset) % modulus for x in values}
    check("final numeric image", values, {root})
    check("fixed point", (subtraction(root, n) + offset) % modulus, root)
    x = witness
    for i in range(steps):
        if x == root:
            raise ArithmeticError(f"witness arrived early at step {i}")
        x = (subtraction(x, n) + offset) % modulus
    check("witness endpoint", x, root)


def disallowed(word):
    """A third ordinary ascent contradicts the proved ascending-jump bound."""
    jumps = [ord(b) - ord(a) for a, b in pairwise(word)]
    return sum(j > 0 for j in jumps[:-1]) + (jumps[-1] > 1) > 2


def limit_neighbours(digits):
    """Bracket a fractional part by consecutive attainable normalized limits."""
    scale = 10**32
    t = int(digits[:32])  # true value is in [t/scale, (t+1)/scale]
    for length in range(1, 9):
        place = 10**length
        denom = 9 * place
        left, right = 0, denom
        unresolved = False
        for word in combinations_with_replacement("0123456789", length):
            a = int("".join(reversed(word)))
            last = int(word[0])
            for j in range(-9, 10):
                low = 9*a + j*place
                high = low + last
                if high*scale <= t*denom:
                    left = max(left, high)
                elif low*scale >= (t+1)*denom:
                    right = min(right, low)
                else:
                    unresolved = True
                    break
            if unresolved:
                break
        if not unresolved:
            return Fraction(left, denom), Fraction(right, denom)
    raise ArithmeticError("supplied precision did not separate the limit intervals")


def repdigit_exclusions(constants):
    neighbours = {"pi": ("2/15", "32/225"), "phi": ("139/225", "232/375"),
                  "e": ("323/450", "6469/9000"), "sqrt2": ("37/90", "373/900"),
                  "sqrt3": ("183/250", "65887/90000"), "ln2": ("31/45", "157/225"),
                  "gamma": ("173/300", "1733/3000")}
    for name, (_, fractional) in constants.items():
        check(f"normalized limits around {name}", limit_neighbours(fractional),
              tuple(map(Fraction, neighbours[name])))
    largest_cutoff = 0
    for integer, fractional in constants.values():
        significant, starts = origins(integer, fractional)
        for i in starts:
            digits = significant[i:]
            # A later digit in 1..8 absorbs a possible +/-1 before it can
            # reach the forbidden prefix, even if any following digits carry.
            cutoff = next(j + 1 for j in range(2, 50)
                          if digits[j] in "12345678" and disallowed(digits[:j]))
            largest_cutoff = max(largest_cutoff, cutoff)
            for n in range(5, cutoff):
                modulus = 10**n
                repunit = (modulus - 1) // 9
                for s in range(-9, 10):
                    translated = (int(digits[:n]) + s*repunit) % modulus
                    check("repdigit translate in image", decode(n, translated), [])
            for s in range(10):
                rotated = "".join(str((int(d) + s) % 10) for d in digits[:50])
                stop = next(n for n in range(3, 50) if disallowed(rotated[:n]))
                largest_cutoff = max(largest_cutoff, stop)
                for n in range(5, stop):
                    check("digitwise translate in image", decode(n, int(rotated[:n])), [])
    check("largest structural cutoff", largest_cutoff, 11)

    for root in ("3974085", "7642097543088", "7654332108776443220988"):
        n = len(root)
        modulus = 10**n
        repunit = (modulus - 1) // 9
        possible = {f"{(int(root) - s*repunit) % modulus:0{n}d}" for s in range(-9, 10)}
        possible.update("".join(str((int(d) + s) % 10) for d in root) for s in range(10))
        for name, (integer, fractional) in constants.items():
            stream, _ = origins(integer, fractional)
            matches = [i for i in range(1000) if stream[i:i+n] in possible]
            check(f"{root} in translated {name} windows", matches, [])


def schedule(n, digits):
    modulus = 10**n
    repunit = (modulus - 1) // 9
    values = set(states(n)) - {0}
    for step, c in enumerate(map(int, digits), 1):
        offset = c * repunit
        if len(values) == 1:
            return step, (next(iter(values)) + offset) % modulus
        values = {subtraction((u + offset) % modulus, n) for u in values}
    raise ArithmeticError(f"digit stream did not synchronize in supplied range at width {n}")


def check_streams(constants):
    expected = {"pi": (37, 109, 265, 723), "phi": (79, 120, 138, 388),
                "e": (40, 86, 60, 312), "sqrt2": (21, 74, 204, 651),
                "sqrt3": (36, 82, 98, 243), "ln2": (39, 159, 67, 414),
                "gamma": (10, 178, 105, 281)}
    for name, (_, fraction) in constants.items():
        times = tuple(schedule(n, fraction)[0] for n in (5, 7, 13, 22))
        check(f"{name} first common steps", times, expected[name])

    lookup = five_digit_lookup()
    values = {x for x, k in enumerate(lookup) if k}
    check("five-digit starts", len(values), 99_990)
    for step, c in enumerate(map(int, constants["e"][1][:41]), 1):
        values = {(lookup[x] + c * 11_111) % 100_000 for x in values}
        if step in (39, 40, 41):
            check(f"e stream step {step}", values, {39: {70738, 73708},
                                                     40: {6174}, 41: {19387}}[step])


def controls(constants):
    all_five = {a for a in range(100_000) if basin(5, a) is not None}
    check("five-digit offsets having a global fixed point", len(all_five), 3997)
    for block, role, expected in [("31415", "offset", (5, 60)), ("61803", "target", (4, 120))]:
        pool = {int("".join(p)) for p in permutations(block)}
        offsets = [p if role == "offset" else (p - subtraction(p, 5)) % 100_000 for p in pool]
        check(f"{block} permutations", (sum(a in all_five for a in offsets), len(pool)), expected)

    joined = "2" + constants["e"][1][:17]
    middle = joined[1:-1]
    left = [d for d in range(10) if basin(17, int(str(d) + middle))]
    right = [d for d in range(10) if basin(17, int(middle + str(d)))]
    check("successful outer digits", (left, right), ([2, 3, 4, 6], [3]))
    rng = Random(6174)
    controls_seen = set()
    pairs = Counter()
    while len(controls_seen) < 4096:
        inner = list(middle)
        rng.shuffle(inner)
        joined_control = joined[0] + "".join(inner) + joined[-1]
        if joined_control in controls_seen or joined_control == joined:
            continue
        controls_seen.add(joined_control)
        pair = tuple(basin(17, int(w)) is not None for w in (joined_control[:-1], joined_control[1:]))
        pairs[pair] += 1
    check("17-digit matched controls", pairs, {(False, False): 4064, (True, False): 18,
                                                (False, True): 14})

    rng = Random(6174)
    prefix = constants["e"][1][:40]
    initial = set(states(5)) - {0}
    lookup = five_digit_lookup()
    edges = [{u: lookup[(u + c*11111) % 100000] for u in initial} for c in range(10)]
    by40 = at40 = both = 0
    for _ in range(10_000):
        first = list(prefix[:-1])
        rng.shuffle(first)
        values = initial
        for i, c in enumerate(map(int, first + [prefix[-1]]), 1):
            if len(values) == 1:
                by40 += 1
                if i == 40:
                    at40 += 1
                    both += (next(iter(values)) + c*11111) % 100000 == 6174
                break
            values = {edges[c][u] for u in values}
    check("40-digit matched controls", (by40, at40, both), (6995, 175, 14))


def check_seeds(constants):
    maps = [(3, 0, 495), (4, 0, 6174), (7, 4, 3974085),
            (13, 7, 7642097543088), (22, 7, 7654332108776443220988)]
    for name, expected in {"pi": [4, 3, 11, 11, 21], "phi": [3, 7, 7, 16, 45],
                           "e": [3, 5, 13, 12, 28]}.items():
        observed = []
        for n, c, root in maps:
            x = int(constants[name][1][:n])
            offset = c*((10**n - 1)//9)
            for h in range(50):
                if x == root:
                    break
                x = (subtraction(x, n) + offset) % 10**n
            check("seed reached root", x, root)
            observed.append(h)
        check(f"{name} seed times", observed, expected)

    archive = HERE.parents[1] / "independent-checks" / "step_distributions.txt"
    lines = archive.read_text().splitlines()
    row = next(lines[i+1] for i, header in enumerate(lines) if header.startswith("n=22 c=7 "))
    histogram = dict(tuple(map(int, item.split(":"))) for item in row.split())
    check("width-22 starting population", sum(histogram.values()), 10**22 - 10)
    check("width-22 starts taking at least 45 steps",
          sum(count for h, count in histogram.items() if h >= 45), 2_306_681_309_994_858_412)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog", action="store_true", help="emit all positive offset and target cases")
    args = parser.parse_args()
    constants = read_digits()
    rows = catalog(constants)
    rendered = format_catalog(rows)
    if args.catalog:
        sys.stdout.write(rendered)
        return
    check("committed catalog", rendered, CATALOG.read_text())
    for n, offset, root, steps, witness in {
        (row[2], int(row[6]), int(row[7]), row[8], int(row[9])) for row in rows
    }:
        verify_hit(n, offset, root, steps, witness)
    check("catalog counts", Counter((row[0], row[5]) for row in rows),
          {("prefix", "offset"): 6, ("prefix", "target"): 1,
           ("window", "offset"): 17, ("window", "target"): 20})
    check("prefix attractors at the classical digit-sum minimum",
          [row[7] for row in rows if row[0] == "prefix"
           and sum(map(int, row[7])) == 9 * ((row[2] + 1) // 2)], [])
    repdigit_exclusions(constants)
    check_seeds(constants)
    check_streams(constants)
    controls(constants)
    print("PASS. Prefix hits: 6 natural offsets, 1 literal target; 17-digit window hits: 17 and 20.")
    print("All positive sharp bounds, all-width prefix exclusions, stream times and controls reproduced.")


if __name__ == "__main__":
    main()

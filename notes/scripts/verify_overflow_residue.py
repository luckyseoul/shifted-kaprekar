"""Verify the overflow lemma, the residue of balanced widths and every balanced fixed point.

Checks, in order:
  1. Exhaustive small widths: every fixed point of F_{n,c} with c >= 3 overflows; the
     non-overflowing fixed points for c = 1, 2 are shifts of ordinary fixed points; every
     ordinary fixed point has a digit >= 7; every balanced fixed point has c*n = 1 (mod 9).
  2. The same statements on every archived fixed point (all shifts to width 37, shift 7
     to width 181).
  3. All-width list of balanced fixed points for every positive shift, from the digit-count
     equations, including the exact solution of the rank-deficient systems.
  4. A second fixed point at the width of every balanced fixed point outside shifts 4, 7.
  5. Other bases: universality, overflow and digit-sum residues of selected attractors.
  6. The shift-7 near miss at width 49.
  7. Orbit statistics of the four balanced starts at shift 7, widths 20-69.

Python 3.10+, standard library only. Exits non-zero on the first failed check.
"""
import gzip
import json
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations_with_replacement
from math import ceil, floor, lcm
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE.parent / "data"
sys.path.insert(0, str(HERE))
import verify_balanced_fixed_points as charts  # noqa: E402
from verify_descending_runs import literal_step  # noqa: E402


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def H(n, base=10):
    return (base - 1) * ((n + 1) // 2)


def digit_sum(word):
    return sum(map(int, word))


def gaps_of(word):
    s = sorted(word)
    n = len(s)
    z = [0] * 10
    for i in range(n // 2):
        z[int(s[n - 1 - i]) - int(s[i])] += 1
    return tuple(z)


def word_from_gaps(z, n, c):
    """Numeric output U(z) of any word with gap counts z, and its overflow bit."""
    m = n // 2
    desc = "".join(str(d) * z[d] for d in range(9, -1, -1))
    require(len(desc) == m, f"gap vector {z} does not have {m} pairs")
    total = int(desc) * 10 ** (n - m) - int(desc[::-1]) + c * ((10 ** n - 1) // 9)
    return str(total % 10 ** n).zfill(n), total // 10 ** n


def overflow(word, c):
    ascending = "".join(sorted(word))
    n = len(word)
    return (int(ascending[::-1]) - int(ascending) + c * ((10 ** n - 1) // 9)) // 10 ** n


def six_family(n):
    """The classical fixed words 6174, 631764, 63317664, ... at even width n >= 4."""
    m = n // 2
    return "6" + "3" * (m - 2) + "17" + "6" * (m - 2) + "4"


def shifted(word, c):
    return "".join(str(int(ch) + c) for ch in word)


def check_fixed_point_facts(n, c, word, record):
    """The statements of the note for one non-repdigit fixed point of F_{n,c}."""
    eps = overflow(word, c)
    s = digit_sum(word)
    if c >= 3:
        require(eps == 1, f"non-overflowing fixed point at shift {c}: {word}")
    if c in (3, 6, 9):
        require(s % 3 == 2, f"digit sum {s} not 2 mod 3 at shift {c}: {word}")
    if c >= 1 and eps == 0:
        require(min(word) >= str(c), f"digit below the shift without overflow: {word}")
        y = "".join(str(int(ch) - c) for ch in word)
        require(literal_step(y, 0) == y, f"{word} minus the repdigit is not an ordinary fixed point")
        require(s >= H(n) + c * n, f"digit-sum bound fails for {word}")
        record["nonoverflow"].append((n, c, word))
    if c == 0:
        require(max(word) >= "7", f"ordinary fixed point without a digit 7, 8 or 9: {word}")
        if max(word) <= "8":
            record["ordinary_max_le_8"].append((n, word))
    if c >= 1 and s == H(n):
        require(eps == 1, f"balanced fixed point without overflow: {word}")
        require(c * n % 9 == 1, f"balanced fixed point with c*n mod 9 = {c * n % 9}: {word}")
        record["balanced"].append((n, c, word))
    record["count"][c] += 1


# 1. Exhaustive small widths ------------------------------------------------------------

def exhaustive(nmax):
    record = {"count": Counter(), "nonoverflow": [], "ordinary_max_le_8": [], "balanced": []}
    for n in range(3, nmax + 1):
        m = n // 2
        modulus = 10 ** n
        repunit = (modulus - 1) // 9
        place = 10 ** (n - m)
        for asc in combinations_with_replacement("0123456789", m):
            if asc[-1] == "0":
                continue
            ascending = "".join(asc)
            k = int(ascending[::-1]) * place - int(ascending)
            z = Counter(asc)
            for c in range(10):
                word = str((k + c * repunit) % modulus).zfill(n)
                s = sorted(word)
                if Counter(str(int(s[n - 1 - i]) - int(s[i])) for i in range(m)) != z:
                    continue
                require(literal_step(word, c) == word, f"gap test disagrees with the map at {word}")
                check_fixed_point_facts(n, c, word, record)
    expected_nonoverflow = sorted((n, c, shifted(six_family(n), c))
                                  for n in range(4, nmax + 1, 2) for c in (1, 2))
    require(sorted(record["nonoverflow"]) == expected_nonoverflow,
            "non-overflowing fixed points differ from the shifted 6174 family")
    require(sorted(record["ordinary_max_le_8"]) == [(n, six_family(n)) for n in range(4, nmax + 1, 2)],
            "ordinary fixed points without 9 differ from the 6174 family")
    return record


# 2. Archived fixed points --------------------------------------------------------------

def archived_fixed_points():
    with gzip.open(DATA / "attractors_c1-9_n5-37.jsonl.gz", "rt") as f:
        for line in f:
            r = json.loads(line)
            if r["len"] == 1:
                yield r["n"], r["c"], tuple(r["members"][0])
    with open(DATA / "attractors_c7_n38-47.jsonl") as f:
        for line in f:
            r = json.loads(line)
            if r["len"] == 1:
                yield r["n"], r["c"], tuple(r["members"][0])
    with open(DATA / "shift7_fixed_states_n48-181.txt") as f:
        for line in f:
            if not line.startswith("#"):
                t = line.split()
                yield int(t[0]), 7, tuple(map(int, t[2:12]))


ARCHIVED_BALANCED = sorted([
    (7, 4, "3974085"), (10, 1, "0864197532"), (11, 5, "49755555306"), (11, 5, "50765554296"),
    (11, 5, "52076542986"), (13, 7, "7642097543088"), (14, 2, "20865430987533"),
    (14, 2, "20884421995533"), (22, 7, "7654332108776443220988"),
    (23, 2, "20888865432220987555533"), (23, 2, "20999884422221995544433"),
    (28, 1, "1098866554422109977665533212"), (37, 1, "1099987666554432211099877665554322212")])


def archived():
    record = {"count": Counter(), "nonoverflow": [], "ordinary_max_le_8": [], "balanced": []}
    shift7 = []
    for n, c, z in archived_fixed_points():
        word, _ = word_from_gaps(z, n, c)
        require(literal_step(word, c) == word and gaps_of(word) == z, f"archived state {n},{c},{z} not fixed")
        check_fixed_point_facts(n, c, word, record)
        if c == 7:
            shift7.append((n, digit_sum(word) - H(n), z, word))
    require(sorted(record["balanced"]) == ARCHIVED_BALANCED, "archived balanced list changed")
    require(sorted(record["nonoverflow"]) == sorted((n, c, shifted(six_family(n), c))
                                                    for n in range(6, 37, 2) for c in (1, 2)),
            "archived non-overflowing fixed points differ from the shifted 6174 family")
    return record, shift7


# 3. Every balanced fixed point at every width ------------------------------------------

def rational_line(rows):
    """Solve rows (integer, last entry the right side) over Q.

    Returns (pivots, reduced rows, number of unknowns); raises if inconsistent."""
    rows = [[Fraction(a) for a in r] for r in rows]
    size = len(rows[0]) - 1
    pivots, r = [], 0
    for col in range(size):
        p = next((i for i in range(r, len(rows)) if rows[i][col]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        pv = rows[r][col]
        rows[r] = [a / pv for a in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][col]:
                f = rows[i][col]
                rows[i] = [a - f * b for a, b in zip(rows[i], rows[r])]
        pivots.append(col)
        r += 1
    require(all(row[-1] == 0 for row in rows[r:]), "inconsistent rank-deficient system")
    return pivots, rows[:r], size


def integer_points_on_line(rows):
    """Nonnegative integer solutions of a system with a one-dimensional solution line.

    Returns ("finite", [x, ...]) or ("ray", period, [first point of each residue class],
    direction per period)."""
    pivots, reduced, size = rational_line(rows)
    free = [j for j in range(size) if j not in pivots]
    require(len(free) == 1, f"solution set of dimension {len(free)} is not handled")
    f = free[0]
    # x_f = t; x_pivot = rhs - coeff * t.
    lines = {f: (Fraction(0), Fraction(-1))}
    for i, col in enumerate(pivots):
        lines[col] = (reduced[i][-1], reduced[i][f])
    lo, hi = Fraction(0), None
    for rhs, coeff in lines.values():
        if coeff > 0:
            bound = rhs / coeff
            hi = bound if hi is None else min(hi, bound)
        elif coeff < 0:
            lo = max(lo, rhs / coeff)
        else:
            require(rhs.denominator == 1, "non-integral constant coordinate")
            if rhs < 0:
                return "finite", []
    period = lcm(*(c.denominator for pair in lines.values() for c in pair))
    first = ceil(lo)

    def point(t):
        x = [rhs - coeff * t for rhs, coeff in (lines[j] for j in range(size))]
        return [int(a) for a in x] if all(a.denominator == 1 and a >= 0 for a in x) else None

    if hi is not None:
        return "finite", [p for t in range(first, floor(hi) + 1) if (p := point(t)) is not None]
    starts = [p for t in range(first, first + period) if (p := point(t)) is not None]
    step = [int(-coeff * period) for rhs, coeff in (lines[j] for j in range(size))]
    require(all(s >= 0 for s in step), "unbounded line leaves the orthant")
    return "ray", period, starts, step


def counts_word(support, chamber, x, c, odd):
    base, free, _, _ = chamber
    counts = base.copy()
    for j, a in zip(free, x):
        counts[j] += a
    return charts.output_word(support, counts, c, odd), counts


CHART_COUNT = Counter()


def classify_balanced(c, odd, ray_width):
    finite, rays = set(), []
    for mask in range(2, 1 << 10):
        support = tuple(d for d in range(10) if mask >> d & 1)
        for chamber in charts.chambers(support, c, odd):
            for lows, middle in charts.restricted_stairs(support, odd):
                CHART_COUNT["systems"] += 1
                try:
                    delta = charts.unique_or_empty(charts.equations(support, lows, middle, chamber))
                    solutions = [] if delta is None else [delta]
                except ArithmeticError as error:
                    if not str(error).startswith("unresolved integer system"):
                        raise
                    CHART_COUNT["rank-deficient"] += 1
                    kind, *rest = integer_points_on_line(charts.equations(support, lows, middle, chamber))
                    if kind == "finite":
                        solutions = rest[0]
                    else:
                        period, starts, step = rest
                        for start in starts:
                            members = []
                            k = 0
                            while True:
                                x = [a + k * s for a, s in zip(start, step)]
                                word, _ = counts_word(support, chamber, x, c, odd)
                                if len(word) > ray_width:
                                    break
                                members.append(word)
                                k += 1
                            require(len(members) >= 3, "ray checked at too few widths")
                            far = [a + (k + 40) * s for a, s in zip(start, step)]
                            members.append(counts_word(support, chamber, far, c, odd)[0])
                            for word in members:
                                require(literal_step(word, c) == word and digit_sum(word) == H(len(word)),
                                        f"ray member is not a balanced fixed point: {word}")
                            widths = [len(w) for w in members]
                            require(len(set(widths[i + 1] - widths[i] for i in range(len(widths) - 2))) == 1,
                                    "ray widths are not an arithmetic progression")
                            require(widths[-1] - widths[0] == (len(widths) + 39) * (widths[1] - widths[0]),
                                    "far ray member has the wrong width")
                            rays.append((c, odd, widths[0], widths[1] - widths[0], len(members) - 1, members[0],
                                         widths[-1]))
                        solutions = []
                for x in solutions:
                    word, _ = counts_word(support, chamber, x, c, odd)
                    require(literal_step(word, c) == word, f"chart solution not fixed: {word}")
                    require(digit_sum(word) == H(len(word)), f"chart solution not balanced: {word}")
                    finite.add(word)
    return finite, rays


EXPECTED_FINITE_WIDTHS = {
    1: [10, 28, 37, 46, 64, 73, 91, 109],
    2: [14, 14, 23, 23, 41, 59, 77, 122, 185],
    3: [], 4: [7], 5: [2, 11, 11, 11], 6: [], 7: [4, 13, 22], 8: [], 9: []}
# Shift 1 also has two unbounded families: even widths 82 + 18k and odd widths 127 + 18k.
EXPECTED_RAYS = [(1, 0, 82, 18), (1, 1, 127, 18)]


def all_balanced(ray_width=400):
    finite, rays = {}, []
    for c in range(1, 10):
        words = set()
        for odd in (0, 1):
            w, r = classify_balanced(c, odd, ray_width)
            words |= w
            rays += r
        finite[c] = sorted(words, key=lambda w: (len(w), w))
        require(sorted(map(len, finite[c])) == EXPECTED_FINITE_WIDTHS[c],
                f"shift {c}: balanced widths {sorted(map(len, finite[c]))}")
        for w in finite[c]:
            require(c * len(w) % 9 == 1, f"balanced width violates the residue: {c}, {w}")
    require(sorted(r[:4] for r in rays) == EXPECTED_RAYS, f"rays changed: {rays}")
    ray_words = {w for r in rays for w in [r[5]]}
    for c, words in finite.items():
        require(not set(words) & ray_words, "a ray start is also listed as an isolated point")
    require((CHART_COUNT["systems"], CHART_COUNT["rank-deficient"]) == (2338219, 8),
            f"system counts changed: {dict(CHART_COUNT)}")
    # Shift 1: every width n = 1 (mod 9) from 10 on except 19 and 55.
    ray_widths = {first + k * step for c, odd, first, step, *_ in rays for k in range(80)}
    shift1 = {len(w) for w in finite[1]} | ray_widths
    require({n for n in shift1 if n <= 1200} == {n for n in range(10, 1201) if n % 9 == 1} - {19, 55},
            "shift-1 balanced widths are not the stated set")
    # Shift 2: the balanced fixed points at 23, 41, 59, 77 lie on one line of gap counts.
    line = [tuple(a + k * d for a, d in zip((2, 0, 2, 0, 0, 0, 2, 3, 1, 1), (1, 0, 3, 0, 0, 0, 3, -1, 3, 0)))
            for k in range(4)]
    on_line = sorted(gaps_of(w) for w in finite[2] if gaps_of(w) in line)
    require(on_line == sorted(line), "shift-2 line of balanced fixed points")
    # Shifts 4 and 7: each balanced fixed point is the only fixed point at its width.
    for c in (4, 7):
        for w in finite[c]:
            require(charts.fixed_points(len(w), c) == [w], f"balanced fixed point {w} is not alone")
    # Agreement with the independent census below width 38.
    census = sorted((len(w), c, w) for c, words in finite.items() for w in words if 5 <= len(w) <= 37)
    require(census == ARCHIVED_BALANCED, "all-width list disagrees with the archived census")
    return finite, rays


# 4. Second fixed points at balanced widths outside shifts 4 and 7 ----------------------

def second_fixed_point(n, c, word, same_width):
    """Return a fixed point of F_{n,c} different from word."""
    for other in same_width:
        if other != word:
            return other
    m, e = n // 2, n % 2
    if e == 0 and c in (1, 2):
        return shifted(six_family(n), c)
    if c == 1 and e == 1 and m % 3 == 0 and m >= 9:
        a = (m - 9) // 3   # published odd shift-1 cone (a,2,0,0,b+3,2a-b,2,0,b,2), b = 0
        return word_from_gaps((a, 2, 0, 0, 3, 2 * a, 2, 0, 0, 2), n, 1)[0]
    if c == 2 and e == 1 and m % 3 == 2 and m >= 11:
        t = (m - 2) // 3   # published shift-2 row for e = 1, m = 3t+2
        return word_from_gaps((0, 0, t, 1, t - 1, 1, 0, 1, t - 1, 1), n, 2)[0]
    raise ArithmeticError(f"no second fixed point prepared for {n},{c}")


def nonuniqueness(finite, rays, ray_width=400):
    checked = 0
    words = [(len(w), c, w) for c in (1, 2, 5) for w in finite[c] if len(w) >= 5]
    for n, c, w in words:
        same = [v for nn, cc, v in words if nn == n and cc == c]
        other = second_fixed_point(n, c, w, same)
        require(other != w and literal_step(other, c) == other, f"no second fixed point at {n},{c}")
        checked += 1
    for c, odd, first, step, count, _, far in rays:
        for n in list(range(first, ray_width + 1, step)) + [far]:
            # The ray member itself is rebuilt from the chart family in all_balanced();
            # here a different fixed point at the same width suffices.
            other = second_fixed_point(n, c, "", [])
            require(literal_step(other, c) == other and digit_sum(other) != H(n),
                    f"second fixed point on the ray width {n} fails")
            checked += 1
    return checked


# 5. Other bases -------------------------------------------------------------------------

def base_digits(x, n, b):
    out = []
    for _ in range(n):
        x, r = divmod(x, b)
        out.append(r)
    return out[::-1]


def base_value(digits, b):
    v = 0
    for d in digits:
        v = v * b + d
    return v


def base_map(b, n, c):
    """Gap-count dynamics of the base-b shifted map; returns successor and the word of each state."""
    m = n // 2
    modulus = b ** n
    repunit = (modulus - 1) // (b - 1)
    place = b ** (n - m)
    succ, word = {}, {}
    for asc in combinations_with_replacement(range(b), m):
        if asc[-1] == 0:
            continue
        z = [0] * b
        for d in asc:
            z[d] += 1
        total = base_value(asc[::-1], b) * place - base_value(asc, b) + c * repunit
        digits = base_digits(total % modulus, n, b)
        s = sorted(digits)
        out = [0] * b
        for i in range(m):
            out[s[n - 1 - i] - s[i]] += 1
        succ[tuple(z)] = tuple(out)
        word[tuple(z)] = (digits, total // modulus)
    return succ, word


def universal_attractor(b, n, c):
    succ, word = base_map(b, n, c)
    zero = tuple([0] * b)
    require(zero not in succ.values(), f"base {b} ({n},{c}): a start reaches a repdigit")
    fixed = [z for z, w in succ.items() if w == z]
    require(len(fixed) == 1, f"base {b} ({n},{c}): {len(fixed)} fixed points")
    root = fixed[0]
    reaches = {root: True}
    for z in succ:
        path = []
        while z not in reaches:
            path.append(z)
            z = succ[z]
            require(len(path) <= len(succ), "orbit longer than the state space")
        for p in path:
            reaches[p] = reaches[z]
    require(len(reaches) == len(succ), f"base {b} ({n},{c}): some state misses the root")
    digits, eps = word[root]
    return digits, eps, len(succ)


ALPHABET = "0123456789ABCDEF"
CROSS_BASE = [  # every listed universal pair of the base scan with n >= 5 and c >= 1, plus family members
    (3, 7, 1, "1020212"), (3, 8, 1, "10210212"), (3, 10, 1, "1021110212"),
    (4, 5, 1, "03022"), (4, 5, 2, "20133"), (4, 6, 2, "202133"), (4, 9, 1, "102203312"),
    (5, 5, 3, "20310"), (5, 6, 1, "031432"), (5, 8, 1, "04310322"), (5, 10, 1, "0432144322"),
    (5, 12, 1, "104221044212"), (5, 15, 1, "104422110442212"), (5, 19, 1, "1044332211044332212"),
    (5, 22, 1, "1044433221110443322212"), (6, 5, 3, "25304"), (7, 5, 5, "41520"),
    (7, 6, 5, "526406"), (8, 9, 5, "530654176"), (8, 17, 3, "33066654320777534"),
    (9, 6, 3, "184165"), (12, 5, 3, "09286"), (13, 6, 3, "185CA5"),
    (11, 26, 4, "4430AA8777664422110A887545"),
    # families 5a-5c of OPEN_PROBLEMS.md
    (2, 11, 1, "11110100000"), (2, 13, 1, "1111101000000"),
    (3, 11, 2, "22221200000"), (3, 12, 2, "222220100000"),
    (4, 21, 1, "103333221111033222212"), (4, 27, 1, "103333332211111103322222212")]
LISTED = 24


def cross_base(skip_large):
    rows = []
    for b, n, c, expected in CROSS_BASE:
        if skip_large and b ** (n // 2) > 10 ** 12:
            continue
        digits, eps, states = universal_attractor(b, n, c)
        attractor = "".join(ALPHABET[d] for d in digits)
        require(attractor == expected, f"base {b} ({n},{c}) attractor {attractor} != {expected}")
        require(eps == 1, f"base {b} ({n},{c}) attractor does not overflow")
        offset = sum(digits) - H(n, b)
        in_class = (c * n - 1) % (b - 1) == 0
        if not in_class:
            require(offset != 0, "balanced attractor outside the residue class")
        rows.append((b, n, c, attractor, states, offset, in_class))
    if not skip_large:
        listed = rows[:LISTED]
        outside = sum(not r[6] for r in listed)
        inside_balanced = sorted((b, n, c) for b, n, c, _, _, off, ok in listed if ok and off == 0)
        inside_other = sorted((b, n, c) for b, n, c, _, _, off, ok in listed if ok and off != 0)
        require((outside, inside_balanced, inside_other) == (21, [(3, 7, 1), (4, 5, 2)], [(7, 5, 5)]),
                f"cross-base summary changed: {outside}, {inside_balanced}, {inside_other}")
        require(all(not r[6] for r in rows[LISTED + 2:]), "base 3 or 4 family member inside the class")
        require(all(r[5] == -1 for r in rows[LISTED:LISTED + 2]), "base-2 family digit sums")
    return rows


# 6. The near miss at width 49 ------------------------------------------------------------

DELTA = (0, 1, -1, 1, 0, 0, 0, 1, 0, 0)


def near_miss(shift7):
    lines = [((1, 0, 1, 1, 1, 2, 1, 0, 1, 1), 18, 2), ((1, 0, 3, 1, 2, 4, 2, 0, 1, 2), 33, 4)]
    offsets = []
    for start, n0, length in lines:
        row = []
        for k in range(length):
            z = tuple(a + k * d for a, d in zip(start, DELTA))
            n = n0 + 4 * k
            word, eps = word_from_gaps(z, n, 7)
            require(literal_step(word, 7) == word and gaps_of(word) == z and eps == 1,
                    f"line point {z} at width {n} is not a fixed point")
            row.append((n, digit_sum(word) - H(n), word))
        nxt = tuple(a + length * d for a, d in zip(start, DELTA))
        require(min(nxt) < 0, "the line continues inside the orthant")
        offsets.append(row)
    require([(n, o) for n, o, _ in offsets[0]] == [(18, -1), (22, 0)], "first line offsets")
    require(offsets[0][1][2] == "7654332108776443220988", "the line does not end at the attractor")
    require([(n, o) for n, o, _ in offsets[1]] == [(33, -4), (37, -3), (41, -2), (45, -1)], "second line")
    require((33 + 4 * 4) % 9 == 4, "49 is not in the balanced residue class")
    # Archived census: offsets near zero beyond width 22.
    near = sorted((n, o) for n, o, _, _ in shift7 if n > 22 and abs(o) <= 5)
    require(near == [(24, 5), (33, -4), (33, 5), (37, -3), (41, -2), (45, -1)], f"near-balanced list {near}")
    require(min(o for n, o, _, _ in shift7 if n >= 46) == 14, "minimum offset beyond width 45")
    require(sorted(n for n, o, _, _ in shift7 if o == 0) == [13, 22], "zero offsets at shift 7")
    return offsets


# 7. Orbits of the four balanced starts ----------------------------------------------------

def balanced_starts(n):
    m = n // 2
    place = 10 ** (n - m)
    p = (10 ** m - 1) // 9 * (place - 1)
    s = 2 * p + (10 ** (m - 1) - 1) * (place + 1)
    return [2 * p, 8 * p, 9 * p, s]


def start_orbits(c=7, widths=range(20, 70)):
    longest_tail = longest_period = (0, 0)
    for n in widths:
        for x in balanced_starts(n):
            word = str(x).zfill(n)
            seen = {}
            while word not in seen:
                seen[word] = len(seen)
                word = literal_step(word, c)
            tail, period = seen[word], len(seen) - seen[word]
            longest_tail = max(longest_tail, (tail, n))
            longest_period = max(longest_period, (period, n))
    return longest_tail, longest_period


def main():
    quick = "--quick" in sys.argv
    nmax = 16 if quick else 22
    rec = exhaustive(nmax)
    print(f"1. widths 3-{nmax}: {sum(rec['count'].values())} fixed points over shifts 0-9 "
          f"({dict(sorted(rec['count'].items()))}); c>=3 all overflow; "
          f"{len(rec['nonoverflow'])} non-overflowing, all shifted 6174 words; "
          f"{len(rec['balanced'])} balanced, all with c*n = 1 mod 9", flush=True)
    rec2, shift7 = archived()
    print(f"2. archived: {sum(rec2['count'].values())} fixed points; same statements hold; "
          f"{len(rec2['balanced'])} balanced", flush=True)
    finite, rays = all_balanced()
    total = sum(len(v) for v in finite.values())
    print(f"3. all widths: {total} isolated balanced fixed points; rays (shift, odd, first width, step, "
          f"members checked to 400) {[r[:5] for r in rays]}, plus one member each at widths "
          f"{[r[6] for r in rays]}", flush=True)
    for c in range(1, 10):
        print(f"     shift {c}: widths {[len(w) for w in finite[c]]}")
    print(f"4. a second fixed point exists at {nonuniqueness(finite, rays)} balanced widths "
          "outside shifts 4 and 7", flush=True)
    rows = cross_base(quick)
    print("5. other bases (base, n, c, attractor, states, digit-sum offset, c*n = 1 mod (b-1)):")
    for row in rows:
        print("    ", row)
    offsets = near_miss(shift7)
    print(f"6. near miss: {[[(n, o) for n, o, _ in row] for row in offsets]}")
    tail, period = start_orbits()
    require(tail == (107, 61) and period == (110, 50), f"orbit statistics changed: {tail}, {period}")
    print(f"7. four balanced starts at shift 7, widths 20-69: longest tail {tail[0]} (n={tail[1]}), "
          f"longest period {period[0]} (n={period[1]})")
    print("PASS. Overflow lemma, residue c*n = 1 (mod 9), every balanced fixed point, "
          "cross-base residues and the width-49 near miss.")


if __name__ == "__main__":
    main()

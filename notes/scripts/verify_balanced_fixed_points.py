"""Exact, width-independent balanced fixed-point test for the two exceptional shifts."""
from functools import cache, reduce
from itertools import combinations_with_replacement
from math import comb, gcd
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_descending_runs import literal_step
from named_constant_shifts import states


def check(name, actual, expected):
    if actual != expected:
        raise ArithmeticError(f"{name}: {actual!r} != {expected!r}")


def staircases():
    for bits in range(2**9):
        lows = [0] * 10
        for d in reversed(range(9)):
            lows[d] = lows[d + 1] + ((bits >> d) & 1)
        yield tuple(lows)


STAIRS = tuple(staircases())


@cache
def restricted_stairs(support, odd):
    # Missing gaps impose no observed pair. A median can still distinguish
    # two extensions ending at different digits when the width is odd.
    return sorted({(tuple(stair[d] for d in support), stair[0] if odd else -1)
                   for stair in STAIRS})


def output_word(support, counts, c, odd):
    gaps = "".join(str(d) * k for d, k in reversed(list(zip(support, counts))))
    return literal_step(gaps + "0" * (len(gaps) + odd), c)


def histogram(support, counts, c, odd):
    word = output_word(support, counts, c, odd)
    return [word.count(str(d)) for d in range(10)]


def chambers(support, c, odd):
    # At an even middle the high coefficient 10 can have incoming carry -1.
    # One digit then leaves carry 0. The second leaves the stable carry +1.
    first = support[0]
    split = not odd and first >= c and first == 10 - c and support[-1] > c
    for repeated in range(1 + int(split)):
        base = [1] * len(support)
        base[0] += repeated
        free = list(range(1 if split and not repeated else 0, len(support)))
        h = histogram(support, base, c, odd)
        growth = []
        for j in free:
            bigger = base.copy()
            bigger[j] += 1
            h2 = histogram(support, bigger, c, odd)
            growth.append([v - u for u, v in zip(h, h2)])
        yield base, free, h, growth


def equations(support, lows, middle, chamber, balanced=True):
    base, free, h, growth = chamber
    pairs = [0] * 10
    if middle >= 0:
        pairs[middle] += 1
    for d, lo, b in zip(support, lows, base):
        pairs[lo] += b
        pairs[lo + d] += b
    rows = [[-a for a in line] for line in zip(*growth)] if free else [[] for _ in range(10)]
    for i, j in enumerate(free):
        rows[lows[j]][i] += 1
        rows[lows[j] + support[j]][i] += 1
    for r, actual, required in zip(rows, h, pairs):
        r.append(actual - required)
    if balanced:
        target = 9 * (sum(base) + int(middle >= 0))
        rows.append([2*lows[j] + support[j] - 9 for j in free]
                    + [target - sum(i*v for i, v in enumerate(pairs))])
    return rows


def impossible(row):
    # Variables are nonnegative integers; the last entry is the RHS.
    coeff, rhs = row[:-1], row[-1]
    if rhs > 0 and not any(a > 0 for a in coeff):
        return True
    if rhs < 0 and not any(a < 0 for a in coeff):
        return True
    divisor = reduce(gcd, coeff, 0)
    return bool(divisor and rhs % divisor)


def eliminate(row, pivot, col):
    g = gcd(row[col], pivot[col])
    u, v = pivot[col] // g, row[col] // g
    result = [u*a - v*b for a, b in zip(row, pivot)]
    scale = reduce(gcd, result, 0)
    return [a // scale for a in result] if scale > 1 else result


def unique_or_empty(rows):
    """Prove infeasibility or return the unique solution. Stop if neither follows."""
    size = len(rows[0]) - 1
    if any(impossible(row) for row in rows):
        return None
    pivots = []
    for col in range(size):
        rank = len(pivots)
        pivot = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if pivot is None:
            continue
        rows[rank], rows[pivot] = rows[pivot], rows[rank]
        for i in range(rank + 1, len(rows)):
            if rows[i][col]:
                rows[i] = eliminate(rows[i], rows[rank], col)
                if impossible(rows[i]):
                    return None
        pivots.append(col)
    for r in reversed(range(len(pivots))):
        col = pivots[r]
        for i in range(r):
            if rows[i][col]:
                rows[i] = eliminate(rows[i], rows[r], col)
                if impossible(rows[i]):
                    return None
    if len(pivots) != size:
        raise ArithmeticError(f"unresolved integer system: {rows}")
    return [rows[i][-1] // rows[i][i] for i in range(size)]


EXPECTED = {(7, 4): "3974085", (13, 7): "7642097543088",
            (22, 7): "7654332108776443220988", (4, 7): "6129"}


def classify(c, odd):
    charts, winners = 0, []
    for mask in range(2, 1 << 10):  # omit empty support and the repdigit support {0}
        support = tuple(d for d in range(10) if mask >> d & 1)
        for chamber in chambers(support, c, odd):
            base, free, _, _ = chamber
            for lows, middle in restricted_stairs(support, odd):
                charts += 1
                delta = unique_or_empty(equations(support, lows, middle, chamber))
                if delta is None:
                    continue
                # On each surviving staircase even the ten histogram equations
                # alone force these multiplicities, without the sum condition.
                check("isolated multiplicities",
                      unique_or_empty(equations(support, lows, middle, chamber, balanced=False)), delta)
                counts = base.copy()
                for j, x in zip(free, delta):
                    counts[j] += x
                word = output_word(support, counts, c, odd)
                check("literal fixed point", literal_step(word, c), word)
                check("literal digit sum", sum(map(int, word)), 9*((len(word)+1)//2))
                winners.append(word)
    return charts, winners


def fixed_points(n, c):
    """Direct fixed-width check from the gap word and its digit reversal."""
    m = n // 2
    B, M = 10**(n-m), 10**n
    shift = c*((M-1)//9)
    hits = []
    for ascending in combinations_with_replacement("0123456789", m):
        if ascending[-1] == "0":
            continue
        r = "".join(ascending)
        y = str((int(r[::-1])*B - int(r) + shift) % M).zfill(n)
        digits = sorted(y)
        if all(int(digits[-1-i])-int(digits[i]) == int(ascending[-1-i]) for i in range(m)):
            hits.append(y)
    return hits


def remaining_shifts():
    # Published two-fixed-point cutoffs. All even widths for c=1 are handled
    # by the explicit unbalanced fixed point given in the note.
    tails = {1:(0,19), 2:(20,21), 3:(28,23), 5:(10,11), 6:(12,13), 8:(22,19), 9:(10,5)}
    tested = 0
    words = 0
    for c, cut in tails.items():
        for n in range(5, max(cut)):
            if n >= cut[n%2] or c*n % 9 not in (0,1):
                continue
            fixed = fixed_points(n, c)
            balanced = [x for x in fixed if sum(map(int, x)) == 9*((n+1)//2)]
            if len(fixed) == 1 and balanced:
                raise ArithmeticError(f"additional unique balanced fixed point: {n=} {c=} {fixed=}")
            tested += 1
            words += comb(n//2+9, 9) - 1
    check("remaining widths after the residue test", tested, 21)
    check("distinct gap words in the remaining tests", words, 590777)
    for (n, c), y in EXPECTED.items():
        if n >= 5:
            check("static uniqueness at winning width", fixed_points(n, c), [y])


def verify_centers():
    # Only the positive sorted pairs are specified. The number of central
    # digits, the median digit, the parity and the width are all unknown.
    for (n, c), word in EXPECTED.items():
        if n < 5:
            continue
        digits = sorted(map(int, word))
        pairs = [(digits[i], digits[-1-i]) for i in range(n//2)]
        lows_by_gap = {b-a: a for a, b in pairs if a < b}
        support = tuple(sorted(lows_by_gap))
        lows = [lows_by_gap[d] for d in support]
        if not support[0] < c:
            raise ArithmeticError("the middle must have clear carry")
        chamber, = chambers(support, c, 0)
        hits = []
        for k in range(lows[0], lows[0] + support[0] + 1):
            rows = equations(support, lows, -1, chamber, balanced=False)
            for digit, row in enumerate(rows):
                row.insert(-1, int(digit == k) - int(digit == c))
            result = unique_or_empty(rows)
            if result is not None:
                counts = [x+1 for x in result[:-1]]
                hits.append((k, result[-1], counts))
        expected_counts = [sum(b-a == d for a, b in pairs) for d in support]
        target_center = n - 2*sum(expected_counts)
        check("center, length and positive gap counts", hits,
              [(digits[n//2], target_center, expected_counts)])


def verify_classical_examples():
    for repeats in range(1, 21):
        word = "5"*(repeats-1)+"4"+"9"*repeats+"4"*(repeats-1)+"5"
        check("unshifted (4,9) family", literal_step(word, 0), word)
    check("unshifted eleven-digit unique fixed point", fixed_points(11, 0), ["86431976532"])
    check("eleven-digit digit sum", sum(map(int, "86431976532")), 54)
    start = "88431976512"
    orbit = [start]
    while len(orbit) <= 5:
        nxt = literal_step(orbit[-1], 0)
        if nxt in orbit:
            break
        orbit.append(nxt)
    check("eleven-digit competing cycle", (len(orbit), nxt), (5, start))


def verify_returns(n, c, expected):
    modulus = 10**n
    shift = c*((modulus-1)//9)
    unshifted = states(n)[1:]
    outputs = [str((u+shift) % modulus).zfill(n) for u in unshifted]
    ids = {y:i for i, y in enumerate(outputs)}
    successor = [ids[literal_step(y, c)] for y in outputs]
    section = set()
    place = 10**(n - n//2)
    for i, (u, y) in enumerate(zip(unshifted, outputs)):
        gaps = str((u+place-1)//place).zfill(n//2)
        largest = int(gaps[0])
        if c == 7:
            count = sum(gaps.count(d) for d in "3456")
            if largest == 7:
                count += gaps.count("7")
            digit_sum = 7*n - 9*count - int(largest >= 3)
        elif c == 4 and n%2:
            count = gaps.count("4") + gaps.count("5") if largest > 4 else 0
            digit_sum = 4*n + 9*count - int(largest >= 6)
        else:
            raise ValueError("unsupported return formula")
        check("gap counts predict the output digit sum", digit_sum, sum(map(int, y)))
        if digit_sum == 9*((n+1)//2):
            section.add(i)
    outside = set(range(len(outputs))) - section
    first = 0
    while outside:
        remaining = {successor[i] for i in outside} - section
        if remaining == outside:
            raise ArithmeticError("an orbit avoids the balanced section")
        outside = remaining
        first += 1
    returns = {}
    longest = 0
    for i in section:
        j, delay = successor[i], 1
        while j not in section:
            j, delay = successor[j], delay+1
            if delay > first+1:
                raise ArithmeticError("return bound inconsistent with first entry")
        returns[i] = j
        longest = max(longest, delay)
    image = section
    sizes = [len(image)]
    while True:
        after = {returns[i] for i in image}
        if after == image:
            break
        image = after
        sizes.append(len(image))
    check("first entries, return times and iterated image sizes", (first, longest, sizes), expected)
    if n >= 5:
        root, = image
        check("terminal ordinary step", successor[root], root)
        check("terminal numeric value", outputs[root], EXPECTED[n,c])
    else:
        check("control ordinary two-cycle", (literal_step("0954", 7), literal_step("6858", 7)),
              ("6858", "0954"))


def main():
    chart_counts = {(4,0):107653, (4,1):152172, (7,0):107605, (7,1):152172}
    for (c, odd), expected_count in chart_counts.items():
        charts, winners = classify(c, odd)
        check("chart count", charts, expected_count)
        expected = [v for (n, shift), v in EXPECTED.items() if shift == c and n%2 == odd]
        check("surviving charts", sorted(winners), sorted(expected))
        print(f"shift {c}, parity {odd}: {charts:,} charts; {', '.join(winners) or 'no solutions'}", flush=True)
    remaining_shifts()
    verify_centers()
    verify_classical_examples()
    for n, c, first, longest, sizes in [
        (7,4,10,4,[52,15,9,6,4,3,2,1]), (13,7,14,13,[1070,81,26,12,10,9,8,7,6,5,4,3,2,1]),
        (22,7,17,17,[20874,352,50,23,13,8,5,3,2,1]), (4,7,4,4,[23,6,4,3])]:
        verify_returns(n, c, (first, longest, sizes))
    print("PASS. All-width balance, center lengths, fixed-point uniqueness and balanced first returns.")


if __name__ == "__main__":
    main()

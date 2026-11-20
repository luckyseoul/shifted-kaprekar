"""Check five-digit constant words and their minimum lengths by literal digit arithmetic."""

from collections import Counter


MODULUS = 100_000
REPUNIT = 11_111
SHIFTS = tuple(range(1, 10))


def subtraction(x):
    digits = []
    for _ in range(5):
        x, digit = divmod(x, 10)
        digits.append(digit)
    digits.sort()
    low = high = 0
    for a, b in zip(digits, reversed(digits)):
        low = 10 * low + a
        high = 10 * high + b
    return high - low


def check_equal(label, observed, expected):
    if observed != expected:
        raise ArithmeticError(f"{label}: got {observed}, expected {expected}")


def verify():
    k = [subtraction(x) for x in range(MODULUS)]
    starts = {x for x in range(MODULUS) if k[x]}
    check_equal("non-repdigit starts", len(starts), 99_990)

    def image(values, word):
        for c in word:
            values = {(k[x] + c * REPUNIT) % MODULUS for x in values}
        return values

    resets = [((1, 2, 1, 5, 3, 7, 4, 6), 51608),
              ((1, 4, 2, 5, 6, 3, 7, 8, 9), 83951)]
    for word, target in resets:
        check_equal(str(word), image(starts, word), {target})

    # All future choices of the middle shift are allowed at every round.
    current = starts
    sizes = [len(current)]
    for _ in range(5):
        current = set.union(*(image(current, (4, c, 6)) for c in (7, 8, 9)))
        sizes.append(len(current))
    check_equal("switching image sizes", sizes, [99990, 27, 10, 5, 2, 1])
    check_equal("switching endpoint", current, {39629})
    for c in (7, 8, 9):
        check_equal("switching fixed point", image({39629}, (4, c, 6)), {39629})

    # The last shift adds a fixed offset to K, injectively. Enumerate every
    # possible set of K values after each prefix to prove minimum word lengths.
    initial = frozenset(k[x] for x in starts)
    maps = {c: {u: k[(u + c * REPUNIT) % MODULUS] for u in initial} for c in range(10)}

    def next_set(values, c):
        edge = maps[c]
        return frozenset(edge[u] for u in values)

    for alphabet in (SHIFTS, range(10)):
        frontier = {initial}
        smallest = [len(initial)]
        for _ in range(7):
            frontier = {next_set(values, c) for values in frontier for c in alphabet}
            smallest.append(min(map(len, frontier)))
        check_equal("minimum subtraction-image sizes", smallest, [54, 19, 11, 6, 4, 2, 2, 1])
        singles = {next(iter(values)) for values in frontier if len(values) == 1}
        targets = {(u + c * REPUNIT) % MODULUS for u in singles for c in alphabet}
        check_equal("83951 reachable in eight shifts", 83951 in targets, False)
        if alphabet == SHIFTS:
            check_equal("seven-step singleton subtractions", singles, {74943, 84942})
            check_equal("eight-step targets", len(targets), 18)

    # Count every order with no repeated positive shift, including its rotations.
    hits = Counter()
    targets = Counter()

    def distinct_prefix(values, remaining):
        if len(values) == 1:
            length = 10 - len(remaining)  # prefix length + final shift
            u = next(iter(values))
            for c in remaining:
                hits[length] += 1
                targets[(u + c*REPUNIT) % MODULUS] += 1
        if len(remaining) > 1:
            for c in remaining:
                distinct_prefix(next_set(values, c), remaining - {c})

    distinct_prefix(initial, frozenset(SHIFTS))
    check_equal("one-pass words with distinct shifts", hits, {9: 33})
    check_equal("permutations yielding 83951", targets[83951], 1)
    print("PASS. Shortest five-digit reset: 8 shifts; 18 possible endpoints.")
    print("Minimum for 83951: 9 shifts. All-distinct reset words: 33.")
    print("Endpoint multiplicities:", [(f"{v:05d}", count) for v, count in sorted(targets.items())])
    print("Arbitrary switching of 476/486/496:", sizes, "-> 39629")


if __name__ == "__main__":
    verify()

"""Check the sharp spacing of shifted Kaprekar images and the five-digit trap."""

from itertools import combinations, combinations_with_replacement, pairwise
from math import comb


def check(label, observed, expected):
    if observed != expected:
        raise ArithmeticError(f"{label}: got {observed}, expected {expected}")


def subtraction(digits):
    low = "".join(sorted(digits))
    return int(low[::-1]) - int(low)


def circular_distance(first, second, modulus):
    offset = (first - second) % modulus
    return min(offset, modulus - offset)


def decode(width, output):
    """Return every (last shift, previous difference tuple as a string)."""
    modulus = 10**width
    half = width // 2
    place = 10**(width - half)
    repunit = (modulus - 1) // 9
    sources = []
    for shift in range(10):
        k = (output - shift * repunit) % modulus
        a = (k + place - 1) // place
        if a >= 10**half:
            continue
        digits = str(a).zfill(half)
        if any(left < right for left, right in pairwise(digits)):
            continue
        if place * a - int(digits[::-1]) == k:
            sources.append((shift, digits))
    return sources


def verify_spacing():
    tuple_count = 0
    decoder_count = 0
    for width in range(2, 25):
        half = width // 2
        modulus = 10**width
        repunit = (modulus - 1) // 9
        centers = []
        for ascending in combinations_with_replacement("0123456789", half):
            digits = "".join(reversed(ascending))
            k = subtraction(digits + "0" * (width - half))
            centers.append(9 * k % modulus)
            if 3 <= width <= 10:
                for shift in range(10):
                    output = (k + shift * repunit) % modulus
                    check(f"decode at width {width}, output {output}",
                          decode(width, output), [(shift, digits)])
                    decoder_count += 1
        centers.sort()
        check(f"tuple count at width {width}", len(centers), comb(half + 9, 9))
        tuple_count += len(centers)
        gaps = (right - left for left, right in pairwise(centers))
        smallest = min(min(gaps), modulus + centers[0] - centers[-1])
        unit = 10**(half - 1)
        expected = 11 * unit + 8 if width % 2 else unit + 4
        check(f"spacing at width {width}", smallest, expected)

        first = "1" * (half - 1) + "0"
        second = ("9" if width % 2 else "5") * half
        zeros = "0" * (width - half)
        gap = circular_distance(9 * subtraction(first + zeros),
                                9 * subtraction(second + zeros), modulus)
        check(f"sharpness witness at width {width}", gap, expected)
        if width % 2:
            p = 10**half
            fixed = p * (10 * p - 11)
            check(f"shift-9 loop at width {width}", subtraction(str(fixed)), fixed + 1)

    check("two-digit collision", decode(2, 20), [(1, "1"), (6, "6")])
    check("83951 predecessor", decode(5, 83951), [(9, "84")])
    print(f"Spacing PASS at widths 2–24 ({tuple_count:,} tuples).")
    print(f"Decoder PASS at widths 3–10 ({decoder_count:,} outputs).")


def reachable(edges, start):
    seen = {start}
    todo = [start]
    while todo:
        for successor in edges[todo.pop()]:
            if successor not in seen:
                seen.add(successor)
                todo.append(successor)
    return seen


def pair_distances(edges):
    """Layer by minimum length of a word merging two distinct subtractions."""
    pending = set(combinations(sorted(edges), 2))
    merged = set()
    counts = []
    while pending:
        layer = set()
        for first, second in pending:
            for a, b in zip(edges[first], edges[second]):
                if a == b or (min(a, b), max(a, b)) in merged:
                    layer.add((first, second))
                    break
        if not layer:
            raise ArithmeticError(f"{len(pending)} pairs cannot be merged")
        counts.append(len(layer))
        merged.update(layer)
        pending.difference_update(layer)
    return counts


def verify_trap():
    modulus = 100_000
    shifts = range(1, 10)
    offsets = [shift * 11_111 for shift in shifts]
    lookup = [subtraction(f"{value:05d}") for value in range(modulus)]
    check("non-repdigit starts", sum(k != 0 for k in lookup), 99_990)
    states = set(lookup) - {0}
    check("initial subtractions", len(states), 54)
    edges = {u: tuple(lookup[(u + offset) % modulus] for offset in offsets)
             for u in states}
    if any(0 in row for row in edges.values()):
        raise ArithmeticError("non-repdigit domain is not closed")

    reaches = {u: reachable(edges, u) for u in states}
    core = set.intersection(*reaches.values())
    check("common reachable subtractions", len(core), 28)
    for u in core:
        check(f"forward closure of {u}", reaches[u], core)
    second_digits = {3: (2, 2), 5: (2, 4), 6: (1, 5),
                     7: (1, 6), 8: (2, 7), 9: (2, 8)}
    table = {subtraction(f"{a}{b}000") for a, (low, high) in second_digits.items()
             for b in range(low, high + 1)}
    check("paired-difference table", table, core)

    numbers = {(u + offset) % modulus for u in core for offset in offsets}
    check("numeric trap size", len(numbers), 252)
    check("subtractions in the numeric trap", {lookup[x] for x in numbers}, core)
    # Rebuild the graph on ordinary five-digit numbers and repeat the intersection.
    images = {(u + offset) % modulus for u in states for offset in offsets}
    check("numeric graph after one step", len(images), 486)
    numeric_edges = {x: tuple((lookup[x] + offset) % modulus for offset in offsets)
                     for x in images}
    direct = set.intersection(*(reachable(numeric_edges, x) for x in images))
    check("common reachable numbers", direct, numbers)
    layers = pair_distances(edges)
    check("mergeable unordered pairs", sum(layers), comb(54, 2))

    # A letter belongs to a cycle through u iff its successor can reach u.
    external_cycle_edges = {(u, shift, v) for u in states - core
                            for shift, v in zip(shifts, edges[u]) if u in reaches[v]}
    check("cycle edges outside the trap", external_cycle_edges, {(98_901, 9, 98_901)})
    check("numeric loop", (98_901 + 99_999) % modulus, 98_900)
    check("subtraction on the loop", lookup[98_900], 98_901)
    print(f"Five-digit trap PASS: 28 subtractions, {len(numbers)} numeric targets.")
    print(f"All {sum(layers):,} pairs merge; counts by shortest length: {layers}.")
    print("The only cycle outside the trap is 98900 under shift 9.")


if __name__ == "__main__":
    verify_spacing()
    verify_trap()

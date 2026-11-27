"""Verify the digit-sum and ascent results by direct integer arithmetic."""

import gzip
import json
from itertools import combinations_with_replacement, pairwise
from pathlib import Path


DIGITS = "0123456789abcdef"


def padded(value, base, width):
    if base == 10:
        return str(value).zfill(width)
    digits = ["0"] * width
    for i in reversed(range(width)):
        value, d = divmod(value, base)
        digits[i] = DIGITS[d]
    return "".join(digits)


def literal_step(word, shift):
    ascending = "".join(sorted(word))
    modulus = 10**len(word)
    k = int(ascending[::-1]) - int(ascending)
    repunit = (modulus - 1) // 9
    return str((k + shift * repunit) % modulus).zfill(len(word))


def runs(word):
    starts = [0] + [i for i in range(1, len(word)) if word[i] > word[i - 1]]
    return "/".join(word[i:j] for i, j in pairwise(starts + [len(word)]))


def examples():
    fixed = [(0, "4/95"), (0, "61/74"), (4, "3/9740/85"),
             (7, "76420/975430/88"), (7, "765433210/8776443220/988"),
             (0, "631/764"), (0, "54/994/5")]
    for shift, blocks in fixed:
        word = blocks.replace("/", "")
        if literal_step(word, shift) != word or runs(word) != blocks:
            raise ArithmeticError(f"fixed-point check failed for {word}, shift {shift}")
    if (literal_step("6129", 7), literal_step("0954", 7), literal_step("6858", 7)) != (
            "6129", "6858", "0954"):
        raise ArithmeticError("four-digit counterexample failed")
    for word, shift, blocks in [("1100", 0, "10/8/9"), ("66000", 4, "10/3/7/8")]:
        if runs(literal_step(word, shift)) != blocks:
            raise ArithmeticError(f"sharpness check failed for {word}, shift {shift}")


def verify_width(base, width, shifts):
    half = width // 2
    modulus = base**width
    repunit = (modulus - 1) // (base - 1)
    zeros = "0" * (width - half)
    checked = 0
    for gaps in combinations_with_replacement(DIGITS[:base], half):
        # These digits followed by zeros realize exactly this tuple of paired gaps.
        high = "".join(reversed(gaps)) + zeros
        k = int(high, base) - int(high[::-1], base)
        largest = DIGITS.index(gaps[-1])
        tied = half >= 2 and gaps[-2] == gaps[-1]
        if largest:
            digit_sum = sum(DIGITS.index(d) for d in padded(k, base, width))
            expected = (base - 1) * ((width + 1) // 2 + gaps.count("0"))
            if digit_sum != expected:
                raise ArithmeticError(f"unshifted digit sum failed at {base=} {high=}")
        for shift in shifts:
            overflow, value = divmod(k + shift * repunit, modulus)
            word = padded(value, base, width)
            borrow = largest > shift
            if tied and borrow:
                if DIGITS.index(word[-1]) != DIGITS.index(word[-2]) + 1:
                    raise ArithmeticError(f"units check failed at {base=} {high=} {shift=} {word=}")
                word_to_check = word[:-1]
            else:
                word_to_check = word
            ascents = sum(a < b for a, b in pairwise(word_to_check))
            if ascents > borrow + overflow:
                raise ArithmeticError(f"ascent bound failed at {base=} {high=} {shift=} {word=}")
            checked += 1
    return checked


def census():
    data = Path(__file__).resolve().parents[1] / "data"
    states = []
    for name, opener in [("attractors_c1-9_n5-37.jsonl.gz", gzip.open),
                         ("attractors_c7_n38-47.jsonl", open)]:
        with opener(data / name, "rt", encoding="utf-8") as file:
            for line in file:
                row = json.loads(line)
                if row["c"] in (4, 7) and row["len"] == 1:
                    states.append((row["n"], row["c"], row["members"][0]))
    with (data / "shift7_fixed_states_n48-181.txt").open() as file:
        for line in file:
            if line.strip() and not line.startswith("#"):
                n, regime, *z = line.split()
                states.append((int(n), 7, list(map(int, z))))

    found = {4: set(), 7: set()}
    hits = set()
    for n, c, z in states:
        if len(z) != 10 or min(z) < 0 or sum(z) != n // 2:
            raise ArithmeticError(f"invalid gap multiplicities: {n=} {c=} {z=}")
        gaps = "".join(str(i) * z[i] for i in reversed(range(10)))
        word = literal_step(gaps + "0" * (n - len(gaps)), c)
        if literal_step(word, c) != word or word in found[c]:
            raise ArithmeticError(f"invalid or duplicate census point: {word=} {c=}")
        found[c].add(word)
        if sum(map(int, word)) == 9 * ((n + 1) // 2):
            hits.add((c, word))
    expected = {(4, "3974085"), (7, "7642097543088"), (7, "7654332108776443220988")}
    if hits != expected or (len(found[4]), len(found[7])) != (46, 253):
        raise ArithmeticError(f"unexpected fixed-point census: {hits=}")
    print("Digit sums PASS. Shift 4: 1 of 46 at widths 5–37. Shift 7: 2 of 253 at widths 5–181.")


if __name__ == "__main__":
    examples()
    census()
    decimal = sum(verify_width(10, n, range(10)) for n in range(2, 17))
    decimal += verify_width(10, 22, (7,))
    others = sum(verify_width(b, n, range(b))
                 for b in range(2, 13) if b != 10 for n in range(2, 8))
    print(f"PASS. {decimal:,} decimal cases and {others:,} cases in other bases.")
    print("All five attractors, two six-digit controls and both sharpness examples agree.")

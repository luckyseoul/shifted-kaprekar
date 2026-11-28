"""Construct balanced starts for the shifted Kaprekar map and verify the period-two family."""
import argparse
import csv
from itertools import combinations_with_replacement, product
from math import comb
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_descending_runs import literal_step

DATA = HERE.parent / "data"
A = (0, 1, 3, 2, 2, 1, 1, 1, 2, 1)
B = (2, 0, 3, 0, 1, 2, 2, 1, 1, 2)
P = (1, 0, 0, 0, 2, 0, 0, 2, 0, 0)
Q = (0, 1, 0, 0, 0, 1, 0, 1, 0, 0)
R = (0, 0, 0, 0, 1, 0, 0, 1, 0, 0)
A_PAIRS = "5554332210"
B_PAIRS = "5544332210"
# (parity, u) -> cycle phase and lower endpoints for its balanced realization
LIFTS = {
    (0, 0): (A, "4443222100"), (0, 1): (B, "6543221000"),
    (0, 2): (A, "5543321000"), (1, 0): (A, "4443322100"),
    (1, 1): (A, "5544321000"), (1, 2): (A, "6543321000"),
}


def require(test, message):
    if not test:
        raise ArithmeticError(message)


def combine(base, u, v, e):
    return tuple(a + u*p + v*q + e*r for a, p, q, r in zip(base, P, Q, R))


def endpoints(code):
    low = tuple(map(int, code))
    require(len(low) == 10 and low[-1] == 0 and
            all(i-j in (0, 1) for i, j in zip(low, low[1:])), "pairs are not nested")
    return low


def paired_counts(counts, low, middle):
    """Digit counts from nested pairs and a possible unpaired middle digit."""
    h = [0]*10
    for d, amount in enumerate(counts):
        h[low[d]] += amount
        h[low[d]+d] += amount
    h[low[0]] += middle
    return tuple(h)


def sum_excess(z, low, e):
    return sum((2*low[d] + d - 9)*count for d, count in enumerate(z)) + e*(low[0]-9)


def parameters(n):
    # One u in 0,1,2 has the required residue modulo 3.
    for u in range(3):
        v, remainder = divmod(n-28-5*(n % 2)-10*u, 6)
        if remainder == 0 and v >= 0:
            return u, v
    return None


def family_witness(n):
    e = n % 2
    u, v = parameters(n)
    base, code = LIFTS[e, u]
    h = paired_counts(combine(base, u, v, e), endpoints(code), e)
    return "".join(str(d)*k for d, k in enumerate(h)), 1, 2


def symbolic_histogram(counts, e):
    """Each multiplicity is (constant, coefficient of X, coefficient of Y), X,Y >= 0."""
    h = [[0]*3 for _ in range(10)]
    carry = 0

    def emit(coefficient, amount):
        nonlocal carry
        const, x, y = amount
        require(min(amount) >= 0, "negative affine multiplicity")
        while const or x or y:
            new_carry, digit = divmod(coefficient+carry, 10)
            if new_carry == carry:
                h[digit][0] += const
                h[digit][1] += x
                h[digit][2] += y
                return
            # This exceptional column must exist everywhere on the parameter cell.
            require(const > 0, "a conditional carry requires a further parameter split")
            h[digit][0] += 1
            const -= 1
            carry = new_carry

    for d in reversed(range(10)):
        emit(7-d, counts[d])
    emit(7, (e, 0, 0))
    for d in range(10):
        emit(7+d, counts[d])
    return tuple(map(tuple, h))


def verify_identities():
    for e, u0, v0 in product(range(2), range(3), range(3)):
        # Each axis is {0}, {1}, or 2 + a free nonnegative integer.
        def coefficients(base):
            at_corner = combine(base, u0, v0, e)
            return tuple((a, p if u0 == 2 else 0, q if v0 == 2 else 0)
                         for a, p, q in zip(at_corner, P, Q))

        for source, target, code in ((A, B, B_PAIRS), (B, A, A_PAIRS)):
            target_coeffs = coefficients(target)
            low = endpoints(code)
            required = [paired_counts(term, low, e if j == 0 else 0)
                        for j, term in enumerate(zip(*target_coeffs))]
            emitted = symbolic_histogram(coefficients(source), e)
            require(emitted == tuple(zip(*required)), f"affine carry identity failed at {(e, u0, v0)}")
            digit_sum = tuple(sum(d*k for d, k in enumerate(term)) for term in zip(*emitted))
            excess0 = 15 if source == A else 24
            minimum = 9*(14 + 5*u0 + 3*v0 + 3*e)
            expected = (minimum + excess0 + 7*u0 + 6*v0 - e,
                        52 if u0 == 2 else 0, 33 if v0 == 2 else 0)
            require(digit_sum == expected, "cycle digit-sum identity failed")
    require(A[9] != B[9], "the phases coincide")
    for (e, u), (base, code) in LIFTS.items():
        low = endpoints(code)
        require(sum_excess(combine(base, u, 0, e), low, e) == 0 and
                sum_excess(Q, low, 0) == 0, "a lifting identity failed")
    # Increasing n by six preserves u and adds one to v.
    require(all(parameters(n) is not None for n in range(48, 54)), "tail residues missing")
    require([n for n in range(30, 48) if parameters(n) is None] ==
            [30, 31, 32, 35, 36, 37, 41, 42, 47], "unexpected finite gaps")


def column_step(word, c):
    """Direct decimal columns, including at widths beyond integer-to-string limits."""
    digits = sorted(map(int, word))
    carry = 0
    written = []
    for lo, high in zip(digits, reversed(digits)):
        carry, d = divmod(c + lo - high + carry, 10)
        written.append(str(d))
    return "".join(reversed(written))


def read_cases():
    cases = {}
    with (DATA / "balanced-cycle-entry.csv").open() as f:
        for row in csv.DictReader(f):
            key = int(row["n"]), int(row["c"])
            require(key not in cases, f"duplicate certificate {key}")
            cases[key] = row["balanced_start"], int(row["entry_within"]), int(row["period"])
    return cases


def verify_word(n, c, certificate, step):
    word, bound, period = certificate
    require(len(word) == n and word.isascii() and word.isdecimal() and len(set(word)) > 1
            and sum(map(int, word)) == 9*((n+1)//2), f"bad balanced start at {(n,c)}")
    require(bound in (1, 2) and period > 1, "invalid entry bound or period")
    entry = word
    for _ in range(bound):
        entry = step(entry, c)
    state = entry
    for i in range(1, period+1):
        state = step(state, c)
        require((state == entry) == (i == period), f"incorrect exact period at {(n,c)}")
    return entry


def select(n, c, cases):
    if c == 7 and parameters(n) is not None:
        return family_witness(n)
    return cases.get((n, c))


def possible_images(n, c):
    """Every non-repdigit paired gap word, realized with its low half all zero."""
    m = n//2
    modulus = 10**n
    place = 10**(n-m)
    offset = c*((modulus-1)//9)
    for ascending in combinations_with_replacement("0123456789", m):
        if ascending[-1] != "0":
            k = place*int("".join(reversed(ascending))) - int("".join(ascending))
            yield str((k+offset) % modulus).zfill(n)


def sharp_shift7_threshold():
    count = 0
    for word in possible_images(29, 7):
        successor = literal_step(word, 7)
        require(successor == word or literal_step(successor, 7) != word, "width 29 has a two-cycle")
        count += 1
    require(count == comb(23, 9)-1 == 817189, "incomplete width-29 test")
    return count


def all_cycles(n, c):
    done = set()
    cycles = []
    count = 0
    for image in possible_images(n, c):
        count += 1
        word = image
        path = {}
        while word not in done and word not in path:
            path[word] = len(path)
            word = literal_step(word, c)
        if word in path:
            cycles.append(tuple(path)[path[word]:])
        done.update(path)
    require(count == comb(n//2+9, 9)-1, "incomplete cycle census")
    return cycles


def gap_counts(word):
    digits = sorted(map(int, word))
    z = [0]*10
    for i in range(len(word)//2):
        z[digits[~i]-digits[i]] += 1
    return z


def verify_two_step_exceptions():
    # After removing the shift, ceil(K / 10**(n-n//2)) recovers the input gap word.
    # Thus every predecessor of a cycle member shares gaps with its cyclic predecessor.
    for n, c in ((24, 4), (8, 8)):
        competing = [word for cycle in all_cycles(n, c) if len(cycle) > 1 for word in cycle]
        require(competing, "a competing cycle is missing")
        for word in competing:
            z = gap_counts(word)
            for moves in product(range(2), repeat=9):
                low = [0]*10
                for d in reversed(range(9)):
                    low[d] = low[d+1]+moves[d]
                require(sum_excess(z, low, n % 2) != 0,
                        f"a balanced start enters a competing cycle within one step at {(n,c)}")


def verify_four_start_control():
    from verify_balance_obstruction import balanced_starts, Orbits

    starts = balanced_starts(30)
    dynamics = Orbits(7)
    for i in (1, 7, 8, 9):  # 2P, 8P, 9P and S in the ten-start dictionary
        require(dynamics.first_repeat(starts[i])[1] == 29, "width-30 four-start control failed")


def audit(cases):
    verify_identities()
    for (n, c), witness in cases.items():
        verify_word(n, c, witness, literal_step)
    for n in [*range(5, 55), 93, 100, 1000, 1001]:
        witness = select(n, 7, cases)
        if n in (13, 22):
            require(witness is None, "unexpected positive-case counterexample")
            continue
        require(witness is not None and witness[1] == 1 and (n < 30 or witness[2] == 2),
                f"missing shift-7 certificate at {n}")
        verify_word(n, 7, witness, literal_step)
    counts = {1: 0, 2: 0}
    unbalanced = set()
    with (DATA / "balance-obstructions.csv").open() as f:
        for row in csv.DictReader(f):
            n, c = int(row["n"]), int(row["c"])
            if sum(map(int, row["fixed_point"])) == 9*((n+1)//2):
                continue
            require((n,c) not in unbalanced, "duplicate unbalanced root")
            unbalanced.add((n,c))
            witness = select(n, c, cases)
            require(witness is not None, f"missing witness for {(n,c)}")
            counts[witness[1]] += 1
            verify_word(n, c, witness, literal_step)
    require(counts == {1: 100, 2: 2}, "unexpected entry bounds in the singleton census")
    require({key for key in unbalanced if select(*key, cases)[1] == 2} == {(24,4), (8,8)},
            "unexpected two-step exceptions")
    verify_two_step_exceptions()
    verify_four_start_control()
    images = sharp_shift7_threshold()
    print("PASS. Shift 7 has a balanced start entering a two-cycle at every n >= 30.")
    print(f"Width 29 has no two-cycle among {images:,} non-repdigit gap states.")
    print(f"Singleton census: {counts[1]} unbalanced roots have one-step escape witnesses; "
          f"the other {counts[2]} require two steps, at (24,4) and (8,8).")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--width", type=int, help="print a balanced start and its cycle")
    parser.add_argument("--shift", type=int, default=7, help="shift for a requested width (default 7)")
    args = parser.parse_args()
    cases = read_cases()
    if args.width is None:
        audit(cases)
        return
    n, c = args.width, args.shift
    if n < 5 or not 1 <= c <= 9:
        parser.error("use width >= 5 and shift 1 through 9")
    witness = select(n, c, cases)
    if witness is None:
        parser.exit(1, f"No competing-cycle certificate in this collection for {(n,c)}.\n")
    word, bound, p = witness
    entry = verify_word(n, c, witness, column_step)
    print(f"width {n}, shift {c}, digit sum {9*((n+1)//2)}, entry within {bound}, period {p}")
    print(f"start  {word}")
    for i in range(p):
        print(f"cycle {i+1:2}  {entry}")
        entry = column_step(entry, c)


if __name__ == "__main__":
    main()

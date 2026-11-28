"""Prove the width-uniform six-step merger of two balanced starts at shift 7."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_balanced_fixed_points import STAIRS
from verify_balance_obstruction import balanced_starts, require
from verify_balanced_cycle_entry import paired_counts
from verify_descending_runs import literal_step


def column_histogram(base, increments, shift, parity):
    """Coefficients for independent nonnegative parameters in the gap counts."""
    constant = [0]*10
    slopes = [[0]*10 for _ in increments]
    carry = 0

    def run(coefficient, length, growth):
        nonlocal carry
        require(length >= 0 and all(v >= 0 for v in growth), "negative gap multiplicity")
        while length or any(growth):
            next_carry, digit = divmod(coefficient+carry, 10)
            if next_carry == carry:
                constant[digit] += length
                for row, amount in zip(slopes,growth):
                    row[digit] += amount
                return
            require(length >= 1, "carry depends on the parameter at this boundary")
            constant[digit] += 1
            length -= 1
            carry = next_carry

    for d in reversed(range(10)):
        run(shift-d,base[d],[inc[d] for inc in increments])
    run(shift,parity,[0]*len(increments))
    for d in range(10):
        run(shift+d,base[d],[inc[d] for inc in increments])
    return tuple(constant), tuple(map(tuple,slopes))


def gaps(h):
    digits = [d for d, k in enumerate(h) for _ in range(k)]
    z = [0]*10
    for i in range(len(digits)//2):
        z[digits[~i]-digits[i]] += 1
    return tuple(z)


def next_gap_ray(ray, shift, parity):
    base, growth = ray
    h, (dh,) = column_histogram(base, [growth], shift, parity)
    base = gaps(h)
    plus = gaps([a+b for a, b in zip(h, dh)])
    growth = tuple(b-a for a, b in zip(base, plus))
    require(min(growth) >= 0, "negative growth on the proposed route")
    # One nested choice of endpoints must give both coefficients. This extends
    # the candidate computed at t = 0 and 1 to a proof for every t >= 0.
    require(any(paired_counts(base, low, parity) == h and
                paired_counts(growth, low, 0) == dh for low in STAIRS),
            "the sorted-pair identity requires a parameter split")
    return base, growth


def probe_gap_ray(probe, parity, m0):
    """Paired gaps of the ordinary subtraction used as the shifted starting word."""
    require(probe in (2, 8, 9, "S") and m0 >= 4, "unsupported starting ray")
    d = 2 if probe == "S" else probe
    base = [0]*10
    growth = [0]*10
    base[d], growth[d] = m0, 1
    if probe == "S":
        base[2] -= 2
        base[1] = base[3] = 1
    return next_gap_ray((base, growth), 0, parity)


def main():
    rays = []
    for probe in (2, "S"):
        ray = probe_gap_ray(probe, 1, 24)
        for _ in range(4):
            ray = next_gap_ray(ray, 7, 1)
        rays.append(ray)
    growth = (0, 1, 0, 0, 0, 0, 0, 0, 0, 0)
    require(rays == [((6, 1, 4, 2, 3, 2, 2, 2, 0, 2), growth),
                     ((6, 0, 5, 3, 0, 5, 1, 1, 1, 2), growth)], "fourth-step gaps changed")
    require(column_histogram(rays[0][0], [growth], 7, 1) == column_histogram(rays[1][0], [growth], 7, 1),
            "fifth-step histograms differ")

    for n in (47, 49, 51, 101, 171, 1001):
        starts = balanced_starts(n)
        x, y = starts[1], starts[9]
        for step in range(1, 7):
            x, y = literal_step(x, 7), literal_step(y, 7)
            require((x == y) == (n >= 49 and step == 6), f"literal merger at {n}, {step}")
            if n >= 49 and step == 5:
                require(sorted(x) == sorted(y), "literal fifth-step permutations differ")
    starts = balanced_starts(49)
    x = starts[1]
    visited = {}
    while x not in visited:
        visited[x] = len(visited)
        x = literal_step(x, 7)
    require((visited[x], len(visited)-visited[x]) == (21, 51), "width-49 orbit changed")
    print("PASS. At shift 7, 2P and S first coincide on step six at every odd width >= 49.")
    print("At width 47 they differ after six steps. At width 49 the cycle begins at step 21 and has period 51.")


if __name__ == "__main__":
    main()

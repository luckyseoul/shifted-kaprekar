"""Reproduce the sharp even and odd cutoffs for two shift-4 fixed points (§9).

Run from any directory with python3 -I. The pairing identities cover both
parameters. An independent symbolic transition checks the twelve rays used
for the cutoffs. The complete fixed-point solver enumerates the small widths.
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1] / "independent-checks")]
from fixed_point_solver import all_fixed, boundary, hist_A, mirror
from indep_core import F, Q, check_edge, distinct_from, realize


def rigid_state(a, k, e):
    h = 2 * a - 1 + e
    return (a, k, 1, h, 1, k + h, 0, k, h, 1)


def transfer_state(a, k, e):
    h = 2 * a + e
    return (a, k, 0, 0, h, k, 0, k + h - 1, 1, 0)


RIGID_PAIRS = ((0, 9), (1, 9), (2, 9), (3, 8), (4, 8), (4, 7),
               (4, 6), (5, 6), (5, 5))
TRANSFER_PAIRS = ((1, 9), (2, 9), (3, 8), (4, 8), (5, 6), (6, 6))


def certify_pairing(family, e, corner, pairs, middle, boundaries):
    """Check the two affine histogram coefficients and the value at the corner.

    The domain here is a >= corner[0], k >= corner[1]. Each state coordinate
    is explicitly affine. Nonnegative slopes keep positive boundary counts
    positive. A count zero at all three points vanishes identically.
    """
    low, high = zip(*pairs)
    assert tuple(sorted(low)) == low and tuple(sorted(high, reverse=True)) == high
    assert low[-1] <= middle <= high[-1]

    a, k = corner
    base = family(a, k, e)
    assert min(base) >= 0
    for u, v in ((a, k), (a + 1, k), (a, k + 1)):
        state = family(u, v, e)
        assert all(x >= y for x, y in zip(state, base))
        vmax, vmin, vf, vg = boundary(state, 4)
        assert vmax > 4 > vmin and (vmax, vf, vg) == boundaries

        digits = [0] * 10
        differences = [0] * 10
        for lo, hi in pairs:
            count = state[hi - lo]
            digits[lo] += count
            digits[hi] += count
            differences[hi - lo] += count
        digits[middle] += e
        assert digits == hist_A(mirror(state), e, 4, vmax, vf, vg)
        assert tuple(differences) == state


# For each base width, increment k in both states to increase the width by 6.
ROWS = (
    (32, (rigid_state, 1, 3), (transfer_state, 2, 2)),
    (34, (rigid_state, 2, 1), (transfer_state, 1, 4)),
    (36, (transfer_state, 0, 6), (transfer_state, 3, 1)),
    (45, (rigid_state, 1, 4), (transfer_state, 1, 5)),
    (47, (rigid_state, 2, 2), (transfer_state, 0, 7)),
    (55, (rigid_state, 3, 1), (transfer_state, 2, 5)),
)


def certified_ray(width, spec):
    family, a, k = spec
    e = width % 2
    start = family(a, k, e)
    following = family(a, k + 1, e)
    ray = tuple((v - u, u) for u, v in zip(start, following))
    assert 2 * sum(start) + e == width
    assert 2 * sum(slope for slope, _ in ray) == 6
    check_edge(ray, ray, 4, e, 0, (width, family.__name__))
    return ray


def fixed_number(state, width):
    assert len(state) == 10 and min(state) >= 0 and sum(state) == width // 2
    assert sum(state[1:]) > 0
    number = F(realize(state, width % 2), 4)
    assert Q(number) == state and F(number, 4) == number
    return number


def verify():
    if not __debug__:
        raise SystemExit("Run without -O. The symbolic checker uses assertions.")

    for e in (0, 1):
        certify_pairing(rigid_state, e, (1, 1), RIGID_PAIRS, 5, (9, 3, 7))
        # At even width the transfer domain omits just (a, k) = (0, 1).
        transfer_corners = [(0, 1)] if e else [(0, 2), (1, 1)]
        for corner in transfer_corners:
            certify_pairing(transfer_state, e, corner, TRANSFER_PAIRS, 6, (8, 1, 7))

    # Verify the progression in each residue and identify all uncovered widths
    # at or above the claimed cutoffs, up to the largest base width.
    starts = {width % 6: width for width, _, _ in ROWS}
    assert set(starts) == set(range(6))
    for width, left, right in ROWS:
        left_ray = certified_ray(width, left)
        right_ray = certified_ray(width, right)
        assert distinct_from(left_ray, right_ray, 0)
    gaps = [n for n in range(32, max(starts.values()) + 1)
            if n >= (45 if n % 2 else 32) and n < starts[n % 6]]
    assert gaps == [49]
    extra = (2, 2, 2, 4, 2, 4, 2, 0, 4, 2)
    assert fixed_number(extra, 49) != fixed_number(transfer_state(2, 4, 1), 49)

    counts = {n: len(all_fixed(n, 4)) for n in range(5, 44)}
    zero = [n for n, count in counts.items() if count == 0]
    one = [n for n, count in counts.items() if count == 1]
    assert zero == [5, 6, 8, 9, 10, 14, 15, 25]
    assert one == [7, 12, 16, 19, 20, 21, 22, 24, 30, 31, 43]
    assert counts[30] == counts[43] == 1
    fixed_number((0, 5, 0, 0, 0, 5, 0, 4, 1, 0), 30)
    fixed_number((2, 3, 0, 0, 5, 3, 0, 7, 1, 0), 43)
    print("Sharp two-fixed-point cutoffs for shift 4: even 32, odd 45")
    print("No non-repdigit fixed point:", zero)
    print("Exactly one non-repdigit fixed point:", one)
    print("RESULT: PASS")


if __name__ == "__main__":
    verify()

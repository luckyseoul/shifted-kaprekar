"""Width-uniform transition on counts of the ten paired-difference digits.

The affine evaluator proves a branch itinerary valid for every integer t above
an explicitly computed threshold. It performs no floating-point arithmetic.
"""
from dataclasses import dataclass


def transition(z, c, parity):
    """Exact integer map on difference multiplicities; sum(z)=floor(n/2)."""
    h = [0] * 10
    carry = 0
    for sign, order in [(-1, range(9, -1, -1)), (1, range(10))]:
        if sign == 1 and parity:
            value = c + carry
            h[value % 10] += 1
            carry = value // 10
        for digit in order:
            count = z[digit]
            if not count:
                continue
            while count:
                value = c + sign * digit + carry
                h[value % 10] += 1
                count -= 1
                following_carry = value // 10
                if following_carry == carry:
                    h[value % 10] += count
                    break
                carry = following_carry
    assert sum(h) == 2 * sum(z) + parity
    result = [0] * 10
    low, high = 0, 9
    while low < high:
        if not h[low]:
            low += 1
        elif not h[high]:
            high -= 1
        else:
            count = min(h[low], h[high])
            result[high-low] += count
            h[low] -= count
            h[high] -= count
    result[0] += h[low] // 2
    assert sum(result) == sum(z)
    return tuple(result)


@dataclass(frozen=True, order=True)
class Affine:
    """The integer a*t+b."""
    a: int = 0
    b: int = 0

    def __add__(self, other):
        if isinstance(other, int): other = Affine(0, other)
        return Affine(self.a + other.a, self.b + other.b)

    __radd__ = __add__

    def __sub__(self, other):
        if isinstance(other, int): other = Affine(0, other)
        return Affine(self.a - other.a, self.b - other.b)

    def value(self, t):
        return self.a * t + self.b


ZERO = Affine()


def positivity_threshold(x):
    """Smallest nonnegative T with x(t)>0 for every integer t>=T."""
    if x.a == 0:
        if x.b > 0: return 0
        raise ValueError(('not eventually positive', x))
    if x.a < 0: raise ValueError(('negative slope', x))
    return max(0, (1 - x.b + x.a - 1) // x.a)


def nonnegative_threshold(x):
    if x.a == 0:
        if x.b >= 0: return 0
        raise ValueError(('not eventually nonnegative', x))
    if x.a < 0: raise ValueError(('negative slope', x))
    return max(0, (-x.b + x.a - 1) // x.a)


def symbolic_transition(z, c, parity):
    """Return affine image and a uniform integer validity threshold."""
    threshold = 0
    h = [ZERO] * 10
    carry = 0
    for sign, order in [(-1, range(9, -1, -1)), (1, range(10))]:
        if sign == 1 and parity:
            value = c + carry
            h[value % 10] += 1
            carry = value // 10
        for digit in order:
            count = z[digit]
            if count == ZERO:
                continue
            while count != ZERO:
                threshold = max(threshold, positivity_threshold(count))
                value = c + sign * digit + carry
                h[value % 10] += 1
                count -= 1
                following_carry = value // 10
                if following_carry == carry:
                    h[value % 10] += count
                    break
                carry = following_carry
    total = sum(z, ZERO)
    assert sum(h, ZERO) == total + total + parity
    result = [ZERO] * 10
    low, high = 0, 9
    while low < high:
        if h[low] == ZERO:
            low += 1
        elif h[high] == ZERO:
            high -= 1
        else:
            threshold = max(threshold, positivity_threshold(h[low]),
                            positivity_threshold(h[high]))
            # Lexicographic comparison of slopes/intercepts is eventual order.
            small, large = sorted((h[low], h[high]))
            threshold = max(threshold, nonnegative_threshold(large - small))
            result[high-low] += small
            h[low] -= small
            h[high] -= small
    remaining = h[low]
    threshold = max(threshold, nonnegative_threshold(remaining))
    assert remaining.a % 2 == 0
    assert remaining.b % 2 == parity
    result[0] += Affine(remaining.a // 2, remaining.b // 2)
    assert sum(result, ZERO) == total
    for count in result:
        threshold = max(threshold, nonnegative_threshold(count))
    return tuple(result), threshold


def affine_orbit(seed, c, parity, budget=500):
    """Exact eventually affine orbit, with a uniform threshold for all edges."""
    seen = {}
    path = []
    thresholds = []
    current = seed
    while current not in seen and len(path) < budget:
        seen[current] = len(path)
        path.append(current)
        current, threshold = symbolic_transition(current, c, parity)
        thresholds.append(threshold)
    if current not in seen:
        return None
    start = seen[current]
    return dict(transient=path[:start], cycle=path[start:],
                threshold=max(thresholds), cycle_edge_thresholds=thresholds[start:])


def difference_counts(text):
    a = sorted(map(int, text), reverse=True)
    z = [0] * 10
    for i in range(len(text) // 2):
        z[a[i] - a[-1-i]] += 1
    return tuple(z)


def ordinary_transition(z, c, parity):
    d = [digit for digit in range(9, -1, -1) for _ in range(z[digit])]
    n = 2 * len(d) + parity
    text = ''.join(map(str, d)) + '0' * (n-len(d))
    value = (int(text) - int(text[::-1]) + c*((10**n-1)//9)) % 10**n
    return difference_counts(str(value).zfill(n))

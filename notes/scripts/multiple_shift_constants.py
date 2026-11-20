"""Universal round constants for repeating decimal Kaprekar shifts (Python 3)."""

import argparse
import csv
from itertools import combinations_with_replacement, product
import sys


DIGITS = tuple(range(1, 10))


def subtraction(value, width):
    digits = "".join(sorted(str(value).zfill(width)))
    return int(digits[::-1]) - int(digits)


class Width:
    def __init__(self, width, letters=DIGITS):
        self.width = width
        modulus = 10**width
        repunit = (modulus - 1) // 9
        self.modulus = modulus
        self.offset = {c: c * repunit for c in letters}
        m = width // 2
        coefficients = [10**(width-1-i) - 10**i for i in reversed(range(m))]
        tuples = combinations_with_replacement(range(10), m)
        next(tuples)  # all zero: exactly the repdigit starts
        subtractions = [sum(a*b for a, b in zip(d, coefficients)) for d in tuples]
        self.first = {
            c: {subtraction((k + offset) % modulus, width) for k in subtractions}
            for c, offset in self.offset.items()
        }
        reachable = set().union(*self.first.values())
        if 0 in reachable:
            raise ValueError("a non-repdigit state escaped to a repdigit")
        self.edge = {
            c: {k: subtraction((k + offset) % modulus, width) for k in reachable}
            for c, offset in self.offset.items()
        }

    def analyze(self, word):
        # Record K immediately before the LAST shift of each round. Adding its
        # offset modulo 10**n is injective, so these are exact numeric images.
        possible = self.first[word[0]]
        for c in word[1:-1]:
            possible = {self.edge[c][k] for k in possible}
        successor = {k: k for k in possible}
        for c in word[-1:] + word[:-1]:
            edge = self.edge[c]
            successor = {k: edge[v] for k, v in successor.items()}
        rounds = 1
        while len(possible) > 1:
            following = {successor[k] for k in possible}
            if len(following) == len(possible):
                return None
            possible = following
            rounds += 1

        k = next(iter(possible))
        constant = (k + self.offset[word[-1]]) % self.modulus
        y = constant
        phases = []
        for c in word:
            y = (subtraction(y, self.width) + self.offset[c]) % self.modulus
            phases.append(str(y).zfill(self.width))
        if y != constant:
            raise RuntimeError("round failed to fix the reported constant")
        return phases, rounds


def necklaces(length):
    # Keep every mixed word, including repeats such as 112. Cyclic rotations
    # choose a different reading phase of the same periodic rule.
    for word in product(DIGITS, repeat=length):
        if len(set(word)) >= 2 and word == min(word[i:] + word[:i] for i in range(length)):
            yield word


def scan(low, high):
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("width", "shifts", "round_constant", "max_rounds", "phase_values"))
    for n in range(low, high + 1):
        model = Width(n)
        for length in (2, 3):
            for word in necklaces(length):
                result = model.analyze(word)
                if result is not None:
                    phases, rounds = result
                    writer.writerow((n, "".join(map(str, word)), phases[-1], rounds,
                                     " ".join(phases)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    subs = parser.add_subparsers(dest="command", required=True)
    single = subs.add_parser("check", help="check a particular repeating shift word")
    single.add_argument("width", type=int)
    single.add_argument("shifts", help="digits in application order, e.g. 123")
    census = subs.add_parser("scan", help="emit all two- and three-shift hits as CSV")
    census.add_argument("low", type=int)
    census.add_argument("high", type=int)
    args = parser.parse_args()
    if args.command == "scan":
        if not 3 <= args.low <= args.high:
            parser.error("scan requires 3 <= low <= high")
        scan(args.low, args.high)
    else:
        if (args.width < 3 or any(c not in "123456789" for c in args.shifts)
                or len(set(args.shifts)) < 2):
            parser.error("use width >= 3 and at least two distinct positive shifts")
        word = tuple(map(int, args.shifts))
        answer = Width(args.width, set(word)).analyze(word)
        if answer is None:
            print("No universal round constant for this word.")
        else:
            phases, rounds = answer
            print(f"Round constant {phases[-1]}. Sharp maximum {rounds} round(s).")
            print(" -> ".join([phases[-1], *phases]))


if __name__ == "__main__":
    main()

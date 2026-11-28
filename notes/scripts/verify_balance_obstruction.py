"""Verify the balanced-start obstruction, optionally reproducing the unbounded projection."""
import argparse
import csv
import io
import sys
from itertools import combinations
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from named_constant_shifts import states
from verify_descending_runs import literal_step

CENSUS = HERE.parent / "data" / "balance-obstructions.csv"


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


class Orbits:
    def __init__(self, shift):
        self.shift = shift
        self.terminal = {}

    def destination(self, word):
        """Return the eventual period and the least padded numeric word on the cycle."""
        seen = {}
        path = []
        while word not in self.terminal and word not in seen:
            seen[word] = len(path)
            path.append(word)
            word = literal_step(word, self.shift)
        if word in self.terminal:
            stop = self.terminal[word]
        else:
            cycle = path[seen[word]:]
            stop = len(cycle), min(cycle)
        for item in path:
            self.terminal[item] = stop
        return stop

    def first_repeat(self, word):
        seen = {}
        while word not in seen:
            seen[word] = len(seen)
            word = literal_step(word, self.shift)
        return seen[word], len(seen)-seen[word], word


def balanced_starts(n):
    m = n//2
    place = 10**(n-m)
    unit = ((10**m-1)//9)*(place-1)
    starts = [d*unit for d in range(1,10)]
    starts.append(2*unit + (10**(m-1)-1)*(place+1))
    return [str(v).zfill(n) for v in starts]


def nearest_edits(root, dynamics, target):
    """Search increasing unit-edit distance and exhibit both digit-sum directions."""
    n = len(root)
    hist = tuple(root.count(str(d)) for d in range(10))
    digit_sum = sum(map(int, root))
    fixed_stop = (1, root)
    places = sorted(range(n), key=lambda i: root[i])
    seen = {hist}
    frontier = {hist}
    for radius in range(1, 4):
        new = set()
        for counts in frontier:
            for i, amount in enumerate(counts):
                if amount:
                    for j in (i-1, i+1):
                        if 0 <= j <= 9:
                            next_counts = list(counts)
                            next_counts[i] -= 1
                            next_counts[j] += 1
                            new.add(tuple(next_counts))
        frontier = new-seen
        seen.update(frontier)
        toward = away = ""
        found = False
        for counts in sorted(frontier):
            if max(counts) == n:
                continue
            ascending = "".join(str(i)*v for i, v in enumerate(counts))
            period, anchor = dynamics.destination(ascending)
            if (period, anchor) == fixed_stop:
                continue
            require(period > 1, "a second fixed point contradicts the projected census")
            found = True
            digits = list(root)
            for pos, d in zip(places, ascending):
                digits[pos] = d
            example = "".join(digits)
            delta = sum(map(int, example))-digit_sum
            cost = sum(abs(int(a)-int(b)) for a,b in zip(root, example))
            require(cost == radius, "sorted assignment disagrees with unit-edit distance")
            require(dynamics.destination(example) == (period, anchor), "digit permutation changed the destination")
            if (digit_sum-target)*delta < 0 and abs(digit_sum+delta-target) < abs(digit_sum-target):
                toward = toward or example
            if (digit_sum-target)*delta > 0:
                away = away or example
            if toward and away:
                break
        if found:
            require(toward and away, "nearest escape radius lacks witnesses in both sum directions")
            return radius, toward, away
    return 0, "", ""


def analyze(n, c, root):
    require(n >= 5 and 1 <= c <= 9 and len(root) == n and len(set(root)) > 1, "invalid input record")
    require(literal_step(root, c) == root, "invalid fixed point")
    dynamics = Orbits(c)
    target = 9*((n+1)//2)
    digit_sum = sum(map(int, root))
    starts = balanced_starts(n)
    escaping = []
    for i, word in enumerate(starts, 1):
        require(len(set(word)) > 1 and sum(map(int, word)) == target, "test word outside the balanced domain")
        period, anchor = dynamics.destination(word)
        require(period > 1 or anchor == root, "test word reached a second fixed point")
        if period > 1:
            escaping.append(i)
    require(bool(escaping) == (digit_sum != target), "balanced-start implication failed")
    seed = entry = tail = period = ""
    if escaping:
        seed = starts[escaping[0]-1]
        tail, period, entry = dynamics.first_repeat(seed)
        require(period > 1, "witness entered the fixed point")
    radius, toward, away = nearest_edits(root, dynamics, target)
    require(bool(radius) == bool(escaping), "local and balanced obstructions disagree")
    return {
        "n":n, "c":c, "fixed_point":root, "digit_sum":digit_sum, "ordinary_minimum":target,
        "escaping_constant_gaps":"".join(str(i) for i in escaping if i <= 9),
        "spread_escapes":int(10 in escaping), "witness_start":seed,
        "transient_steps":tail, "cycle_length":period, "cycle_entry":entry,
        "nearest_unit_edits":radius, "closer_start":toward, "farther_start":away,
    }


def full_roots():
    from project_singleton_widths import singleton_roots
    rows = []
    charts = feasible = 0
    for c, e, count, possible, solutions in singleton_roots():
        charts += count
        feasible += possible
        for m, *z in solutions:
            require(len(z) == 10 and min(z) >= 0 and sum(z) == m, "invalid projected gap tuple")
            n = 2*m+e
            gaps = "".join(str(d)*z[d] for d in reversed(range(10)))
            root = literal_step(gaps + "0"*(n-m), c)
            digits = sorted(root)
            recovered = [int(digits[-1-i])-int(digits[i]) for i in range(m)]
            require(recovered == list(map(int,gaps)), "projected gaps did not reproduce themselves")
            rows.append((n,c,root))
    require((charts,feasible) == (2338219,405), "unexpected chart counts")
    return sorted(rows, key=lambda row: (row[1],row[0]))


def verify_surviving_basin(n, c, root):
    """Check the full basin only after the tests select a surviving fixed point."""
    mod = 10**n
    a = c*((mod-1)//9)
    image = {str((k+a)%mod).zfill(n) for k in states(n)[1:]}
    successors = {v:literal_step(v,c) for v in image}
    while len(image) > 1:
        after = {successors[v] for v in image}
        require(len(after) < len(image), "surviving fixed point has a competing cycle")
        image = after
    require(image == {root} and successors[root] == root, "wrong terminal ordinary image")


def verify_dynamics(roots):
    rows = [analyze(n,c,root) for n,c,root in roots]
    require(len({(r["n"],r["c"]) for r in rows}) == len(rows) == 105, "wrong number of singleton widths")
    bad = [r for r in rows if r["cycle_length"]]
    require(len(bad) == 102, "wrong number of nontrivial terminal cycles among tested maps")
    masks = [{int(d) for d in r["escaping_constant_gaps"]} | ({10} if r["spread_escapes"] else set())
             for r in bad]
    four = [s for s in combinations(range(1,11),4) if all(set(s) & hit for hit in masks)]
    require(not any(all(set(s) & hit for hit in masks) for s in combinations(range(1,11),3)),
            "three starts suffice")
    require(four == [(2,8,9,10), (6,8,9,10)], "wrong minimum sets of four")
    control, = [r for r in bad if not r["escaping_constant_gaps"]]
    n, c = control["n"], control["c"]
    require((n,c) == (9,3), "unexpected exception to the zero-diagonal test")
    # Every positive gap word with spread at most one has one of these forms.
    dyn = Orbits(c)
    for d in range(1,9):
        for k in range(n//2+1):
            g = str(d+1)*k + str(d)*(n//2-k)
            start = str(int(g)*10**(n-n//2)-int(g[::-1])).zfill(n)
            require(dyn.destination(start) == (1,control["fixed_point"]), "spread one already escapes")
    exceptional_costs = {(r["n"],r["c"]):r["nearest_unit_edits"] for r in bad if r["nearest_unit_edits"] != 1}
    require(exceptional_costs == {(10,7):2, (7,5):3}, "unexpected local escape radii")
    control = Orbits(6)
    require({control.destination(v) for v in balanced_starts(10)} == {(1, "6307665197")},
            "multi-root control did not capture all ten test words")
    require(literal_step("6409753187", 6) == "6409753187", "multi-root control lost its other fixed point")
    for r in rows:
        if not r["cycle_length"]:
            verify_surviving_basin(r["n"],r["c"],r["fixed_point"])
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--orbits-only", action="store_true", help="check the archived cases using the standard library")
    mode.add_argument("--csv", action="store_true", help="regenerate the census to stdout, including the projection")
    args = parser.parse_args()
    if args.orbits_only:
        with CENSUS.open() as f:
            roots = [(int(r["n"]),int(r["c"]),r["fixed_point"]) for r in csv.DictReader(f)]
    else:
        roots = full_roots()
    rows = verify_dynamics(roots)
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=list(rows[0]), lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    if args.csv:
        sys.stdout.write(output.getvalue())
        return
    require(output.getvalue() == CENSUS.read_text(), "regenerated census differs from the archive")
    if not args.orbits_only:
        print("Unbounded projection PASS. 2,338,219 systems, 405 feasible and 105 singleton width/shift pairs.")
    print("Orbits PASS. 102 escaping cases, sharp four-start test and two-sided local escapes.")
    print("All starts at each of the three surviving maps reach its ordinary fixed point.")


if __name__ == "__main__":
    main()

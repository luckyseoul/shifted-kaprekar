"""Certify all odd shift-7 fixed targets, their predecessors and the shared cone approach."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from project_singleton_widths import IntegerSets, fixed_relation
from verify_balance_obstruction import balanced_starts, require
from verify_balanced_cycle_entry import gap_counts, paired_counts
from verify_balanced_fixed_points import STAIRS
from verify_descending_runs import literal_step
from verify_probe_merger import column_histogram, next_gap_ray, probe_gap_ray
from verify_shift4_capture import InverseMaps, Z


# The shared parameter k denotes b in the cone and j on the W ray.
FAMILIES = (
    ("cone", "a,k", "a>=0 and k>=1 and k>=2a", "5k-a+9",
     ("a", "k-2a+1", "k", 4, "2a", "k-2a", "k", 2, "k", 2)),
    ("W", "k", "k>=1", "9k+7",
     ("k-1", 2, "2k", 1, "2k+1", 1, "2k+1", 1, "2k-1", 2)),
    ("7D", "k", "k>=0", "3k+9",
     (0, "k", 3, 1, 1, "k", 1, "k+1", 0, 2)),
)


def fixed_targets():
    isl = IntegerSets()
    try:
        charts, feasible, actual = fixed_relation(isl, 7, 1)
        require(actual is not None, "empty fixed-point relation")
        domain = isl.set_read_from_str(isl.ctx, b"{ [m] : m >= 24 }")
        actual = isl.map_intersect_domain(actual, domain)

        # Existential variables are integers. The width equations are explicit
        # so an error in the parameterized widths also fails set equality.
        clauses = []
        for _, params, guard, mass, values in FAMILIES:
            equalities = " and ".join(f"{z}={v}" for z, v in zip(Z, values))
            clauses.append(f"[m] -> [{','.join(Z)}] : m>=24 and exists "
                           f"({params} : {guard} and m={mass} and {equalities})")
        predicted = isl.read_map("{ " + " ; ".join(clauses) + " }")
        try:
            require(isl.map_is_equal(actual, predicted) == 1, "fixed-point families differ")
        finally:
            isl.map_free(actual)
            isl.map_free(predicted)
        print(f"Fixed-point families agree at every odd n >= 49 ({charts:,} charts, "
              f"{feasible} feasible before restricting width).", flush=True)
    finally:
        isl.ctx_free(isl.ctx)


def odd_carry_domains(parity):
    """Partition supports by the runs that can change either carry."""
    require(parity == 1, "odd shift-7 charts require a middle column")
    for largest in (None, 8, 9):
        # None means every gap is at most 7. Otherwise the largest gap starts
        # a borrow. The largest present gap below 7 clears it, if one exists.
        below_options = (None,) if largest is None else (None, *range(7))
        high_options = (None, *range(3, 8)) if largest is None else range(3, largest+1)
        for below in below_options:
            for high in high_options:
                base = [0]*10
                free = set(range(8 if largest is None else largest+1))
                if largest is not None:
                    base[largest] = 1
                    if below is None:
                        free.difference_update(range(7))
                    else:
                        base[below] = 1
                        free.difference_update(range(below+1, 7))
                # The odd middle clears any borrow. In the high half the
                # smallest present gap >= 3 starts the positive carry.
                if high is None:
                    free.difference_update(range(3, 10))
                else:
                    base[high] = 1
                    free.difference_update(range(3, high))
                if all(not count or d in free for d, count in enumerate(base)):
                    yield base, free


def check_coverage():
    regions = [(set(d for d, v in enumerate(base) if v), free)
               for base, free in odd_carry_domains(1)]
    for mask in range(2, 1024):
        support = {d for d in range(10) if mask & (1 << d)}
        require(sum(needed <= support <= free for needed, free in regions) == 1,
                f"gap support {mask} lacks a unique column formula")
    return len(regions)


def regular_histogram(z):
    s0, s1, s2, s3, s4 = (z[i]+z[9-i] for i in range(5))
    return (2, s3-2, s4, s4, s3, s2, s1, 2*s0, s1+1, s2)


def one_step_predecessors(inverse):
    base = tuple(int(i in (3, 6, 9)) for i in range(10))
    units = [tuple(int(i == j) for i in range(10)) for j in range(10)]
    h, slopes = column_histogram(base, units, 7, 1)
    require(h == regular_histogram(base), "constant of the regular histogram differs")
    for unit, slope in zip(units, slopes):
        enlarged = tuple(v+d for v, d in zip(base, unit))
        require(regular_histogram(enlarged) == tuple(a+b for a, b in zip(h, slope)),
                "coefficient of the regular histogram differs")

    for name, params, guard, mass, values in FAMILIES:
        guard += f" and {mass}>=24"
        if params == "k":
            guard += " and a=0"
        root = inverse.region(values, guard)
        actual = inverse.pred(root)
        inverse.set_free(root)
        same_sums = [f"{Z[i]}+{Z[9-i]}=({values[i]})+({values[9-i]})" for i in range(5)]
        cuts = [guard, *(f"{z}>=0" for z in Z), "z3>0", "z6>0", "z9>0", *same_sums]
        expected = inverse.region(Z, " and ".join(cuts))
        inverse.equal(actual, expected, f"one-step predecessors of {name} differ")
        inverse.set_free(actual)
        inverse.set_free(expected)
    print("Five mirror sums and three positive gap counts give every one-step predecessor.",
          flush=True)


def basin_depth():
    count = check_coverage()
    inverse = InverseMaps(1, shift=7, domains=odd_carry_domains)
    one_step_predecessors(inverse)
    guard = "a=0 and k>=6"
    root = inverse.region((0,"k",3,1,1,"k",1,"k+1",0,2), guard)
    seen = inverse.set_copy(root)
    frontier = root
    for depth in range(1, 5):
        incoming = inverse.pred(frontier)
        inverse.set_free(frontier)
        frontier = inverse.set_coalesce(inverse.set_subtract(incoming, inverse.set_copy(seen)))
        if depth == 3:
            witness = inverse.region(("k+3","k+1",2,0,0,"k+3",0,0,0,0), guard)
            inverse.subset(witness, frontier, "the three-step witness is missing")
            inverse.set_free(witness)
        if depth == 4:
            require(inverse.empty(frontier), "a fourth inverse layer exists")
        else:
            seen = inverse.set_coalesce(inverse.set_union(seen, inverse.set_copy(frontier)))
    inverse.set_free(frontier)
    inverse.set_free(seen)
    inverse.close()
    print(f"7D has exact gap-basin depth 3 for every k >= 6 ({count} carry charts).", flush=True)


def shared_cone_approach():
    # Write a=5+u, b=2a+v. All vectors below are affine in u,v >= 0.
    def cone(a, b):
        return (a, b-2*a+1, b, 4, 2*a, b-2*a, b, 2, b, 2)

    mirror_change = (-6, 8, 0, -6, 4)
    before_two = (-4, 8, -2, -2, -8, 10, 0, 2, -4, 0)
    before_one = (0, 0, 2, -2, -4, 4, 2, -2, 0, 0)

    def mirrors(z):
        return tuple(z[d]+z[9-d] for d in range(5))

    def add(z, delta):
        return tuple(a+b for a, b in zip(z, delta))

    def phases(a, b):
        root = cone(a, b)
        s0, s1, s2, s3, s4 = add(mirrors(root), mirror_change)
        # One regular representative suffices by the histogram identity.
        initial = (0, s1, s2, 1, s4, 0, s3-1, 0, 0, s0)
        return initial, add(root, before_two), add(root, before_one), root

    origin = phases(5, 10)
    bases = (phases(6, 12), phases(5, 11))
    directions = [tuple(tuple(v-b for v, b in zip(row[i], origin[i])) for row in bases)
                  for i in range(4)]
    stairs = ("5543332210", "5543332210", "5544332110")
    for i, digits in enumerate(stairs):
        low = tuple(map(int, digits))
        require(low in STAIRS, "invalid nested pairs for the cone approach")
        hist, slopes = column_histogram(origin[i], directions[i], 7, 1)
        require(paired_counts(origin[i+1], low, 1) == hist, "cone approach base differs")
        for delta, slope in zip(directions[i+1], slopes):
            require(paired_counts(delta, low, 0) == slope, "cone approach slope differs")

    for n, a, b, t in ((339, 10, 34, 322), (1275, 7, 127, 8262)):
        phase = phases(a, b)
        word = balanced_starts(n)[1]
        for _ in range(t):
            word = literal_step(word, 7)
        z = gap_counts(word)
        require(mirrors(z) == mirrors(phase[0]) and min(z[3], z[6], z[9]) > 0,
                f"literal entrance differs at width {n}")
        for expected in phase[1:]:
            word = literal_step(word, 7)
            require(tuple(gap_counts(word)) == expected, f"literal cone approach differs at {n}")
        word = literal_step(word, 7)
        require(literal_step(word, 7) == word, f"numeric fixed point differs at {n}")
    print("The same final three gap transitions occur at 339 and 1,275 and work on the cone "
          "for a >= 5, b >= 2a.", flush=True)


def probe_exclusion():
    for probe in (2, "S"):
        ray = probe_gap_ray(probe, 1, 24)
        for _ in range(4):
            ray = next_gap_ray(ray, 7, 1)
        # At step four every trajectory in the depth-three basin is fixed.
        require((ray[0][0], ray[1][0]) == (6, 0), "fourth gap-zero count differs")
    # k=5 is the sole additional 7D width in n >= 49. Check the word orbit
    # itself, counting from the common sixth word and requiring the first repeat.
    starts = balanced_starts(49)
    x, y = starts[1], starts[9]
    for _ in range(6):
        x, y = literal_step(x, 7), literal_step(y, 7)
    require(x == y, "width-49 merger failed")
    seen = {}
    while x not in seen:
        seen[x] = len(seen)
        x = literal_step(x, 7)
    require((seen[x], len(seen)-seen[x]) == (15, 51), "width-49 orbit differs")
    print("Neither probe can reach 7D at any odd width >= 49.", flush=True)


if __name__ == "__main__":
    fixed_targets()
    basin_depth()
    probe_exclusion()
    shared_cone_approach()

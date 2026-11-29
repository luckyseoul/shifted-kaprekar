"""Verify the basin of a width-uniform shift-4 fixed-point family by exact inverse images."""
import argparse
import csv
import ctypes as ct
from collections import defaultdict
from math import comb, factorial, prod
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from named_constant_shifts import states
from project_singleton_widths import IntegerSets
from verify_balance_obstruction import balanced_starts, require
from verify_balanced_cycle_entry import column_step, gap_counts, paired_counts, possible_images
from verify_balanced_fixed_points import STAIRS
from verify_descending_runs import literal_step
from verify_probe_merger import column_histogram, probe_gap_ray

Z = [f"z{i}" for i in range(10)]
PROBES = (2, 8, 9, "S")


def root_vector(a, k, e):
    h = 2*a+e
    return (a, k, 0, 0, h, k, 0, k+h-1, 1, 0)


def linear(constant, coefficients):
    return str(constant) + "".join(f"{v:+d}*{z}" for v, z in zip(coefficients, Z) if v)


def carry_forms(base, free, parity, shift=4):
    """Histogram coefficients for independent increments at the free gap coordinates."""
    free = sorted(free)
    increments = [tuple(int(i == d) for i in range(10)) for d in free]
    counts, changes = column_histogram(base, increments, shift, parity)
    forms = []
    for digit, count in enumerate(counts):
        slope = [0]*10
        for d, col in zip(free,changes):
            slope[d] = col[digit]
        forms.append(linear(count-sum(v*b for v, b in zip(slope,base)),slope))
    return forms


def carry_domains(parity):
    # Maximum gap at most 4. Neither half starts a borrow or a positive carry.
    yield [0]*10, set(range(5))
    # Largest gap > 4, smallest gap < 4. Pin the outer gap, the end of the
    # borrow, and (when present) the first high column with coefficient >= 10.
    for largest in range(5, 10):
        for below in range(4):
            for high in ([None] if largest == 5 else range(6, largest+1)):
                base = [0]*10
                base[largest] = base[below] = 1
                absent = set(range(largest+1, 10)) | set(range(below+1, 4))
                if high is not None:
                    base[high] = 1
                    absent.update(range(6, high))
                yield base, set(range(10))-absent
    # Remaining supports are subsets of {4,...,9} with a gap above 4.
    for mask in range(2, 64):
        support = {d for d in range(4, 10) if mask & (1 << (d-4))}
        base = [int(d in support) for d in range(10)]
        if not parity and min(support) == 6:
            # At coefficient 10 an incoming -1 needs two copies to establish +1.
            yield base.copy(), support-{6}
            base[6] = 2
        yield base, support


class InverseMaps(IntegerSets):
    """Keep the sorted-pair and column maps separate to avoid a width cutoff."""
    def __init__(self, parity, *, shift=4, domains=carry_domains):
        super().__init__()
        ptr = ct.c_void_p
        for name, nargs, result in (
            ("set_copy",1,ptr), ("set_union",2,ptr), ("set_intersect",2,ptr),
            ("set_subtract",2,ptr), ("set_apply",2,ptr), ("map_reverse",1,ptr),
            ("set_coalesce",1,ptr), ("set_is_empty",1,ct.c_int),
            ("set_is_equal",2,ct.c_int), ("set_is_subset",2,ct.c_int),
        ):
            fn = getattr(self.lib, "isl_"+name)
            fn.argtypes, fn.restype = [ptr]*nargs, result
            if result == ptr:
                fn.errcheck = self._nonnull
            setattr(self, name, fn)
        self.parity = parity
        self.sort_maps = []
        for low in STAIRS:
            coords = [linear(int(low[0] == j)*parity,
                             [int(l == j)+int(l+d == j) for d, l in enumerate(low)])
                      for j in range(10)]
            self.sort_maps.append(self.forward_map(coords, []))
        self.column_maps = []
        for base, free in domains(parity):
            cond = [f"{z}{'>=' if i in free else '='}{base[i]}" for i, z in enumerate(Z)]
            cond.append("+".join(Z[1:])+">=1")
            self.column_maps.append(self.map_reverse(self.forward_map(carry_forms(base, free, parity, shift), cond)))

    def forward_map(self, values, conditions):
        clause = " : " + " and ".join(conditions) if conditions else ""
        return self.read_map("[a,k] -> { ["+",".join(Z)+"] -> ["+",".join(values)+"]"+clause+" }")

    def subset(self, actual, expected, label):
        require(self.set_is_subset(actual, expected) == 1, label)

    def equal(self, actual, expected, label):
        require(self.set_is_equal(actual, expected) == 1, label)

    def empty(self, value):
        status = self.set_is_empty(value)
        require(status in (0, 1), "integer feasibility failed")
        return bool(status)

    def region(self, coords, guard):
        expr = "[a,k] -> { ["+",".join(map(str, coords))+"] : "+guard+" }"
        return self.set_read_from_str(self.ctx, expr.encode("ascii"))

    def describe(self, points):
        # Used only to deduplicate identical representations before the second inverse.
        fn = self.lib.isl_set_to_str
        fn.argtypes, fn.restype = [ct.c_void_p], ct.c_void_p
        raw = fn(points)
        require(raw, "cannot serialize the integer set")
        try:
            return ct.string_at(raw)
        finally:
            self.free_string(raw)

    def pred(self, target):
        histograms = {}
        for stair in self.sort_maps:
            h = self.set_apply(self.set_copy(target), self.map_copy(stair))
            if self.empty(h):
                self.set_free(h)
                continue
            text = self.describe(h)
            if text in histograms:
                self.set_free(h)
            else:
                histograms[text] = h
        result = self.region(Z, "false")
        for h in histograms.values():
            for inverse in self.column_maps:
                z = self.set_apply(self.set_copy(h), self.map_copy(inverse))
                if self.empty(z):
                    self.set_free(z)
                else:
                    result = self.set_union(result, z)
            self.set_free(h)
        return self.set_coalesce(result)

    def boxes(self, guard):
        e = self.parity
        s = f"(2a+k+{e})"
        # x splits either (0,9) or (1,8); y splits (4,5).
        boxes = [
            (["x","k-1",s,0,"y",s+"-y",0,0,0,"a+1-x"],"0<=x<=a"),
            (["x",0,0,0,"y",s+"-y",0,s,"k-1","a+1-x"],f"{1-e}<=x<=a"),
            (["a","x",s+"-1",0,"y",s+"-y",0,0,"k+1-x",0],"0<=x<=k"),
            (["a","x",0,0,"y",s+"-y",0,s+"-1","k+1-x",0],"1<=x<=k"),
        ]
        union = self.region(Z, "false")
        for values, bound in boxes:
            cuts = [f"{a}={b}" for a,b in zip(Z,values)]+[bound,"0<=y<="+s]
            cond = guard+" and exists (x,y : "+" and ".join(cuts)+")"
            union = self.set_union(union, self.region(Z,cond))
        return self.set_coalesce(union)

    def root(self, guard):
        h = f"(2a+{self.parity})"
        return self.region(["a","k",0,0,h,"k",0,"k+"+h+"-1",1,0],guard)

    def check_probes_miss(self, layer, guard):
        for name in PROBES:
            base, growth = probe_gap_ray(name, self.parity, 4)
            extra = f"(5a+3k+{2*self.parity}-4)"
            seed = self.region([f"{b}+{v}*{extra}" for b,v in zip(base,growth)],guard)
            intersection = self.set_intersect(self.set_copy(layer),seed)
            require(self.empty(intersection), f"probe {name} reaches this layer")
            self.set_free(intersection)

    def points_at_43(self, basin):
        fixed = self.set_intersect(self.set_copy(basin),self.region(Z,"a=2 and k=3"))
        points, errors = [], []
        @self.point_callback
        def collect(pt, unused):
            try:
                z = []
                for d in range(10):
                    val = self.point_get_coordinate_val(pt, 3, d)
                    raw = self.val_to_str(val)
                    try:
                        z.append(int(ct.string_at(raw)))
                    finally:
                        self.free_string(raw)
                        self.val_free(val)
                points.append(tuple(z))
                return 0
            except Exception as error:
                errors.append(error)
                return -1
            finally:
                self.point_free(pt)
        try:
            status = self.set_foreach_point(fixed, collect, None)
            if errors:
                raise errors[0]
            require(status == 0, "failed to enumerate width-43 basin")
        finally:
            self.set_free(fixed)
        return points

    def close(self):
        for rel in self.sort_maps+self.column_maps:
            self.map_free(rel)
        self.ctx_free(self.ctx)


def numeric_weight(z, n, factorials):
    # Every sorted shape occurs on a nested staircase. Count a shape once.
    shapes = {paired_counts(z,low,n%2) for low in STAIRS}
    return sum(factorials[n]//prod(factorials[k] for k in h) for h in shapes)


def check_short_basin(M, domain):
    e = M.parity
    root = M.root(domain)
    box = M.boxes(domain)
    level1 = M.set_coalesce(M.set_subtract(M.set_copy(box),root))
    level2 = M.pred(level1)
    s = f"(2a+k+{e})"
    expected = M.region(["a",s+"-1",s,0,"k+1",0,0,0,0,0],domain)
    if not e:
        for i in (0, 1):
            extra = M.region([0,0,0,0,i,0,1-i,4,0,3], "a=1 and k=1")
            expected = M.set_union(expected, extra)
    M.equal(level2, expected, "second predecessor layer differs from formula")
    level3 = M.pred(level2)
    require(M.empty(level3), "short basin has a third gap layer")
    basin = M.set_union(box, M.set_copy(level2))
    M.check_probes_miss(basin,domain)
    if e:
        points = M.points_at_43(basin)
        facts = [factorial(i) for i in range(44)]
        total = sum(numeric_weight(z,43,facts) for z in points)
        require(len(set(points)) == len(points) == 118 and
                total == 110513782970326704364014470019976080, "width-43 census disagrees")
    for value in (level1,level2,expected,level3,basin):
        M.set_free(value)


def check_odd_edge(M):
    domain = "a=0 and k>=3"
    layer = M.root(domain)
    M.check_probes_miss(layer,domain)
    for j in range(1, 8):
        before = layer
        layer = M.pred(before)
        if j == 1:
            layer = M.set_coalesce(M.set_subtract(layer, M.set_copy(before)))
        M.set_free(before)
        M.check_probes_miss(layer,domain)
        if j == 6:
            witness = M.region(["k","k+1",0,"k",0,0,0,1,0,0], domain)
            M.subset(witness,layer,"sixth gap layer missing at some odd boundary width")
            M.set_free(witness)
    require(M.empty(layer), "odd boundary has a seventh gap layer")
    M.set_free(layer)


def symbolic_check(e):
    M = InverseMaps(e)
    try:
        domain = f"a>=0 and k>=1 and k+2a+{e}>=2"
        root = M.root(domain)
        first = M.pred(root)
        boxes = M.boxes(domain)
        M.equal(first,boxes,"closed form for the full first inverse image failed")
        M.subset(root,first,"a proposed root is not fixed")
        for value in (first,root,boxes):
            M.set_free(value)
        short = "(a>=1 or k>=3)" if not e else "a>=1"
        check_short_basin(M,domain+" and "+short)
        if e:
            check_odd_edge(M)
    finally:
        M.close()


def target_word(a, k, e):
    z = root_vector(a,k,e)
    m = sum(z)
    gap_word = "".join(str(d)*z[d] for d in reversed(range(10)))
    return column_step(gap_word+"0"*(m+e),4)


def in_first_inverse(z, a, k, e):
    s = 2*a+k+e
    if z[3] or z[6] or z[4]+z[5] != s:
        return False
    if z[0]+z[9] == a+1 and z[0] <= a:
        left = (z[1],z[8],z[2],z[7])
        return left == (k-1,0,s,0) or (z[0] >= 1-e and left == (0,k-1,0,s))
    if (z[0],z[9]) != (a,0) or z[1]+z[8] != k+1:
        return False
    return (z[1] <= k and (z[2],z[7]) == (s-1,0)) or (1 <= z[1] <= k and (z[2],z[7]) == (0,s-1))


def capture_time(word, a):
    """First numeric arrival, or None. Keep all leading zeros in word."""
    if not word or not word.isascii() or not word.isdigit():
        raise ValueError("the word must contain decimal digits")
    n = len(word)
    e = n % 2
    k, remainder = divmod(n-10*a-5*e,6)
    if remainder or min(a,k-1) < 0 or k+2*a+e < 2:
        raise ValueError("the width and a do not specify a member of this family")
    r = target_word(a,k,e)
    if not a and (e or k == 2):
        limit = 36 if not e else {1:13, 2:10}.get(k,7)
        for t in range(limit+1):
            if word == r:
                return t
            if t < limit:
                word = column_step(word,4)
        return None
    if word == r:
        return 0
    z = tuple(gap_counts(word))
    if z == root_vector(a,k,e):
        return 1
    if in_first_inverse(z,a,k,e):
        return 2
    s = 2*a+k+e
    if z == (a,s-1,s,0,k+1,0,0,0,0,0):
        return 3
    if (e,a,k) == (0,1,1) and z in ((0,0,0,0,1,0,0,4,0,3),(0,0,0,0,0,0,1,4,0,3)):
        return 3
    return None


def small_basin(n, root):
    """Independent literal sort on every possible numeric first image."""
    modulus = 10**n
    shift = 4*((modulus-1)//9)
    incoming = defaultdict(list)
    for subtraction in states(n)[1:]:
        word = str((subtraction+shift)%modulus).zfill(n)
        incoming[literal_step(word,4)].append(word)
    require(literal_step(root,4) == root, "bad small root")
    depth = {root: 0}
    front = [root]
    while front:
        after = []
        for word in front:
            for prev in incoming[word]:
                if prev not in depth:
                    depth[prev] = depth[word]+1
                    after.append(prev)
        front = after
    hits = []
    starts = balanced_starts(n)
    for i in (1,7,8,9):
        word = starts[i]
        nxt = literal_step(word,4)
        hits.append(0 if word == root else depth[nxt]+1 if nxt in depth else None)
    return max(depth.values())+1, hits


def small_check():
    expected = {
        7:(22,[12,9,14,2]), 11:(13,[None]*4), 12:(36,[None,23,21,13]),
        16:(3,[None]*4), 17:(10,[None]*4), 19:(17,[None,9,None,5]), 20:(10,[None]*4),
    }
    with (HERE.parent/"data"/"balance-obstructions.csv").open() as f:
        roots = {int(r["n"]):r["fixed_point"] for r in csv.DictReader(f) if r["c"] == "4"}
    require(set(roots) == {7,12,16,19,20,21,22,24,30,31,43}, "singleton list changed")
    for n in (11,17):
        z = root_vector(0,(n-5)//6,1)
        realizer = "".join(str(d)*z[d] for d in reversed(range(10)))+"0"*((n+1)//2)
        roots[n] = literal_step(realizer,4)
    for n, root in roots.items():
        if n in expected:
            require(small_basin(n,root) == expected[n], f"literal inverse basin changed at {n}")
        if n not in (7,19,20):
            z = tuple(gap_counts(root))
            require(z == root_vector(z[0],z[1],n%2) and n == 10*z[0]+6*z[1]+5*(n%2),
                    f"root at {n} does not belong to the family")
            require(capture_time(root,z[0]) == 0, "fixed input missed")
            starts = balanced_starts(n)
            probe_times = [capture_time(starts[i],z[0]) for i in (1,7,8,9)]
            want = expected[n][1] if n in expected else [None]*4
            require(probe_times == want, f"word classifier disagrees at {n}")


def sharp_cutoffs():
    # The six residues extend by k -> k+1, leaving a and parity fixed.
    for first, choices in ((26,(2,1,1,0,0,2)), (36,(3,2,2,1,1,3))):
        for n, a in zip(range(first,first+6),choices):
            e = n % 2
            k, rem = divmod(n-10*a-5*e,6)
            require(rem == 0 and k >= 1 and 2*a+k+e >= 2, "missing width residue")
            require(a >= 1 or (first == 26 and k >= 3), "wrong depth regime")
    roots35 = {target_word(0,5,1),
               "43222099998865555433331998888766655", "44331099887766554443322109988775545"}
    for n, expected in ((25,set()), (35,roots35)):
        roots = set()
        count = 0
        for word in possible_images(n,4):
            count += 1
            if literal_step(word,4) == word:
                roots.add(word)
        require(count == comb(n//2+9,9)-1 and roots == expected, f"boundary census at width {n}")
    for word, root, steps in (
        ("1"*5+"0"*30,"43222099998865555433331998888766655",18),
        ("1"*8+"0"*27,"44331099887766554443322109988775545",12),
        ("7"+"3"*5+"1"*6+"0"*23,target_word(0,5,1),7),
    ):
        for _ in range(steps):
            require(word != root, "width-35 witness reached the root early")
            word = literal_step(word,4)
        require(word == root, "width-35 witness misses its target")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--classify", metavar="DIGITS", help="classify a padded starting word")
    parser.add_argument("--a", type=int, help="family parameter a for the specified width")
    args = parser.parse_args()
    if args.classify is not None:
        if args.a is None:
            parser.error("--classify requires --a to identify the target at this width")
        try:
            t = capture_time(args.classify,args.a)
        except ValueError as err:
            parser.error(str(err))
        if t is None:
            print("Outside this fixed point's basin.")
        else:
            print(f"First arrival at the fixed point after {t} steps.")
        return
    if args.a is not None:
        parser.error("--a applies to --classify")
    for parity in (0, 1):
        symbolic_check(parity)
        print(f"PASS. Shift-4 inverse basin, parity {parity}, including all unbounded parameters.", flush=True)
    small_check()
    sharp_cutoffs()
    print("PASS. All four probes miss the family root except at width 12, where 8P, 9P and S reach it.")
    print("PASS. Small exceptional basins and all eleven shift-4 singleton cases checked.")
    print("PASS. The all-width cutoffs 26 and 36 are sharp at 25 and 35.")


if __name__ == "__main__":
    main()

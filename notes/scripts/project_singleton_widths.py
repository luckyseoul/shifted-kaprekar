"""Project all positive-shift fixed-point equations to widths with a unique root.

Uses the system Integer Set Library (libisl) through ctypes. No width bound,
catalog of constants, balanced-sum equation or orbit data enters this calculation.
"""
import ctypes as ct
from ctypes.util import find_library
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_balanced_fixed_points import chambers, equations, restricted_stairs, impossible, eliminate


class IntegerSets:
    """The exact integer relation operations used by the width projection."""
    point_callback = ct.CFUNCTYPE(ct.c_int, ct.c_void_p, ct.c_void_p)

    def __init__(self):
        path = find_library("isl")
        if not path:
            raise RuntimeError("The all-width projection requires libisl (e.g. Debian/Ubuntu libisl23).")
        self.lib = ct.CDLL(path)
        ptr, integer, string = ct.c_void_p, ct.c_int, ct.c_char_p
        signatures = {
            "ctx_alloc": (ptr, []), "ctx_free": (None, [ptr]),
            "map_read_from_str": (ptr, [ptr, string]), "map_free": (None, [ptr]),
            "map_copy": (ptr, [ptr]), "map_union": (ptr, [ptr, ptr]),
            "map_intersect_domain": (ptr, [ptr, ptr]), "map_intersect": (ptr, [ptr, ptr]),
            "map_lexmin": (ptr, [ptr]), "map_lexmax": (ptr, [ptr]),
            "map_is_equal": (integer, [ptr, ptr]),
            "map_wrap": (ptr, [ptr]), "map_is_empty": (integer, [ptr]),
            "set_read_from_str": (ptr, [ptr, string]), "set_flatten": (ptr, [ptr]),
            "set_is_bounded": (integer, [ptr]), "set_free": (None, [ptr]),
            "set_foreach_point": (integer, [ptr, self.point_callback, ptr]),
            "point_get_coordinate_val": (ptr, [ptr, integer, integer]),
            "point_free": (None, [ptr]), "val_to_str": (ptr, [ptr]), "val_free": (None, [ptr]),
        }
        for name, (returns, arguments) in signatures.items():
            f = getattr(self.lib, "isl_"+name)
            f.argtypes, f.restype = arguments, returns
            if returns == ptr:
                f.errcheck = self._nonnull
            setattr(self, name, f)
        self.free_string = ct.CDLL(None).free
        self.free_string.argtypes, self.free_string.restype = [ptr], None
        self.ctx = self.ctx_alloc()

    @staticmethod
    def _nonnull(result, function, arguments):
        if not result:
            raise ArithmeticError(f"{function.__name__} failed")
        return result

    def read_map(self, formula):
        return self.map_read_from_str(self.ctx, formula.encode("ascii"))

    def coordinates(self, point):
        values = []
        for col in range(11):
            v = self.point_get_coordinate_val(point, 3, col)  # isl_dim_set
            s = self.val_to_str(v)
            try:
                values.append(int(ct.string_at(s)))
            finally:
                self.free_string(s)
                self.val_free(v)
        return tuple(values)

    def singleton_points(self, relation, parity):
        domain = self.set_read_from_str(self.ctx, f"{{ [m] : 2m+{parity} >= 5 }}".encode("ascii"))
        relation = self.map_intersect_domain(relation, domain)
        lo = self.map_lexmin(self.map_copy(relation))
        hi = self.map_lexmax(relation)
        # A fiber's lexicographic extrema coincide exactly when it is a singleton.
        points = self.set_flatten(self.map_wrap(self.map_intersect(lo, hi)))
        result, errors = [], []

        @self.point_callback
        def collect(point, unused):
            try:
                result.append(self.coordinates(point))
                return 0
            except Exception as error:
                errors.append(error)
                return -1
            finally:
                self.point_free(point)

        try:
            if self.set_is_bounded(points) != 1:
                raise ArithmeticError("the singleton set is unbounded or boundedness failed")
            status = self.set_foreach_point(points, collect, None)
            if errors:
                raise errors[0]
            if status != 0:
                raise ArithmeticError("integer point enumeration failed")
        finally:
            self.set_free(points)
        return sorted(result)


def reduce_chart(rows):
    """Drop provably impossible systems and remove equations by integer elimination."""
    if any(impossible(row) for row in rows):
        return None
    rank = 0
    size = len(rows[0])-1
    for col in range(size):
        i = next((i for i in range(rank, len(rows)) if rows[i][col]), None)
        if i is None:
            continue
        rows[rank], rows[i] = rows[i], rows[rank]
        for j in range(rank+1, len(rows)):
            if rows[j][col]:
                rows[j] = eliminate(rows[j], rows[rank], col)
                if impossible(rows[j]):
                    return None
        rank += 1
    return rows[:rank]


def relation_formula(support, chamber, rows):
    base, free, _, _ = chamber
    size = len(free)
    if len(rows) == size:
        extra = [0]*size
        for i in reversed(range(size)):
            rhs = rows[i][-1] - sum(a*x for a, x in zip(rows[i][i+1:-1], extra[i+1:]))
            value, rest = divmod(rhs, rows[i][i])
            if rest or value < 0:
                return None
            extra[i] = value
        z = [0]*10
        for i, d in enumerate(support):
            z[d] = base[i]
        for i, growth in zip(free, extra):
            z[support[i]] += growth
        return "{ ["+str(sum(z))+"] -> ["+",".join(map(str, z))+"] }"

    names = [f"x{i}" for i in range(size)]
    gaps = [f"z{d}" for d in range(10)]
    values = ["0"]*10
    for i, d in enumerate(support):
        values[d] = str(base[i])
    for i, name in zip(free, names):
        values[support[i]] += "+"+name
    constraints = [f"{name} >= 0" for name in names]
    for row in rows:
        lhs = "".join(f"{a:+d}*{name}" for a, name in zip(row[:-1], names) if a)
        constraints.append(f"0{lhs}={row[-1]}")
    constraints.extend(f"{z}={v}" for z, v in zip(gaps, values))
    return ("{ [m] -> ["+",".join(gaps)+"] : m="+"+".join(gaps)
            +" and exists ("+",".join(names)+" : "+" and ".join(constraints)+") }")


def fixed_relation(isl, c, parity):
    """Return chart counts and the full width-to-gap relation, before projection."""
    charts = feasible = 0
    union = None
    for mask in range(2, 1024):
        support = tuple(d for d in range(10) if mask & (1 << d))
        for chamber in chambers(support, c, parity):
            for lows, middle in restricted_stairs(support, parity):
                charts += 1
                rows = reduce_chart(equations(support, lows, middle, chamber, balanced=False))
                if rows is None:
                    continue
                formula = relation_formula(support, chamber, rows)
                if not formula:
                    continue
                relation = isl.read_map(formula)
                empty = isl.map_is_empty(relation)
                if empty < 0:
                    raise ArithmeticError("failed to decide integer feasibility")
                if empty:
                    isl.map_free(relation)
                    continue
                feasible += 1
                union = relation if union is None else isl.map_union(union, relation)
    return charts, feasible, union


def singleton_roots():
    """Yield shift, parity, chart counts, and unique-root gap counts with n >= 5."""
    isl = IntegerSets()
    try:
        for c in range(1, 10):
            for parity in (0, 1):
                charts, feasible, union = fixed_relation(isl, c, parity)
                roots = [] if union is None else isl.singleton_points(union, parity)
                yield c, parity, charts, feasible, roots
    finally:
        isl.ctx_free(isl.ctx)

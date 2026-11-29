"""Width-only parity formula for fixed-point capture of the two merged shift-7 starts."""
import argparse
from functools import cache
from itertools import combinations_with_replacement, product
from math import comb
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent))
from verify_balanced_cycle_entry import paired_counts
from verify_balanced_fixed_points import STAIRS
from verify_shift7_targets import odd_carry_domains
from verify_probe_merger import column_histogram

UNIT = tuple(tuple(int(i == d) for i in range(10)) for d in range(10))
CONE_DIRECTION = (1, 0, 2, 0, 2, 0, 2, 0, 2, 0)
CONE_SECOND = (0, 1, 1, 0, 0, 1, 1, 0, 1, 0)
CONE_BASE = (0, 1, 0, 4, 0, 0, 0, 2, 0, 2)
W_BASE = (0, 2, 2, 1, 3, 1, 3, 1, 1, 2)


def code(values, radix):
    return sum(v*radix**i for i, v in enumerate(values))


def mandatory(low):
    bits = [low[d]-low[d+1] for d in range(9)]
    return tuple(int(0 < d < 9 and bits[d-1] > bits[d]) for d in range(10))


@cache
def charts():
    """Disjoint affine products. Each record stores source, output and paired directions."""
    columns, sorting = [], []
    for base, free in odd_carry_domains(1):
        units = tuple(UNIT[d] for d in sorted(free))
        hist, changes = column_histogram(base, units, 7, 1)
        columns.append((tuple(base), hist, tuple(zip(units, changes))))
    for low in STAIRS:
        base = mandatory(low)
        hist = paired_counts(base, low, 1)
        dirs = tuple((paired_counts(u, low, 0), u) for u in UNIT)
        sorting.append((hist, base, dirs))
    return tuple(columns), tuple(sorting)


def scale(n):
    if n < 49 or n % 2 == 0:
        raise ValueError("width must be odd and at least 49")
    m = n//2
    size = 1 << m.bit_length()
    radix = 32*size
    block = radix**10
    # Number of gap states at the largest half-width in the band. The second
    # bound uses the two-step image and adds two initial steps for slack.
    horizon = min(comb(size+8, 9), 2+2044*comb(size+3, 4))
    start = (6, m-23, 4, 2, 3, 2, 2, 2, 0, 2)
    return size, radix, block, horizon, code(start, radix)


def edge_terms(family, radix):
    """Pairs (initial exponent, binomial exponents) in the factorized edge polynomial."""
    block = radix**10
    for src, dst, directions in family:
        initial = block-1-code(src, radix)+block*code(dst, radix)
        strides = tuple(block*code(v, radix)-code(u, radix) for u, v in directions)
        yield initial, strides


def target_terms(size, radix):
    """Two disjoint shifted products, with each progression written in increasing exponent."""
    mask = radix**10-1
    u, v = code(CONE_DIRECTION, radix), code(CONE_SECOND, radix)
    yield mask-code(CONE_BASE, radix)-(size-1)*(u+v), (u, v)
    yield mask-code(W_BASE, radix)-(size-1)*u, (u,)


def chart_value(terms, size, x, modulus):
    """Evaluate the geometric-product lift over integers modulo an odd prime (test use)."""
    total = 0
    for initial, strides in terms:
        value = pow(x, initial, modulus)
        for d in strides:
            step = pow(x, d, modulus)
            factor = size if step == 1 else (pow(step, size, modulus)-1)*pow(step-1, -1, modulus)
            value = (value*factor) % modulus
        total += value
    return total % modulus


def audit_geometry():
    columns, sorting = charts()
    if (len(columns), len(sorting)) != (46, 512):
        raise ArithmeticError("chart counts changed")
    # At each odd test width, reconstruct the whole histogram relation by independent
    # enumeration of the permitted gap counts. Every histogram must occur exactly once.
    for m in range(5):
        by_support = {}
        for gaps in combinations_with_replacement(range(10), m):
            z = tuple(gaps.count(d) for d in range(10))
            mask = sum(1 << i for i, k in enumerate(z) if k)
            by_support.setdefault(mask, []).append(z)
        seen = set()
        for low in STAIRS:
            needed = sum(v << i for i, v in enumerate(mandatory(low)))
            for mask, states in by_support.items():
                if needed & ~mask:
                    continue
                for z in states:
                    hist = paired_counts(z, low, 1)
                    if hist in seen:
                        raise ArithmeticError("duplicate sorted reconstruction")
                    digits = [i for i, count in enumerate(hist) for _ in range(count)]
                    gaps = [digits[~i]-digits[i] for i in range(m)]
                    if tuple(gaps.count(d) for d in range(10)) != z:
                        raise ArithmeticError("wrong sorted reconstruction")
                    seen.add(hist)
        if len(seen) != comb(2*m+10, 9):
            raise ArithmeticError("a digit histogram is missing")
    # Check the arithmetic encoding of every chart and every independent direction
    # using a one-bit free parameter per coordinate, including extreme artificial states.
    M, L, prime, x = 2, 64, 1000000007, 37
    B = L**10
    for family in (columns, sorting):
        factored = chart_value(edge_terms(family, L), M, x, prime)
        direct = 0
        for src, dst, dirs in family:
            u, v = code(src, L), code(dst, L)
            changes = [(code(a, L), code(b, L)) for a, b in dirs]
            # Multiplying the separate endpoint evaluations also checks the
            # complementary source sign and the placement of the destination.
            weights = [(pow(x, -a, prime), pow(x, B*b, prime)) for a, b in changes]
            weight = pow(x, B-1-u, prime)*pow(x, B*v, prime) % prime
            products = [weight]
            for left, right in weights:
                products += [p*left*right % prime for p in products]
            direct += sum(products)
        if direct % prime != factored:
            raise ArithmeticError("geometric factorization failed")
    print("PASS. 46 carry charts, 512 disjoint sorting charts, and all histogram fibers at widths 1, 3, 5, 7 and 9.")


def parity_product(left, right):
    result = set()
    for u in left:
        for v in right:
            s = u+v
            if s in result:
                result.remove(s)
            else:
                result.add(s)
    return result


def parity_power(support, exponent):
    result = {0}
    weight = 1
    while exponent:
        if exponent & 1:
            result = parity_product(result, {weight*s for s in support})
        weight *= 2
        exponent //= 2
    return result


def check_small_relations():
    # Directly expand the polynomial power for all maps on three labels.
    # The middle labels are deliberately permuted; C and D do different work.
    B, K = 4, 3
    col = (2, 0, 1)
    C = {K-i+B*j for i, j in enumerate(col)}
    for successor in product(range(3), repeat=3):
        D = {K-col[i]+B*y for i, y in enumerate(successor)}
        P = parity_product(C, {B*d for d in D})
        roots = [i for i, y in enumerate(successor) if i == y]
        for h in (1, 2, 3):
            e = (B**(2*h)-1)//(B*B-1)
            F = parity_product(parity_power(P, e), {B**(2*h)*(K-r) for r in roots})
            for start in range(3):
                state = start
                for _ in range(h):
                    state = successor[state]
                bit = B**(2*h+1)-1-start in F
                if bit != (state in roots):
                    raise ArithmeticError("Frobenius coefficient disagrees")
            if h <= 2:
                # Ordinary integer digit test, independent of polynomial arithmetic.
                q = 1+(len(roots)+1).bit_length()+e*(len(C)*len(D)).bit_length()
                A = 1 << q
                lifted = (sum(A**c for c in C)*sum(A**(B*d) for d in D))**e
                lifted *= sum(A**(B**(2*h)*(K-r)) for r in roots)
                for start in range(3):
                    i = B**(2*h+1)-1-start
                    if ((lifted >> (q*i)) & 1) != (i in F):
                        raise ArithmeticError("ordinary integer bit disagrees")
    print("PASS. Direct coefficient extraction on every three-state map, including competing cycles.")


@cache
def column_lookup():
    # Compute the constant term after subtracting one baseline at each required
    # coordinate. At any fixed support the remaining histogram is linear in z.
    columns, _ = charts()
    lookup = {}
    for src, dst, dirs in columns:
        free = [unit.index(1) for unit, delta in dirs]
        needed = sum(1 << d for d, value in enumerate(src) if value)
        allowed = sum(1 << d for d in free)
        constant = list(dst)
        changes = []
        for d, (_, delta) in zip(free, dirs):
            pairs = tuple((i, value) for i, value in enumerate(delta) if value)
            changes.append((d, pairs))
            for i, value in pairs:
                constant[i] -= value*src[d]
        for mask in range(1024):
            if needed & ~mask or mask & ~allowed:
                continue
            if mask in lookup:
                raise ArithmeticError("ambiguous column section")
            lookup[mask] = tuple(constant), tuple(changes)
    if len(lookup) != 1024:
        raise ArithmeticError("missing column section")
    return lookup


def section_step(z, m):
    """Contract the two coefficient sections on a monomial of actual mass m."""
    mask = sum(1 << d for d, count in enumerate(z) if count)
    base, directions = column_lookup()[mask]
    hist = list(base)
    for d, pairs in directions:
        for i, value in pairs:
            hist[i] += value*z[d]
    prefix, n = 0, 2*m+1
    cuts = []
    for amount in hist[:-1]:
        prefix += amount
        cuts.append(min(prefix, n-prefix))
    cuts.sort(reverse=True)
    # Exactly cuts[i] opposite pairs cross at least i+1 digit boundaries.
    return (m-cuts[0], *(a-b for a, b in zip(cuts, cuts[1:])), cuts[-1])


def target(z):
    # Membership in the two disjoint endpoint boxes, at the actual mass.
    a, v = z[0], z[5]
    if all(x == b+a*u+v*w for x,b,u,w in zip(z, CONE_BASE, CONE_DIRECTION, CONE_SECOND)):
        return "cone"
    if all(x == b+a*u for x,b,u in zip(z, W_BASE, CONE_DIRECTION)):
        return "W"
    return None


def evaluate(n):
    """Evaluate the marked coefficient by contraction, with Brent repeat detection."""
    scale(n)
    m = n//2
    state = (6, m-23, 4, 2, 3, 2, 2, 2, 0, 2)
    anchor = state
    length, block, depth = 0, 1, 0
    while True:
        dest = target(state)
        if dest:
            return dest, depth
        state = section_step(state, m)
        depth += 1
        length += 1
        if state == anchor:
            return None, length
        if length == block:
            anchor, length, block = state, 0, 2*block


def check_decimal():
    expected = {49: (None, 51), 61: (None, 10), 87: ("W", 12), 119: ("cone", 25),
                339: ("cone", 321), 1273: (None, 2155), 1275: ("cone", 8261),
                1277: (None, 5952)}
    for n, answer in expected.items():
        if evaluate(n) != answer:
            raise ArithmeticError(f"decimal section failed at width {n}")
    for n in range(49, 401, 2):
        m = n//2
        M, L, B, _, _ = scale(n)
        u, v = code(CONE_DIRECTION, L), code(CONE_SECOND, L)
        # Verify the two terminal progressions at band corners and arbitrary
        # exact-mass targets without expanding the large time power.
        (c0, _), (w0, _) = target_terms(M, L)
        for a in range((m-9)//9+1):
            b, rem = divmod(m+a-9, 5)
            if rem:
                continue
            t = b-2*a
            z = tuple(c+a*p+t*q for c,p,q in zip(CONE_BASE, CONE_DIRECTION, CONE_SECOND))
            if target(z) != "cone" or B-1-code(z,L) != c0+(M-1-a)*u+(M-1-t)*v:
                raise ArithmeticError("cone marker failed")
        j, rem = divmod(m-7, 9)
        if not rem:
            z = tuple(c+(j-1)*p for c,p in zip(W_BASE, CONE_DIRECTION))
            if target(z) != "W" or B-1-code(z,L) != w0+(M-j)*u:
                raise ArithmeticError("W marker failed")
    print("PASS. Decimal section checks, all four known hits and finite endpoint controls.")


def check_decimal_coefficient():
    # Direct sparse coefficient in the true base-B labels at width 49. Restrict
    # to a forward-closed set; every path starting in it stays there. Construct
    # the records by ordinary decimal subtraction, independently of the charts.
    from verify_balanced_cycle_entry import gap_counts
    from verify_descending_runs import literal_step
    n, m = 49, 24
    _, L, B, _, _ = scale(n)
    K = B-1
    cone = (0,4,3,4,0,3,3,2,3,2)
    predecessor = (0,5,3,4,0,3,3,2,2,2)
    other = (0,5,3,1,1,5,1,6,0,2)
    mark = (6,1,4,2,3,2,2,2,0,2)
    todo = [mark, cone, predecessor, other]
    edges, column, sort = {}, set(), set()
    while todo:
        z = todo.pop()
        if z in edges:
            continue
        word = "0"*(m+1)+"".join(str(i)*k for i,k in enumerate(z))
        out = literal_step(word, 7)
        hist = tuple(out.count(str(i)) for i in range(10))
        y = tuple(gap_counts(out))
        edges[z] = y
        column.add(K-code(z,L)+B*code(hist,L))
        sort.add(K-code(hist,L)+B*code(y,L))
        todo.append(y)
    fixed = [z for z in edges if target(z)]
    if fixed != [cone]:
        raise ArithmeticError("wrong target slice at width 49")
    P = parity_product(column, {B*d for d in sort})
    # h=2 gives P(X) P(X^(B^2)). Extract only the requested coefficient.
    for z, y in edges.items():
        residual = B**5-1-code(z,L)-B**4*(K-code(cone,L))
        actual = sum(residual-B**2*d in P for d in P) % 2
        if actual != (edges[y] == cone):
            raise ArithmeticError("direct decimal coefficient mismatch")
    print(f"PASS. Direct two-step coefficient at width 49 on a closed set of {len(edges)} real gap states.")


def return_regions(inverse):
    """The three regular phases and their first adjacent changes, at all widths."""
    from verify_shift4_capture import Z
    from verify_shift7_return import BULK, affine_coefficients, costs, phase

    regions = []
    for folded, phases in ((False, (0, 1, 2)), (True, (1, 2, 3))):
        for i in phases:
            def coordinates(x, y, w):
                a = 4+x
                b = 2*a+y
                bounds = costs(a, b, 1)
                m = bounds[i]-w if folded else bounds[i]+w
                z = list(phase(i, a, b, 1, bounds[i] if folded else m))
                if folded:
                    r = BULK[i]
                    z[r] += w
                    z[r-1] -= w
                    z[r+1] -= w
                # Folded states are valid down to the preceding phase boundary.
                slack = m-bounds[i-1] if folded else w
                return (*z, slack)

            intercept, slopes = affine_coefficients(coordinates)
            forms = [str(c) + "".join(f"{row[j]:+d}*{v}" for v, row in zip("xyw", slopes) if row[j])
                     for j, c in enumerate(intercept)]
            guards = ["x>=0", "y>=0", "w>=0", forms[-1]+">=0"]
            guards.extend(f"{z}={f}" for z, f in zip(Z, forms))
            guards.extend(f"{z}>=0" for z in Z)
            regions.append(inverse.region(Z, "exists (x,y,w : " + " and ".join(guards) + ")"))
    return regions


def reverse_layers():
    from verify_shift4_capture import InverseMaps
    from verify_shift7_targets import FAMILIES
    inverse = InverseMaps(1, shift=7, domains=odd_carry_domains)
    forget = inverse.forward_map(["0"]*10, [])
    phases = return_regions(inverse)
    for name, params, guard, mass, coords in FAMILIES[:2]:
        guard += f" and {mass}>=24"
        if params == "k":
            guard += " and a=0"
        root = inverse.region(coords, guard)
        def check_disjoint(layer, depth):
            for phase_id, region in enumerate(phases):
                shared = inverse.set_intersect(inverse.set_copy(layer), inverse.set_copy(region))
                empty = inverse.empty(shared)
                inverse.set_free(shared)
                if not empty:
                    raise ArithmeticError(f"return region {phase_id} meets {name} at depth {depth}")

        check_disjoint(root, 0)
        seen = inverse.set_copy(root)
        expected = inverse.set_apply(inverse.set_copy(root), inverse.map_copy(forget))
        frontier = root
        limit = 2 if name == "cone" else 3
        for depth in range(1, limit+1):
            prior = inverse.pred(frontier)
            inverse.set_free(frontier)
            frontier = inverse.set_coalesce(inverse.set_subtract(prior, inverse.set_copy(seen)))
            seen = inverse.set_coalesce(inverse.set_union(seen, inverse.set_copy(frontier)))
            check_disjoint(frontier, depth)
            actual = inverse.set_apply(inverse.set_copy(frontier), inverse.map_copy(forget))
            inverse.equal(actual, expected, f"some {name} parameter has no layer {depth}")
            inverse.set_free(actual)
        inverse.set_free(seen)
        inverse.set_free(frontier)
        inverse.set_free(expected)
        print(f"PASS. Every eligible {name} parameter has nonempty strict inverse layers 1 through {limit}.",
              flush=True)
        print(f"PASS. All three return phases and their adjacent changes miss {name} layers 0 through {limit}.",
              flush=True)
    for region in phases:
        inverse.set_free(region)
    inverse.map_free(forget)
    inverse.close()


def print_rule(n):
    M, L, B, h, g = scale(n)
    # q^h and the final integer can be too large even to write their exponents.
    # Print the exact parameters for the factored expression without expanding them.
    print(f"width={n}  M={M}  L={L}  B={B}  h={h}  g={g}")
    print("Read coefficient B^(2h+1)-1-g in (C(X) D(X^B))^((B^(2h)-1)/(B^2-1)) R(X^(B^(2h))) over F_2.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--layers", action="store_true", help="rebuild the exact unbounded backward layers with libisl")
    mode.add_argument("--width", type=int, help="evaluate capture and emit the exact coefficient parameters")
    args = parser.parse_args()
    if args.layers:
        reverse_layers()
    elif args.width is not None:
        try:
            print_rule(args.width)
            family, value = evaluate(args.width)
            if family:
                print(f"capture=1  target={family}  gap_steps_from_fourth={value}")
            else:
                print(f"capture=0  period={value}")
        except ValueError as error:
            parser.error(str(error))
    else:
        audit_geometry()
        check_small_relations()
        check_decimal_coefficient()
        check_decimal()

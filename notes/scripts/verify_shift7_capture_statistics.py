"""Verify notes/shift7-capture-statistics.md.

Default run (about a minute):
  * the run-length gap map agrees with literal shift-7 Kaprekar arithmetic along whole orbits;
  * the committed near-miss table matches a fresh recomputation at widths 49-601 and 1,275, and
    the archived census at all 5,977 widths from 49 to 12,001;
  * a width has a state on a fixed-point entrance exactly when it is captured;
  * the random-map tests, near-miss predictions, fake-target calibration, scaling fits and tail
    estimate reproduce the numbers quoted in the note.
--full also rebuilds both data files with shift7_near_miss.c (about six minutes) and requires
byte-identical output.
"""
import argparse
import csv
import itertools
import math
import statistics
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_descending_runs import literal_step

DATA = HERE.parent / "data"
TABLE = DATA / "shift7-near-miss.csv"
OFFSETS = DATA / "shift7-near-miss-offsets.csv"
CENSUS = DATA / "shift7-merged-orbits.csv"
CAPTURES = {87: ("W", 4), 119: ("cone", 0, 10), 339: ("cone", 10, 34), 1275: ("cone", 7, 127)}
KS = (0, 1, 2, 3, 5, 8, 12)
BANDS = ((49, 400), (400, 1300), (1300, 4000), (4000, 12002))


def require(condition, message):
    if not condition:
        raise SystemExit("FAIL: " + message)
    print("ok    " + message)


def near(value, want, tol, label):
    require(abs(value - want) <= tol, f"{label}: {value:.4g} (note {want}, tolerance {tol})")


# ---------------------------------------------------------------- gap map and orbit

def step(z, m):
    """One shift-7 step on gap counts at odd width 2m+1 (same column rule as the C scanner)."""
    hist = [0] * 10

    def run(u, length, q):
        while length:
            t = u + q
            nq = (t >= 10) - (t < 0)
            digit = t - 10 * nq
            if nq == q:
                hist[digit] += length
                return q
            hist[digit] += 1
            q = nq
            length -= 1
        return q

    q = 0
    for d in range(9, -1, -1):
        if z[d]:
            q = run(7 - d, z[d], q)
    q = run(7, 1, q)
    for d in range(10):
        if z[d]:
            q = run(7 + d, z[d], q)
    out = [0] * 10
    lo, hi, cl, ch, left = 0, 9, hist[0], hist[9], m
    while left:
        while not cl:
            lo += 1
            cl = hist[lo]
        while not ch:
            hi -= 1
            ch = hist[hi]
        k = min(cl, ch, left)
        out[hi - lo] += k
        cl -= k
        ch -= k
        left -= k
    return tuple(out)


def fourth_state(m):
    return (6, m - 23, 4, 2, 3, 2, 2, 2, 0, 2)


def orbit(m):
    z, seen, seq = fourth_state(m), {}, []
    while z not in seen:
        seen[z] = len(seq)
        seq.append(z)
        z = step(z, m)
    return seq, seen[z], len(seq) - seen[z]


def gaps(word):
    s, z = sorted(word), [0] * 10
    for i in range(len(s) // 2):
        z[int(s[-1 - i]) - int(s[i])] += 1
    return tuple(z)


def two_p(n):
    m = n // 2
    return str(2 * (10**m - 1) // 9 * (10**(n - m) - 1)).zfill(n)


def literal_agrees(n):
    """Literal words from 2P_n: the fourth gaps are g(m), and every later gap state matches T."""
    m, x = n // 2, two_p(n)
    for _ in range(4):
        x = literal_step(x, 7)
    seq, mu, _ = orbit(m)
    if gaps(x) != seq[0]:
        return False
    for z in seq[1:] + [seq[mu]]:
        x = literal_step(x, 7)
        if gaps(x) != z:
            return False
    return True


def mirror(z):
    return [z[i] + z[9 - i] for i in range(5)]


def cone_defect(z):
    s0, s1, s2, s3, s4 = mirror(z)
    if s0 < 2 or s4 < max(1, 2 * (s0 - 2)):
        return None
    return (s3 - s2 - 2, s3 - s4 - 4, s1 - 2 * s2 + 2 * s0 - 1)


def w_defect(z):
    s0, s1, s2, s3, s4 = mirror(z)
    if s0 < 3:
        return None
    return (s1 - s2, s3 - s4, s3 - s2 - 1, s1 - 2 * s0 + 1)


def table_row(n):
    seq, mu, lam = orbit(n // 2)
    cone, wcount = [0] * 7, [0] * 7
    for z in seq:
        if z[3] and z[6] and z[9]:
            for defect, acc in ((cone_defect(z), cone), (w_defect(z), wcount)):
                if defect is not None:
                    r = max(map(abs, defect))
                    for j, k in enumerate(KS):
                        acc[j] += r <= k
    return [n, mu - 1, lam, mu + lam] + cone + wcount


# ---------------------------------------------------------------- statistics helpers

def ks_distance(sample, cdf):
    xs = sorted(sample)
    size = len(xs)
    return max(max((i + 1) / size - cdf(x), cdf(x) - i / size) for i, x in enumerate(xs))


def estimate(row, k, part="both"):
    j = KS.index(k)
    cone, wc = row[4:11], row[11:18]
    c = (cone[j] - cone[0]) / ((2 * k + 1)**3 - 1)
    w = (wc[j] - wc[0]) / ((2 * k + 1)**4 - 1)
    return {"cone": c, "W": w, "both": c + w}[part]


def weighted_fit(points):
    """Least squares of log y on log x with weights: returns slope, coefficient."""
    sw = sum(w for _, _, w in points)
    mx = sum(math.log(x) * w for x, _, w in points) / sw
    my = sum(math.log(y) * w for _, y, w in points) / sw
    slope = (sum(w * (math.log(x) - mx) * (math.log(y) - my) for x, y, w in points)
             / sum(w * (math.log(x) - mx)**2 for x, _, w in points))
    return slope, math.exp(my - slope * mx)


def binned(rows, value):
    """Weighted means of value(row) in bins of 3 ln m; sampled rows above 12,001 weigh 25."""
    bins = {}
    for r in rows:
        m = r[0] // 2
        bins.setdefault(int(3 * math.log(m)), []).append((m, value(r), 25 if r[0] > 12001 else 1))
    out = []
    for b in sorted(bins):
        v = bins[b]
        sw = sum(w for *_, w in v)
        mm = math.exp(sum(math.log(m) * w for m, _, w in v) / sw)
        out.append((mm, sum(x * w for _, x, w in v) / sw, len(v)))
    return out


# ---------------------------------------------------------------- checks

def check_dynamics(rows):
    widths = list(range(49, 202, 2)) + [339, 1275]
    require(all(literal_agrees(n) for n in widths),
            f"literal arithmetic from 2P_n reaches g(m) in four steps and then matches the gap map "
            f"for whole orbits at {len(widths)} widths (49-201, 339, 1,275)")
    by_width = {r[0]: r for r in rows}
    fresh = list(range(49, 602, 2)) + [1275]
    require(all(table_row(n) == by_width[n] for n in fresh),
            f"fresh recomputation matches the committed near-miss table at {len(fresh)} widths")
    census = {int(r["width"]): (int(r["steps_from_merger"]), int(r["period"]))
              for r in csv.DictReader(open(CENSUS))}
    low = [r for r in rows if r[0] <= 12001]
    high = [r for r in rows if r[0] > 12001]
    require([r[0] for r in low] == list(range(49, 12002, 2))
            and [r[0] for r in high] == list(range(12003, 40002, 50)),
            "table covers every odd width 49-12,001 and every 25th odd width from 12,003 to 40,001")
    require(all(census[r[0]] == (r[1], r[2]) for r in low),
            "steps from merger and period agree with the archived census at all 5,977 widths")
    require(all((r[4] + r[11] > 0) == (r[2] == 1) for r in rows)
            and {r[0] for r in rows if r[2] == 1} == set(CAPTURES)
            and all((r[11] > 0) == (CAPTURES[r[0]][0] == "W") for r in rows if r[2] == 1),
            "an entrance state occurs exactly at the captured widths 87 (W), 119, 339, 1,275 (cone)")


def check_captures():
    print("\nfinal approach (mirror sums relative to the root; + marks z3, z6, z9 > 0):")
    approach = {}
    for n, root in CAPTURES.items():
        seq, mu, lam = orbit(n // 2)
        r = seq[mu]
        s_r = mirror(r)
        if root[0] == "W":
            j = root[1]
            want = (j - 1, 2, 2 * j, 1, 2 * j + 1, 1, 2 * j + 1, 1, 2 * j - 1, 2)
        else:
            a, b = root[1:]
            want = (a, b - 2 * a + 1, b, 4, 2 * a, b - 2 * a, b, 2, b, 2)
        require(lam == 1 and r == want, f"{n} reaches {root[0]}({','.join(map(str, root[1:]))}) after {mu - 1} steps "
                                        f"from the merger")
        path = []
        for z in seq[max(0, mu - 4):mu]:
            off = tuple(x - y for x, y in zip(mirror(z), s_r))
            path.append((off, bool(z[3] and z[6] and z[9])))
        approach[n] = path
        print(f"   {n:5d}: " + "  ->  ".join(f"{o}{'+' if p else ''}" for o, p in path) + "  ->  root")
    require(approach[339][-3:] == approach[1275][-3:],
            "339 and 1,275 share their last three pre-root offsets")
    return approach


def check_random_map(rows):
    low = [r for r in rows if r[0] <= 12001]
    d = ks_distance([r[2] / r[3] for r in low], lambda x: x)
    crit = 1.358 / math.sqrt(len(low))
    near(d, 0.0079, 0.0003, f"KS distance of period/rho from uniform over {len(low)} widths")
    require(d < crit, f"below the 5% critical value {crit:.4f}")
    rho = [r[3] for r in low]
    norm = []
    for i, r in enumerate(low):
        if r[0] >= 401:
            window = rho[max(0, i - 100):i + 101]
            norm.append(r[3] / (sum(window) / len(window)))
    rayleigh = lambda x: 1 - math.exp(-math.pi * x * x / 4)
    d = ks_distance(norm, rayleigh)
    crit = 1.358 / math.sqrt(len(norm))
    near(d, 0.0113, 0.0003, f"KS distance of rho/local mean from Rayleigh over {len(norm)} widths")
    require(d < crit, f"below the 5% critical value {crit:.4f}")
    de = ks_distance(norm, lambda x: 1 - math.exp(-x))
    near(de, 0.220, 0.002, "KS distance of the same sample from an exponential")
    q = statistics.quantiles(norm, n=100)
    rq = lambda p: math.sqrt(-4 * math.log(1 - p) / math.pi)
    print(f"      quantiles 0.5/0.9/0.99: observed {q[49]:.3f}/{q[89]:.3f}/{q[98]:.3f}, "
          f"Rayleigh {rq(.5):.3f}/{rq(.9):.3f}/{rq(.99):.3f}")
    require(all(abs(q[i] / rq(p) - 1) < 0.03 for i, p in ((49, .5), (89, .9), (98, .99))),
            "quantiles within 3% of Rayleigh")


def check_predictions(rows):
    low = [r for r in rows if r[0] <= 12001]
    observed = [sum(lo <= n < hi for n in CAPTURES) for lo, hi in BANDS]
    print("\nexpected captures per band (cone + W) for shell radii 2, 3, 5; observed:")
    totals = {}
    for k in (2, 3, 5):
        per = [sum(estimate(r, k) for r in low if lo <= r[0] < hi) for lo, hi in BANDS]
        cone = sum(estimate(r, k, "cone") for r in low)
        totals[k] = (sum(per), cone)
        print(f"   k={k}: " + "  ".join(f"{p:.2f}" for p in per)
              + f"   total {sum(per):.2f} (cone {cone:.2f}, W {sum(per) - cone:.2f})")
    print("   observed: " + "  ".join(map(str, observed)))
    near(totals[2][0], 4.01, 0.01, "expected captures 49-12,001, k=2")
    near(totals[3][0], 3.71, 0.01, "expected captures 49-12,001, k=3")
    near(totals[5][0], 3.71, 0.01, "expected captures 49-12,001, k=5")
    high = [r for r in rows if r[0] > 12001]
    gap = {k: 25 * sum(estimate(r, k) for r in high) for k in (2, 5, 8)}
    print("   12,003-40,001 from the 1-in-25 sample: "
          + ", ".join(f"k={k} {v:.2f}" for k, v in gap.items()) + "; observed 0 (census)")
    require(all(0.25 <= v <= 0.45 for v in gap.values()) and all(r[2] > 1 for r in high),
            "0.25-0.45 captures expected in 12,003-40,001 and none in the sample")
    return totals


def check_calibration(rows):
    visits, hit = {}, {}
    band_shell = [0, 0, 0, 0]
    for r in csv.DictReader(open(OFFSETS)):
        d = (int(r["d1"]), int(r["d2"]), int(r["d3"]))
        visits[d] = visits.get(d, 0) + int(r["visits"])
        hit[d] = hit.get(d, 0) + int(r["widths_hit"])
        if 0 < max(map(abs, d)) <= 2:
            band_shell[int(r["band"])] += int(r["visits"])
    low = [r for r in rows if r[0] <= 12001]
    from_table = [sum(r[6] - r[4] for r in low if lo <= r[0] < hi) for lo, hi in BANDS]
    require(band_shell == from_table, "offset histogram and near-miss table agree on every band")

    def shell(c):
        return [tuple(a + b for a, b in zip(c, e))
                for e in itertools.product(range(-2, 3), repeat=3) if any(e)]

    fakes = [d for d in itertools.product(range(-2, 3), repeat=3) if any(d)]
    pred = [sum(visits[x] for x in shell(d)) / 124 for d in fakes]
    for name, obs in (("visits", visits), ("widths", hit)):
        o = [obs[d] for d in fakes]
        ratio = sum(o) / sum(pred)
        chi2 = sum((a - p)**2 / p for a, p in zip(o, pred))
        quart = statistics.quantiles([a / p for a, p in zip(o, pred)], n=4)
        print(f"      fake targets ({name}): observed {sum(o)}, predicted {sum(pred):.1f}, "
              f"ratio {ratio:.3f}, chi2 {chi2:.1f}/124, quartiles "
              + "/".join(f"{x:.2f}" for x in quart))
        if name == "widths":
            near(ratio, 0.972, 0.002, "observed/predicted widths over 124 fake cone targets")
            near(chi2, 544.2, 0.5, "chi-square of the fake-target counts")
    true_pred = sum(visits[x] for x in shell((0, 0, 0))) / 124
    near(true_pred, 3.71, 0.005, "same estimator at the true cone target (3 captures observed)")


def check_scaling(rows):
    rho_bins = [(m, v, c) for m, v, c in binned(rows, lambda r: r[3]) if m > 250 and c >= 10]
    g, cg = weighted_fit([(m, v, 1) for m, v, _ in rho_bins])
    near(g, 1.199, 0.002, f"mean rho ~ {cg:.2f} m^g for m > 250: g")
    near_bins = binned(rows, lambda r: r[10] - r[4])
    dens = [(m, v / rv / (25**3 - 1), 1) for (m, v, c), (_, rv, _) in zip(near_bins, binned(rows, lambda r: r[3]))
            if m > 250 and c >= 10 and v > 0]
    b, cb = weighted_fit(dens)
    near(b, -2.619, 0.003, f"near-target visits per state per lattice point ~ {cb:.2f} m^b: b")
    alphas = {}
    for k in (5, 8, 12):
        pts = [(m, v, c) for m, v, c in binned(rows, lambda r, k=k: estimate(r, k))
               if m >= 300 and c >= 10 and v > 0]
        slope, coef = weighted_fit(pts)
        alphas[k] = (-slope, coef)
    print("      expected captures per width ~ A m^-alpha: "
          + ", ".join(f"k={k} alpha {a:.3f} A {c:.3g}" for k, (a, c) in alphas.items()))
    require(all(1.38 <= a <= 1.50 for a, _ in alphas.values()), "alpha between 1.38 and 1.50")
    tails = {}
    for k, (a, c) in alphas.items():
        tails[k] = c * 20001**(1 - a) / (a - 1)
    print("      expected captures beyond 40,001: "
          + ", ".join(f"k={k} {t:.2f} (P>=1 {1 - math.exp(-t):.2f})" for k, t in tails.items()))
    alt = -(g + b)
    tails["product"] = cg * cb * 20001**(1 - alt) / (alt - 1)
    print(f"      product of the two fits: alpha {alt:.3f}, expected beyond 40,001 {tails['product']:.2f} "
          f"(P>=1 {1 - math.exp(-tails['product']):.2f})")
    require(all(0.28 <= t <= 0.42 for t in tails.values()), "every tail estimate between 0.28 and 0.42")
    fits = dict(alphas)
    fits["product"] = (alt, cg * cb)
    for k, (a, c) in fits.items():
        window = c * (20001**(1 - a) - 100001**(1 - a)) / (a - 1)
        print(f"      {k}: half of the tail lies beyond n = {2 * 20001 * 2**(1 / (a - 1)):,.0f}; "
              f"expected in 40,003-200,001: {window:.2f}")


def check_full_rebuild():
    with tempfile.TemporaryDirectory() as tmp:
        exe = Path(tmp) / "nm"
        subprocess.run(["gcc", "-O2", "-o", str(exe), str(HERE / "shift7_near_miss.c")], check=True)
        out = subprocess.run([str(exe), "table", "49", "12001", "1"], check=True,
                             capture_output=True, text=True).stdout
        out += "".join(subprocess.run([str(exe), "table", "12003", "40001", "25"], check=True,
                                      capture_output=True, text=True).stdout.splitlines(True)[1:])
        require(out == TABLE.read_text(), "C scanner reproduces shift7-near-miss.csv byte for byte")
        off = subprocess.run([str(exe), "offsets", "49", "12001"], check=True,
                             capture_output=True, text=True).stdout
        require(off == OFFSETS.read_text(), "C scanner reproduces shift7-near-miss-offsets.csv")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--full", action="store_true", help="also rebuild both data files from C")
    args = parser.parse_args()
    rows = [list(map(int, r)) for r in list(csv.reader(open(TABLE)))[1:]]
    check_dynamics(rows)
    check_captures()
    print()
    check_random_map(rows)
    check_predictions(rows)
    print()
    check_calibration(rows)
    check_scaling(rows)
    if args.full:
        check_full_rebuild()
    print("\nall checks passed")


if __name__ == "__main__":
    main()

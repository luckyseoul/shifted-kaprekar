"""Render the three figures in the structural-maps note. Requires Matplotlib."""

import csv
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.collections import LineCollection
from matplotlib.lines import Line2D
from matplotlib.patches import Rectangle

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from structural_maps import DATA, OrbitGraph, agreement_sites, cases, read_digits, sequence_trace, spiral

FIGURES = HERE.parent / "figures"
INK, MUTED, GRID = "#192e3b", "#475e68", "#d6e0e1"
TEAL, PATH, ORANGE, LIGHT = "#19776f", "#235b94", "#b54812", "#9cb7bb"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 10, "text.color": INK,
                     "axes.labelcolor": MUTED, "xtick.color": MUTED, "ytick.color": MUTED,
                     "axes.edgecolor": "#a6b5b9", "axes.spines.top": False, "axes.spines.right": False,
                     "axes.titlesize": 13, "axes.titleweight": "bold", "axes.titlecolor": INK,
                     "axes.titlelocation": "left", "axes.titlepad": 12, "pdf.fonttype": 42})


def heading(fig, title, subtitle):
    fig.text(.065, .937, title, fontsize=21, weight="bold", color=INK)
    fig.text(.065, .882, subtitle, fontsize=10.5, color=MUTED)


def marker(ax, xy, kind):
    style = {"first": ("o", 66, "white", PATH), "gateway": ("D", 73, ORANGE, "white"),
             "root": ("*", 225, INK, "white")}
    shape, size, fill, edge = style[kind]
    ax.scatter(*xy, marker=shape, s=size, c=fill, edgecolors=edge, linewidths=1.25, zorder=7)


def trajectory(ax, coords, path):
    xs, ys = zip(*coords)
    ax.scatter(xs, ys, s=12, color=LIGHT, zorder=2)
    points = [coords[i] for i in path]
    ax.plot(*zip(*points), color=PATH, alpha=.70, linewidth=1.15, zorder=3)
    for i in (1, 6, 12, 17):
        (x, y), (u, v) = points[i:i+2]
        ax.annotate("", (.45*x+.55*u, .45*y+.55*v), (.55*x+.45*u, .55*y+.45*v),
                    arrowprops={"arrowstyle": "-|>", "color": PATH, "lw": 1, "mutation_scale": 10},
                    zorder=4)
    for i, kind in ((0, "first"), (-2, "gateway"), (-1, "root")):
        marker(ax, points[i], kind)


def orbit_map(g):
    fig, (left, right) = plt.subplots(1, 2, figsize=(11.4, 6.75))
    fig.subplots_adjust(left=.085, right=.97, bottom=.205, top=.765, wspace=.29)
    heading(fig, "One seven-digit orbit in two coordinate systems",
            "All 219 possible first outputs are shown. The blue path follows the 22-step start 1000000.")
    path = g.witness_path()
    left.set_title("Ulam square spiral")
    extent = 1620
    for slope in (-1, 1):
        left.plot([-extent, extent], [-slope*extent, slope*extent], color=GRID, ls="--", lw=.8)
    trajectory(left, [spiral(n) for n in g.values], path)
    left.set(xlim=(-extent, extent), ylim=(-extent, extent), xlabel="Spiral x", ylabel="Spiral y",
             xticks=[-1500, -750, 0, 750, 1500], yticks=[-1500, -750, 0, 750, 1500], aspect="equal")
    right.set_title("Paired differences and their reversal")
    for k in range(10):
        d = 99*k
        right.plot([d, 999], [0, 999-d], color=GRID, lw=.9)
    trajectory(right, list(zip(g.words, g.reversals)), path)
    right.set(xlim=(-35, 1035), ylim=(-35, 1035), xlabel="Paired differences, read forwards",
              ylabel="Same digits, read backwards", xticks=[0, 250, 500, 750, 1000],
              yticks=[0, 250, 500, 750, 1000], aspect="equal")
    keys = [("o", LIGHT, LIGHT, "Possible output"), ("o", "white", PATH, "First output  5444443"),
            ("D", ORANGE, "white", "Last before root  4083975"), ("*", INK, "white", "Fixed point  3974085")]
    handles = [Line2D([], [], ls="", marker=k, mfc=f, mec=e, ms=12 if k=="*" else 7, label=l)
               for k, f, e, l in keys]
    fig.legend(handles=handles, loc="lower center", bbox_to_anchor=(.5, .064), ncol=4,
               frameon=False, fontsize=9, handletextpad=.35, columnspacing=1.5)
    fig.text(.5, .033, "The right-hand diagonals have offsets 0, 99, 198, …, 891. Every output lies on one.",
             ha="center", fontsize=10, color=MUTED)
    return fig


def basin_map(g, rows):
    fig, (tree, bars) = plt.subplots(1, 2, figsize=(11.4, 6.75), gridspec_kw={"width_ratios": [1.2, 1]})
    fig.subplots_adjust(left=.075, right=.96, bottom=.205, top=.765, wspace=.44)
    heading(fig, "Where the paths meet before the fixed point",
            "The tree counts distinct one-step outputs. The bars count every permitted starting number once.")
    children = [[] for _ in g.values]
    for i, nxt in enumerate(g.next):
        if i != g.root:
            children[nxt].append(i)
    ypos = {}
    leaves = 0

    def place(i):
        nonlocal leaves
        if children[i]:
            ys = [place(j) for j in sorted(children[i], key=g.words.__getitem__)]
            ypos[i] = (min(ys)+max(ys))/2
        else:
            ypos[i] = leaves
            leaves += 1
        return ypos[i]

    place(g.root)
    coords = [(-d, ypos[i]) for i, d in enumerate(g.depth)]
    tree.set_title("Seven digits, shift 4")
    segments = [[coords[i], coords[j]] for i, j in enumerate(g.next) if i != j]
    tree.add_collection(LineCollection(segments, colors=LIGHT, linewidths=.85))
    tree.scatter(*zip(*coords), s=7, color=TEAL, zorder=2)
    path = g.witness_path()
    tree.plot(*zip(*(coords[i] for i in path)), color=PATH, lw=1.9, zorder=4)
    marker(tree, coords[path[-2]], "gateway")
    marker(tree, coords[g.root], "root")
    tree.set(xlim=(-22, 1), ylim=(-4, leaves+3), yticks=[], xticks=[-21,-16,-12,-8,-4,0],
             xticklabels=[21,16,12,8,4,0], xlabel="Steps remaining to the fixed point")
    tree.spines["left"].set_visible(False)
    bars.set_title("Share using the leading predecessor")
    labs = ["495  ·  classical", "6174  ·  classical", "7 digits  ·  shift 4",
            "13 digits  ·  shift 7", "22 digits  ·  shift 7"]
    for i, row in enumerate(rows[:5]):
        pct = 100*int(row["gateway_starts"])/int(row["population"])
        bars.barh(i, 100, height=.48, color="#eef2f1")
        bars.barh(i, pct, height=.48, color="#708b94" if i < 2 else TEAL)
        bars.text(pct-1.7, i, f"{pct:.2f}%", va="center", ha="right", color="white", weight="bold", fontsize=9.5)
    bars.set(yticks=range(5), yticklabels=labs, xlim=(0, 100), ylim=(4.7, -.7),
             xticks=[0,25,50,75,100], xlabel="Percent of all non-repdigit starts")
    bars.spines["left"].set_visible(False)
    bars.tick_params(axis="y", length=0, pad=5)
    fig.text(.065, .071, "At seven digits, 9,726,781 of 9,999,990 starts pass through 4083975 immediately before 3974085.",
             fontsize=10.5, color=INK)
    fig.text(.065, .033, "The blue path is the same 22-step witness as on the preceding map. The tree begins after its first subtraction and shift.",
             fontsize=9.3, color=MUTED)
    return fig


def agreement_map():
    fig = plt.figure(figsize=(11.4, 6.75))
    grid = fig.add_gridspec(3, 2, left=.085, right=.95, bottom=.206, top=.766, wspace=.37, hspace=.4,
                            width_ratios=[1, 1.16])
    board = fig.add_subplot(grid[:, 0])
    heading(fig, "Where five-digit shift sequences first agree",
            "Start with all 99,990 non-repdigits. At each step, apply the same chosen shift digit to every surviving value.")
    board.set_title("Possible sites of first agreement")
    sites, _ = agreement_sites(tuple(range(10)))
    palette = {8:"#baddd4", 9:"#78b5a6", 10:"#3c847c", 11:"#245c64"}
    for h in range(1, 10):
        for l in range(h+1):
            steps = sites.get(10*h+l)
            board.add_patch(Rectangle((h-.5,l-.5), 1, 1, fc=palette.get(steps, "#e8edec"),
                                      ec="white", lw=1.25))
            if steps:
                board.text(h, l, str(steps), ha="center", va="center", weight="bold",
                           color="white" if steps >= 10 else INK, fontsize=9.4)
    board.set(xlim=(.4, 9.6), ylim=(-.6, 9.6), xticks=range(1,10), yticks=range(10),
              xlabel="Outer digit difference", ylabel="Inner digit difference", aspect="equal")
    streams = read_digits()
    for i, (name, label, color) in enumerate([("pi", "π", PATH), ("e", "e", ORANGE), ("phi", "φ", TEAL)]):
        ax = fig.add_subplot(grid[i,1])
        counts, gap, number = sequence_trace(streams[name][1])
        last = len(counts)-1
        ax.step(range(1, last+1), counts[1:], where="post", color=color, lw=1.9)
        ax.scatter(last, 1, s=42, color=color, zorder=5, ec="white", linewidths=.75)
        ax.text(.99, .66, f"{label}   step {last}  ·  {number:05d}", transform=ax.transAxes,
                ha="right", color=color, weight="bold", fontsize=10.3)
        ax.set(yscale="log", xlim=(0,82), ylim=(.63,75), yticks=[1,10,54], yticklabels=["1","10","54"],
               xticks=[1,20,40,60,79])
        ax.grid(axis="y", color=GRID, lw=.6)
        ax.minorticks_off()
        if i == 0:
            ax.set_title("Distinct numeric outputs remaining")
        if i < 2:
            ax.tick_params(labelbottom=False)
        else:
            ax.set_xlabel("Fractional decimal digits applied")
    fig.text(.065, .072, "A numbered cell gives the fewest shifts needed for first agreement there. Gray cells can occur during an orbit.",
             fontsize=10.1, color=INK)
    fig.text(.065, .033, "Exactly 24 of 54 cells can first synchronize a schedule using digits 0–9. The last shift then determines the common number.",
             fontsize=9.4, color=MUTED)
    return fig


def main():
    FIGURES.mkdir(parents=True, exist_ok=True)
    with (DATA/"structural-map-census.csv").open() as file:
        rows = list(csv.DictReader(file))
    g = OrbitGraph(list(cases())[2])
    figures = [("kaprekar-orbit-maps", orbit_map(g)), ("kaprekar-basin-maps", basin_map(g, rows)),
               ("kaprekar-agreement-maps", agreement_map())]
    metadata = {"Title":"Kaprekar structural maps", "CreationDate": None, "ModDate": None}
    with PdfPages(FIGURES/"kaprekar-structural-maps.pdf", metadata=metadata) as pdf:
        for name, fig in figures:
            fig.savefig(FIGURES/(name+".png"), dpi=145, facecolor="white")
            pdf.savefig(fig, facecolor="white")
            plt.close(fig)


if __name__ == "__main__":
    main()

# Structural maps of Kaprekar constants and their orbits

Three coordinate systems answer different questions about a Kaprekar orbit. A plot of paired digit differences shows exactly which outputs are possible. A tree of predecessors shows where starts merge. A five-digit map records where a sequence of changing shifts can first bring every start to the same number. [Three-page figure PDF](figures/kaprekar-structural-maps.pdf) · [Exact counts for twelve fixed maps](data/structural-map-census.csv)

## A square spiral and a digit-reversal map

![The 22-step seven-digit orbit drawn on a square spiral and on its ten exact digit-reversal diagonals](figures/kaprekar-orbit-maps.png)

Let $K_n$ be the ordinary descending-minus-ascending subtraction on $n$ padded decimal digits. Write $m=\lfloor n/2\rfloor$ and $B=10^{n-m}$. Pair the largest digit with the smallest, the second largest with the second smallest, and so on. Their differences form a descending word $a$ of length $m$. Let $r$ be the numeric value of its reversal, retaining zeros when reading the word.

Pairing equal powers from opposite ends of the subtraction gives $K_n=Ba-r$. Given a one-step output $y$ under a fixed offset $A$, set $s=(y-A)\bmod 10^n$. Since $0\leq r<B$, its coordinates are uniquely recoverable as $a=\lceil s/B\rceil$ and $r=Ba-s$. Every descending gap word occurs by appending $n-m$ zeros to it and using that string as the input. For the non-repdigit domain, omit just the all-zero word.

**The diagonal through $(a,r)$ is labeled by an ordinary half-width subtraction.** Its offset is $a-r=K_m(a)$ because $a$ is already sorted. All width-$m$ subtractions occur this way, since sorting their inputs preserves the subtraction. There are exactly $\binom{\lfloor n/4\rfloor+9}{9}$ offsets, one per descending word of $\lfloor n/4\rfloor$ paired differences. Distinct such words give distinct subtractions by the same inverse formula. A nonzero constant word still realizes offset zero. The resulting point set depends only on the width and domain. Changing the shift changes the arrows between the points.

| Width and shift | Fixed point | Its gap word $a$ | Its coordinate $r$ | Occupied diagonals |
|---|---|---|---|---:|
| 3, classical | 495 | 5 | 5 | 1 |
| 4, classical | 6174 | 62 | 26 | 10 |
| 7, shift 4 | 3974085 | 953 | 359 | 10 |
| 13, shift 7 | 7642097543088 | 986432 | 234689 | 220 |
| 22, shift 7 | 7654332108776443220988 | 98765543310 | 01334556789 | 2,002 |

At width seven, $a-r=99(d_1-d_3)$ for $a=d_1d_2d_3$. This gives all ten lines in the plot. The blue path can cross lines at successive steps. Its movements between them depend on the digits inside each word.

There are exact links between the fixed points. At width seven, $953-359=594$, the most common last stop before the classical 495. At width thirteen, the gaps of 986432 form 752, and $752-257=495$. At width twenty-two, the gaps of 98765543310 form 97431, and $97431-13479=83952$. These are successive measurements of a single endpoint. The 83952 subtraction also appears in actual five-digit trajectories below. Exactly 4,900 of 167,959 nonzero width-22 gap words give the same nested gap pair 84 as this root.

**Ulam check.** Place 1 at the center, 2 to the right and 3 above 2. The classical step **8532 → 6174** runs exactly along a 45° spiral diagonal, from $(-46,-21)$ to $(-28,-39)$. Among all unordered pairs of distinct one-step outputs at widths 7, 13 and 22, respectively 21, 27 and 1 pairs share a 45° diagonal. None involves a shifted fixed point. Across all 173,179 directed transitions between distinct one-step outputs at those three widths, **zero** join points on the same 45° diagonal. Holding the sources fixed and shuffling observed destinations within groups of equal residue modulo 9 and equal first padded digit gives an expected **0.0323** such transitions in total. The observed zero is compatible with this sparse baseline. [Ulam's original prime-spiral question, MacTutor](https://mathshistory.st-andrews.ac.uk/Extras/Ulam_spiral/)

## A single predecessor carries most starts

![All seven-digit one-step outputs arranged by remaining iteration count, beside the proportion of starts using each map's leading predecessor](figures/kaprekar-basin-maps.png)

| Fixed point | Most frequent number immediately before first arrival | Share of all non-repdigit starts |
|---|---|---:|
| 495 | 594 | 84.95% |
| 6174 | 4176 | 37.01% |
| 3974085 | 4083975 | 97.27% |
| 7642097543088 | 7542087643098 | 94.17% |
| 7654332108776443220988 | 7644332098776543221088 | 98.98% |

All five leading predecessors are permutations of their fixed points. Every permutation shares the same sorted subtraction, so it must map directly to the root. The striking feature is how often the orbit chooses **one particular permutation**. At 22 digits that number occurs immediately before first arrival for exactly **9,898,429,350,380,007,513,651** starts. The denominator includes the fixed point itself, which has no step before first arrival. Arbitrary offsets can behave differently. With offset 161803, the leading predecessor of 881776 is 892666.

To count all starts, fix their paired differences $d_i$. If the low and high digits of pair $i$ are $L_i,H_i$, then $H_i=L_i+d_i$ and $L_i\leq L_{i+1}\leq H_i-d_{i+1}$. At odd widths the middle digit ranges from $L_m$ to $H_m$. This lists each sorted input once. Sum $n!/\prod_j h_j!$ for the digit counts $h_j$ and assign that weight to its first numeric image. For a chosen image predecessor $b$, sum the weights over its subtree and add one for the start $b$ itself. A start outside the image can appear just before first arrival only by mapping straight to the root, and then it contributes one for its own value. Thus a predecessor with a nonempty subtree dominates such singleton contributions.

## Where changing shifts first agree

![Twenty-four possible first-agreement sites for five-digit shift schedules, and trajectories driven by the fractional digits of pi, e and phi](figures/kaprekar-agreement-maps.png)

At width five there are 54 nonzero paired-difference words $(h,l)$. Start with all 99,990 non-repdigits and apply a common sequence of repdigit shifts. With shifts 0–9, exactly **24 of the 54** words can supply the subtraction at the first common numeric output. The ten choices for its final shift give **240** distinct first-agreement numbers. With shifts 1–9 the counts are **20** words and **180** numbers. These figures concern the first agreement. A synchronized path can reach other values later.

| Source of shifts | Step of first numeric agreement | Last gap pair | Last subtraction | Final shift digit | First common output |
|---|---:|---|---:|---:|---|
| Fractional digits of π | 37 | (7, 5) | 74943 | 1 | 86054 |
| Fractional digits of φ | 79 | (8, 2) | 81972 | 4 | 26416 |
| Fractional digits of e | 40 | (8, 4) | **83952** | 2 | **06174** |
| Schedule 142563789 | 9 | (8, 4) | **83952** | 9 | **83951** |
| Fractional digits of √3 | 36 | (8, 5) | **84942** | 6 | **51608** |
| Schedule 12153746 | 8 | (8, 5) | **84942** | 6 | **51608** |

For example, the fractional digits of $e$ leave precisely 70738 and 73708 after 39 steps. Both subtract to 83952. Adding 22222 gives 06174 modulo 100000. The constructed nine-step schedule hits that same subtraction and adds 99999. In the square-root example the last shift agrees as well, so both schedules reach the very same number. Each output in the table marks first agreement under its stated schedule. Later digits determine where it goes next.

For completeness, enumerate reachable subsets of the 54 possible subtractions, stopping each path at its first singleton. Every shift takes a set to the union of the individual successors. The next repdigit addition is injective modulo 100000, so a singleton subtraction gives numeric agreement one step later. Breadth-first search visits 214,931 distinct non-singleton subsets for digits 0–9 and 58,807 for digits 1–9. This certifies reachability and the shortest lengths on the figure.

The paired differences also give width-independent equations for fixed points. They isolate the widths 7, 13 and 22 through their digit sums and force the number of central digits in each surviving pairing. [Fixed-point equations and convergence on returns](balanced-fixed-points.md) · [Results for constant-derived shifts](named-constant-shifts.md)

### Reproduction

Run from the repository root. The verifier uses the Python standard library. Rendering the figures also requires Matplotlib.

~~~sh
python3 -I notes/scripts/structural_maps.py
python3 -I notes/scripts/plot_structural_maps.py
~~~

# When a finite Kaprekar orbit is captured

At shift 4, every width from 26 onward has a non-repdigit fixed point that all four prescribed balanced starts miss. At every width from 36 onward one can choose such a fixed point whose entire basin reaches it within three steps. Both thresholds are sharp. At shift 7, two prescribed starts become the same number on step six at every odd width $n\ge49$. Their common trajectory can still be many steps from its eventual cycle.

Use padded decimal strings and $F_{n,c}(x)=(D_n(x)-A_n(x)+cR_n)\bmod 10^n$, with $R_n=(10^n-1)/9$. A basin contains the starting numbers that eventually reach a specified attractor. A repeated numerical state fixes the entire subsequent sequence. For the four balanced probes, put $m=\lfloor n/2\rfloor$, $B=10^{n-m}$ and
$$P_n=(10^m-1)(B-1)/9,\qquad S_n=2P_n+(10^{m-1}-1)(B+1).$$
The probes are $2P_n,8P_n,9P_n,S_n$. [Derivation of the four starts](balance-obstruction.md#four-balanced-starts)

## Shift 4. A complete basin for a two-parameter family

The existing fixed-point family $T_e(a,k)$ has parity $e\in\{0,1\}$, integers $a\ge0$, $k\ge1$, $h=2a+e$, and $s=k+h\ge2$. Its width is $n=10a+6k+5e$. Its paired gap counts, in digit order zero through nine, are
$$r=(a,k,0,0,h,k,0,s-1,1,0).$$
Let $Q(x)$ count the differences between opposite sorted digits. Write $U(z)$ for the numerical result of applying shift 4 to any word with gaps $z$, and let $T(z)=Q(U(z))$. The fixed number in this family is $U(r)$. [Fixed-point construction](structural-analysis.md#sharp-cutoffs-for-shift-4)

**Theorem.** The table gives the largest first hitting time of $U(r)$ among all non-repdigit starting numbers that reach it.

| Parameter range | Sharp maximum, in numerical steps |
|---|---:|
| $a\ge1$, either parity | 3 |
| $e=0,\ a=0,\ k\ge3$ | 3 |
| $e=1,\ a=0,\ k\ge3$ | 7 |
| $e=1,\ a=0,\ k=1$ (width 11) | 13 |
| $e=1,\ a=0,\ k=2$ (width 17) | 10 |
| $e=0,\ a=0,\ k=2$ (width 12) | 36 |

**Fate of the four probes.** All four miss this fixed point throughout the family, with one exception. At width 12 the starts $8P_n,9P_n,S_n$ hit it in 23, 21 and 13 steps respectively. The start $2P_n$ misses. This prediction applies to unbounded widths and permits additional fixed points at the same width.

**Coverage and sharpness.** For widths 26 through 31 respectively take $a=2,1,1,0,0,2$, with $e=n\bmod2$ and $k=(n-10a-5e)/6$. Each gives a basin of depth at most seven that misses all four starts. Adding six to the width increases $k$ by one and preserves the stated conclusions. At width 25 all 293,929 nonzero gap states were checked by literal subtraction and there is no non-repdigit fixed point.

For widths 36 through 41 take $a=3,2,2,1,1,3$. Each row now has $a\ge1$ and numerical depth exactly three, again preserved by adding six digits. At width 35, enumerating all 3,124,549 nonzero gap states gives exactly three non-repdigit fixed points. The family root $T_1(0,5)$ requires seven steps from one start. Five ones followed by thirty zeros take 18 steps to 43222099998865555433331998888766655, and eight ones followed by 27 zeros take 12 steps to 44331099887766554443322109988775545. This rules out every possible three-step basin at width 35. The thresholds refer to properties holding at every subsequent width. Some smaller widths also have them.

The earlier forward-orbit census contains eleven shift-4 widths with a sole non-repdigit fixed point. The all-width family above supplies eight of those roots. Independent reverse enumeration at the other three widths completes the membership check. At width 7 all four reach 3974085. At width 19 only $8P_n$ and $S_n$ reach the fixed point, in nine and five steps. At width 20 all four miss. [Original singleton census](data/balance-obstructions.csv) · [Inverse-basin verifier and word classifier](scripts/verify_shift4_capture.py)

### The entrance test

Four sets of gap vectors give the complete inverse image $T^{-1}(r)$ for every parameter in the theorem. Every row has $z_3=z_6=0$ and $z_4=y$, $z_5=s-y$ for any integer $0\le y\le s$. The table supplies the six remaining counts.

| $(z_0,z_9)$ | $(z_1,z_8)$ | $(z_2,z_7)$ | Integer range |
|---|---|---|---|
| $(x,a+1-x)$ | $(k-1,0)$ | $(s,0)$ | $0\le x\le a$ |
| $(x,a+1-x)$ | $(0,k-1)$ | $(0,s)$ | $1-e\le x\le a$ |
| $(a,0)$ | $(x,k+1-x)$ | $(s-1,0)$ | $0\le x\le k$ |
| $(a,0)$ | $(x,k+1-x)$ | $(0,s-1)$ | $1\le x\le k$ |

The rows are disjoint because $s\ge2$ and the first two rows have a positive $z_9$. Their total size, including $r$, is $(2a+2k+2+e)(s+1)$.

In the three-step parameter range the following gap vector occurs at distance two from $r$. It is the unique such vector except at width 16.
$$D=(a,s-1,s,0,k+1,0,0,0,0,0).$$
Every gap of $D$ is at most 4. Its low and high columns write $4-d$ and $4+d$, which sort back into pairs with difference $2d$. Thus $D$ goes to $(a,0,s-1,0,s,0,0,0,k+1,0)$, the third row with $x=0,y=s$, and then to $r$. At $(e,a,k)=(0,1,1)$ the two additional distance-two states are $(0,0,0,0,i,0,1-i,4,0,3)$ for $i=0,1$. The entire distance-two layer has empty inverse image.

For a starting word, equality with $U(r)$ gives time zero. A different word with gaps $r$ hits in one step. Any other gap vector in the table hits in two. The distance-two gap states hit in three. Every remaining word misses this root. To see why the numerical count gains one step, write its descending gap word as an integer $g$. Removing the shift recovers $K=Bg-\operatorname{rev}_m(g)$ with $0\le\operatorname{rev}_m(g)<B$. Therefore $g=\lceil K/B\rceil$, so distinct gap vectors have distinct numerical images.

At width 43, $a=2,k=3,e=1$. There are exactly **118** captured gap vectors among **14,307,149**. Weighting actual padded decimal starts gives **110,513,782,970,326,704,364,014,470,019,976,080** captured starts out of $10^{43}-10$, about **one in 90.5 million**. A concrete three-step start is `4444222222221111111000000000000000000000000`. The fixed point it reaches is `3222222199988888555444443329999988866666666`. The weighting sums $43!/\prod h_i!$ over the distinct digit histograms realizing each captured gap vector.

### Why the captured portion shrinks

In the three-step range the number of captured gap vectors grows as $\Theta(n^2)$ and the full nonzero gap space has $\binom{m+9}{9}-1=\Theta(n^9)$ states. The fraction under uniform gap sampling is therefore $\Theta(n^{-7})$.

For uniformly chosen decimal words there is also an exponential upper bound. All captured gap vectors in this range have $z_3=0$. In particular, 3 cannot be paired with 6. When both digits are present, the ranks occupied by 3 must be disjoint from the reflection of the ranks occupied by 6 under $i\mapsto n+1-i$ (ranks start at 1). Using $N_J$ for the number of input digits in $J$, this forces either $N_{[0,3]}\le N_{[7,9]}$ or $N_{[6,9]}\le N_{[0,2]}$. Under independent uniform digits each difference is a sum of $n$ variables with probabilities $0.4,0.3,0.3$ for $+1,-1,0$. The exponential moment bound at $\exp(2t)=4/3$ gives probability at most $((3+4\sqrt3)/10)^n$ for a nonpositive sum. The cases with 3 or 6 absent contribute at most $2(9/10)^n$. Thus a uniform non-repdigit start hits the root with probability at most
$$\frac{2((3+4\sqrt3)/10)^n+2(9/10)^n}{1-10^{1-n}}.$$

Both terms in the numerator decrease with $n$, and the denominator increases. The bound is approximately $1.001494$ at width 96 and $0.994296$ at width 97, the first width where it falls below 1.

### Exhaustiveness of the backward calculation

For any given gap $d$, all its copies in a sorted word have the same lower endpoint $l_d$. The intervals $[l_d,l_d+d]$ nest. Shrinking $[0,9]$ one digit at a time gives all 512 possible staircases, including all extensions across missing gaps. Each staircase gives a linear histogram in the gap counts, with one extra middle digit $l_0$ at odd width. In the opposite direction, decimal columns map incoming gaps to an output histogram. For shift 4 the carry changes determine three cases.

- If the largest gap is at most 4, all columns are borrow-free and carry-free.
- With gaps above and below 4, fix the largest gap, the largest gap below 4 and the smallest gap at least 6 if present. These specify every change of carry.
- If the smallest gap is at least 4 and some gap exceeds 4, fix the support. At an even middle with minimum gap 6, distinguish one copy from two or more.

On each part the script carries independent nonnegative multiplicities symbolically. A change of carry must consume a column present throughout the part. Every remaining copy writes the same digit. Taking every nested histogram of a target set, then undoing these column maps over the integers, gives the complete predecessor set. The verifier checks equality with the four rows on the entire parameter domain. It then walks back from the fixed point, removing its self-loop from the first layer.

On the odd boundary $a=0,k\ge3$ the seventh gap layer is empty. The sixth contains $(k,k+1,0,k,0,0,0,1,0,0)$ at every such $k$, proving the numerical maximum seven is attained. The verifier intersects each layer with the four exact affine starting-gap formulas. The three small boundary cases use direct sorted decimal subtraction and a complete reverse graph. [All-width proof code](scripts/verify_shift4_capture.py)

## Shift 7. Two starts merge before they reach their cycle

**Theorem.** At every odd width $n\ge49$, the iterates of $2P_n$ and $S_n$ are distinct through step five and identical from step six onward. Width 47 fails the six-step equality.

For $n=2m+1$ and $m\ge24$, the paired gap counts after four shift-7 steps are respectively

$$
(6,m-23,4,2,3,2,2,2,0,2),\qquad
(6,m-24,5,3,0,5,1,1,1,2).
$$

These vectors differ but each has the same five complementary-gap totals $z_j+z_{9-j}$, namely $(8,m-23,6,4,5)$. The largest gap is 9, the low borrow clears at gap 6 and the high carry starts at gap 3 in both words. Those totals and boundary columns determine the output digit counts. Consequently the fifth numerical iterates are distinct permutations of the same digits. Their common sorted subtraction gives identical sixth iterates. An earlier equality would persist to step five. [Column and mirror-sum formulas](structural-analysis.md#2-column-formulas-and-the-mirror-sum-reduction)

The proof code starts with the ordinary source gaps defining each probe. It expresses the digit counts as affine functions of $t=m-24$. At each of the four shifted steps it certifies one nested staircase that reproduces both the constant and the linear term of the output histogram. This verifies the whole ray, including $m=24$. At width 49 both walks enter a cycle of period 51 at step 21. They travel together for 15 steps after merging and before cycle entry. The theorem gives the same eventual cycle for these two probes at every indicated width. Its period can change with the width. [Merger proof and direct decimal checks](scripts/verify_probe_merger.py)

From odd width 773, the common path reaches a two-parameter family at step nine. Its return every three steps and its first change of pairing are explicit functions of width. [Three-step return and terminal periods](shift7-gap-return.md)

## Reproduction

From the repository root, the merger check and word classifier use the Python standard library. The all-width shift-4 proof also uses the system Integer Set Library, as in the singleton projection.

~~~sh
python3 -I notes/scripts/verify_probe_merger.py
python3 -I notes/scripts/verify_shift4_capture.py
python3 -I notes/scripts/verify_shift4_capture.py --a 2 --classify 4444222222221111111000000000000000000000000
~~~

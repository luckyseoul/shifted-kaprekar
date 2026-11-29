# The eventual period from the width at shift 7

For every odd decimal width $n\ge49$, the starts $2P_n$ and $S_n$ merge on step six. A matrix of integers determined by $n$ gives their exact eventual period and the time from their merger to cycle entry. An undirected tree also identifies which cycle they enter when several have the same period. Both calculations use only single-step constraints. [Definitions of the starts](balance-obstruction.md#four-balanced-starts) · [Six-step merger](finite-basin-capture.md#shift-7-two-starts-merge-before-they-reach-their-cycle)

## A binary formula

Use the finite set $V_n$, function $T$, and marked vertex $s$ constructed below. Index a matrix $A$ by $V_n$, putting a one in row $T(v)$ of column $v$ and zeros elsewhere. Define

$$L=(I-2A)(I-2A)^{\mathsf T},\qquad R(n)=1+3\frac{\det L_{\widehat s}}{\det L}.$$

The hat deletes row and column $s$. Write $R(n)=u/v$ in lowest terms with positive denominator and let $\ell(k)$ denote the number of binary digits in a positive integer. **The eventual period $p$ and the number $t$ of further iterations after the merger are**

$$p=\ell(v),\qquad t=\frac{\ell(u)-p-2}{2}.$$

In fact $v=2^p-1$ and $u=2^{2t+p+1}$. At width 49, exact elimination on the 97,956-vertex matrix gives $R(49)=4835703278458516698824704/2251799813685247$. The denominator has 51 ones in binary. The numerator is $2^{82}$, giving 15 further steps to that cycle. [Direct cofactor evaluator](scripts/verify_shift7_width_graph.py)

**Proof.** The identity holds for any finite deterministic map. Every eigenvalue of $A$ is zero or a root of unity, since $A^{k+d}=A^k$ once $k$ exceeds all tail lengths and $d$ is a common multiple of the cycle lengths. Thus $B=I-2A$ is invertible and $L$ is positive definite. The cofactor ratio is $(L^{-1})_{ss}=\|B^{-1}\mathbf e_s\|^2$. For the proof write $s_i=T^i(s)$ and let its tail and period be $t,p$. Then

$$B^{-1}\mathbf e_s=\sum_{i=0}^{t-1}2^i\mathbf e_{s_i}
 +\frac{2^t}{1-2^p}\sum_{j=0}^{p-1}2^j\mathbf e_{s_{t+j}}.$$

Multiplication by $B$ verifies this equation by cancellation. Its two sums have disjoint supports. Squaring the coefficients and summing the geometric series gives $1+3\|B^{-1}\mathbf e_s\|^2=2^{2t+p+1}/(2^p-1)$. This fraction is reduced. The definition of $R(n)$ uses neither the itinerary nor a proposed period.

In particular the probes end at a fixed point exactly when $R(n)$ is an integer, equivalently when $\det L$ divides $3\det L_{\widehat s}$. More generally the reduced denominator is $\det L/\gcd(\det L,3\det L_{\widehat s})$. For any positive integer $k$, the actual period divides $k$ exactly when $\det L$ divides $3(2^k-1)\det L_{\widehat s}$. This follows from $2^p-1\mid 2^k-1$ exactly when $p\mid k$.

## Constructing the matrix from decimal carries

Put $m=(n-1)/2$. Let $z_d$ count opposite sorted digit pairs with difference $d$. Every nonnegative vector of mass $m$ is realizable by adjoining $m+1$ zeros to the word of gap digits. Exclude the all-zero-gap repdigit state. Let $U(z)$ be the padded numerical output of the descending-minus-ascending subtraction plus $7(10^n-1)/9$ modulo $10^n$. Write $H(z)$ for its digit histogram and $T(z)$ for its next gap vector. Pairing the smallest and largest digits in $H(z)$ gives $T(z)$.

Different gap vectors have different numerical outputs. Write $g$ for the descending word of $m$ gap digits and $B_0=10^{m+1}$. Removing the known shift modulo $10^n$ recovers the ordinary subtraction $K=B_0g-\operatorname{rev}_m(g)$, so $g=\lceil K/B_0\rceil$. The merger proof gives a single explicit width input to the matrix,

$$s=T\big((6,m-23,4,2,3,2,2,2,0,2)\big).$$

This is the fifth gap state. Its numerical output $U(s)$ is the common sixth word, and injectivity preserves all later equality times.

**Reduction theorem.** After two gap transitions, every non-repdigit starting state is in an explicitly constructible forward-closed graph of $O(m^4)$ vertices. The number of distinct actual second images is $\Theta(m^4)$.

Call a gap vector large if it contains an 8 or 9, and small otherwise. Let $H_L$ be the set of gap outputs of all large sources. Let $K_S$ be the set of *small* gap outputs of all sources. Take

$$V_n=H_L\cup T(K_S).$$

Every second image belongs to $V_n$, according as its predecessor is large or small. Every small vertex in $V_n$ is itself an actual output and thus lies in $K_S$, so $V_n$ is forward closed. It contains every non-repdigit cycle.

Only quartically many candidates are needed to construct either set. For each non-repdigit gap support, put one copy at every present gap and compute its histogram by decimal columns at that base width and parity. Each further copy at gap $d$ adds a fixed pair of digits. The low columns are read in descending gap order, followed by the middle column and the high columns in ascending order. The first column of a run may change carry. Further copies in that run have stable carry, and the odd middle clears any low borrow.

- At a large source, the stable low digit is $16-d$ for $d\ge7$ and $7-d$ otherwise. The stable high digit is $d-2$ for $d\ge3$ and $7+d$ otherwise. Complementary gaps $d,9-d$ add the same unordered pair, giving at most five directions.
- At a small source, gap 7 writes zero in its low column. Gaps 1 and 2 write 8 and 9 in their high columns. A small source containing gap 7 and either gap 1 or 2 therefore has a large output. For small-to-small transitions retain only supports with $z_7=0$ or $z_1=z_2=0$. Each has at most five distinct pair directions, using $7-d$ for every stable low digit.

Distribute the remaining mass over the distinct directions in every possible way. All allocations are realizable because each direction has a contributing gap on that support. With at most five bins of prescribed total, each support costs $O(m^4)$ allocations. The number of supports is independent of width. Deduplicating the resulting gap vectors gives the graph and the bound $t+p=O(n^4)$ for the merged path. [Width-graph solver](scripts/shift7_width_graph.cpp)

### Sharpness of the two-step image bound

Put $s_j=z_j+z_{9-j}$ for $0\le j\le4$ and $r_j=\sum_{i=j}^4 s_i$ for $1\le j\le4$. At full support the nine digit-prefix counts from the shift-7 columns are

$$(2,\ r_3-r_4,\ r_3,\ r_3+r_4,\ 2r_3,\ r_3+r_2,\ r_3+r_1,\ 2m+r_3-r_1,\ 2m+1+r_3-r_2).$$

Fold each prefix $C$ to $\min(C,n-C)$ and sort the nine results as $b_1\ge\cdots\ge b_9$. Each digit boundary is crossed by exactly its folded number of outer pairs. Thus $b_i$ counts pairs of gap at least $i$, and the next $r_j$ is $b_j-b_{10-j}$.

For the homogeneous part take $m=12$, $r=(10,7,3,2)$, discard additive constants independent of $r,m$, and fold at length $2m$. The first two sorted lists are $(11,10,7,6,5,4,3,1,0)$ and $(11,9,8,7,6,5,4,2,0)$. Both have strict orders and avoid the fold midpoint. The two linear maps on the four $r$ coordinates have determinants $3$ and $-1$, respectively. A small open box about $r/m$ retains both orders at large widths because the omitted offsets are bounded. All five initial mirror sums are positive fractions of $m$ and admit full-support splits. The actual smallest first folded prefix in this box is 2. Its largest is strictly below $m$, and successive folds have positive differences, so the intermediate state also has full support. The box contains $\Omega(m^4)$ integer choices of $r$ at every sufficiently large $m$. The full-rank composite separates them. The lower bound concerns the second-image set. Computing the period of one orbit can take much less work. [Integer rank check](scripts/verify_shift7_width_graph.py)

## Identifying the cycle and its entry

Give each vertex the undirected edge $\{v,T(v)\}$, retaining loops and parallel edges. Each connected component has exactly one cycle. Choose any spanning tree of the component containing $s$. Let $u,w$ be the endpoints of its one omitted edge and let $d$ denote tree distance. Then

$$p=d(u,w)+1,\qquad t=\frac{d(s,u)+d(s,w)-d(u,w)}2.$$

The cycle vertices are exactly the tree path $[u,w]$. The path from $s$ meets it first at the tree median of $s,u,w$. Applying $U$ to that vertex gives the first cyclic word at or after the merger. The least gap vector on $[u,w]$ identifies the cycle even when two cycles have equal period. A loop gives a path of length zero. A two-cycle gives two parallel edges. Deleting any one cycle edge gives a spanning tree, so this component has exactly $p$ spanning trees, consistent with the classical matrix-tree theorem. [MIT lecture notes on the matrix-tree theorem](https://ocw.mit.edu/courses/18-212-algebraic-combinatorics-spring-2019/1c947fa02a84f4538bdd3caf95e67ee5_MIT18_212S19_lec26.pdf)

The C++ evaluator reads the unordered one-step edges once, builds a spanning forest, and computes tree distances. If $t>0$, both probes enter after $6+t$ total steps. If the common sixth word is already cyclic, the known six-step prefixes distinguish their individual entry times. The program also checks the original numerical word against its cyclic predecessor when necessary.

| Width | Graph vertices | All non-repdigit cycle lengths, with repeats | Further steps from merger | Selected period |
|---:|---:|---|---:|---:|
| 49 | 97,956 | 1, 1, 2, 4, 7, 51 | 15 | 51 |
| 61 | 231,686 | 1, 2, 2, 10, 10, 33 | 4 | 10 |
| 87 | 935,070 | 1, 1, 2, 2, 2, 2, 4, 6 | 11 | 1 |
| 119 | 3,234,128 | 1, 1, 2, 2, 2, 2, 4, 5, 9, 10, 101 | 24 | 1 |

At width 61, the marked 10-cycle has least gap vector $(0,3,2,6,4,2,8,1,2,2)$. At width 49, an independent scan using separate decimal subtraction and addition on all 38,567,099 nonzero gap vectors recovers all six cycle lengths and accounts for all those quotient starts. The verifier compares the static answers with literal decimal orbits at every odd width from 5 through 119. Below 49 its marked start is the sixth word of $2P_n$ alone. [Independent complete scanner](scripts/attractors.c) · [Earlier merged-orbit census](data/shift7-merged-orbits.csv)

## Reproduction and scope

The Python evaluator forms $L=I+4\operatorname{diag}(\mathrm{indegree})-2(A+A^{\mathsf T})$. It keeps the marked row and eliminates other rows by exact rational Schur complements. Each initial component is a tree or has one undirected cycle when loops and parallel edges are combined for matrix sparsity. Degree-one and degree-two elimination preserves that property. Isolated vertices are removed by scalar pivots. The reciprocal of the final marked pivot is the cofactor ratio. Dense integer determinants provide separate small-width controls.

~~~sh
python3 -I notes/scripts/verify_shift7_width_graph.py --width 49
python3 -I notes/scripts/verify_shift7_width_graph.py
c++ -O3 -std=c++17 notes/scripts/shift7_width_graph.cpp -o /tmp/shift7_width_graph
/tmp/shift7_width_graph 61
~~~

This gives exact width-only determination for the two merged starts at every odd width $n\ge49$. The static graph grows quartically. A later width-only parity formula decides period one with a fixed number of chart terms. A short arithmetic description of the successful widths remains open. For a single large width the direct tracer can use fewer resources. [Constant-memory tracer](scripts/shift7_merged_orbit.cpp)

All possible fixed targets at these widths and the final step into each now have explicit formulas. The two starts miss the entire $7D$ family. [Fixed-point entrance theorem](shift7-fixed-entry.md) · [Width-only parity formula](shift7-width-parity.md)

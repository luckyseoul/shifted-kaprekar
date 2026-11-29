# A three-step return with growth factor $3+\sqrt6$ at shift 7

For the merged starts $2P_n$ and $S_n$, digit sorting eventually changes which pairs it makes as the width varies. Before the first such change, two integers determine entire blocks of three steps. Their update explains both the real growth rate and an exact power of three in the integer coordinates. The same update applies to $8P_n$ and to both width parities. [Definitions of the four balanced starts](balance-obstruction.md#four-balanced-starts) · [Six-step merger at odd widths](finite-basin-capture.md#shift-7-two-starts-merge-before-they-reach-their-cycle)

## The three steps

Write $n=2m+e$ with $e\in\{0,1\}$. After $t$ applications of the decimal repdigit-shifted Kaprekar map, $z_d$ counts the pairs of opposite sorted digits whose difference is $d$. Consider the following state for integers $a\ge4$, $b\ge2a$, and $m\ge a+8b$.

$$Z_e(a,b;m)=(a,\ 2b-2a+1-e,\ 2a-3+e,\ 2b+2,\ m-a-8b,\ b,\ b,\ b,\ b-2,\ 2).$$

**Return theorem.** Starting at $Z_e(a,b;m)$, the successive formulas put the width-dependent count at gaps $4,1,2,4$. At phase $i$ this count is $m-D_i$. Every other count is independent of $m$. Each formula holds down to the stated half-width. One half-width lower, the proposed count is negative.

| Steps from $Z$ | Width-dependent gap | Minimum half-width $D_i$ |
|---:|---:|---:|
| 0 | 4 | $a+8b$ |
| 1 | 1 | $3a+15b-4+e$ |
| 2 | 2 | $5a+24b-12+2e$ |
| 3 | 4 | $17a+41b-51+8e$ |

At the third step the result is $Z_e(a',b';m)$, where

$$a'=a+b-3,\qquad b'=2a+5b-6+e,\qquad D_3=a'+8b'.$$

Since $a'\ge4$ and $b'-2a'=3b+e$, the same rule can be used again. The four costs are strictly increasing on this domain. Whenever $m>2D_i$, the width-dependent gap is a strict majority of the pairs. At the boundary $m=D_i$ its count is zero.

**Why sorting gives these formulas.** Put $s_j=z_j+z_{9-j}$. For inputs with all ten gaps present, the low borrow starts at gap 9 and clears at 6. The high carry starts at 3. The two switching columns at gaps 6 and 3 both write zero. Listing the remaining decimal digits gives the output histogram

$$(2,\ s_3-2,\ s_4,\ s_4,\ s_3,\ s_2,\ s_1,\ 2s_0+e-1,\ s_1+1,\ s_2).$$

For transitions to gaps $1,2,4$, respectively, the lower digits of the sorted pairs at gaps $0,1,\ldots,9$ are `3222222110`, `6665432210`, and `6555543210`. A pair at gap $d$ contributes digits $l_d,l_d+d$. At odd width the middle digit is $l_0$. These nested pairs reconstruct exactly the histogram above. Substituting $a=4+x$, $b=2a+y$, $m=D_{i+1}+w$ gives affine counts in three independent nonnegative integers. The verifier checks every coefficient, nonnegativity and the middle digit. It also checks that the same histogram holds down to $m=D_i$ when the source's width-dependent gap vanishes. [Full phase vectors and coefficient proof](scripts/verify_shift7_return.py)

## Which starts reach this region

Each row gives an exact entrance at the indicated step for every width of that parity at or above the threshold. The proof starts with the ordinary unshifted subtraction defining the probe and verifies each intermediate carry and pairing as an identity in $m-D_0$. The threshold is sharp for that particular entrance vector.

| Parity | Start | Step | $(a,b)$ | Minimum width |
|---|---|---:|---:|---:|
| Odd | $2P_n, S_n$ | 9 | $(10,47)$ | 773 |
| Odd | $8P_n$ | 16 | $(567,2392)$ | 39,407 |
| Even | $2P_n$ | 15 | $(169,734)$ | 12,082 |
| Even | $S_n$ | 15 | $(136,587)$ | 9,664 |
| Even | $8P_n$ | 13 | $(88,407)$ | 6,688 |

For the merged odd-width starts, steps 9, 12, 15, 18 and 21 of this description become possible at widths **773, 4,109, 22,251, 121,095 and 659,733**. At width 1,000,001 the first step outside the formulas is 22. At width 1,000,000,000,001 it is 47. The merger itself already holds at every odd width from 49.

## Real growth and 3-adic divisibility

Set $u=2a+6+e$ and $v=2b-6$. One return sends $(u,v)$ to $(u+v,2u+5v)$. Equivalently,

$$\xi=(v-2u)+u\sqrt6\quad\Longrightarrow\quad\xi'=(3+\sqrt6)\xi.$$

The two real eigenvalues are $3+\sqrt6$ and $3-\sqrt6$. The positive coordinates have a nonzero component along the expanding direction. Consequently successive required half-widths at the same phase have limiting ratio $3+\sqrt6\approx5.44949$. Starting from any fixed entrance in the table, the number of completed returns is $\log m/\log(3+\sqrt6)+O(1)$. In particular, the number of steps before the first repeated numerical word grows without bound as the width grows. To see this last implication, restrict to phases where $D_i<m/2$. Their majority gaps distinguish different phases, and their strictly increasing costs distinguish different rounds of the same phase. This gives an arbitrarily long sequence of distinct states, regardless of how long the eventual cycle is.

The integer norm $v^2-4uv-2u^2$ is nonzero and acquires a factor of exactly 3 in each return. More directly, writing $M$ for the return matrix gives

$$M^2=3\begin{pmatrix}1&2\\4&9\end{pmatrix}.$$

The matrix on the right after removing 3 has determinant one. Therefore **every two completed returns multiply $\gcd(u,v)$ by exactly three**. Along the indefinitely continued parameter recurrence $(u,v)$ tends to $(0,0)$ in the 3-adic metric. Each finite-width orbit obeys these divisibility identities for as long as it stays in the stated region.

## The first change of pairing

Let $r\in\{1,2,4\}$ be the next width-dependent gap, $D=D_{i+1}$ its cost, and $G$ the predicted next vector at $m=D$. Then $G_r=0$. On lowering the half-width to $m=D-j$, the next vector is exactly

$$G+j(\mathbf e_r-\mathbf e_{r-1}-\mathbf e_{r+1}),\qquad 0\le j\le\min(G_{r-1},G_{r+1},D-D_i),$$

where $\mathbf e_s$ adds one pair of gap $s$. The two neighboring gaps each give up one pair per unit of $j$. They allow the sorted digits to meet at the other corner of the same four endpoints. In detail, if $p_d$ is the two-digit histogram at gap $d$ and $p'_r$ is the alternate pair, then $p_{r-1}+p_{r+1}=p_r+p'_r$. Switching that one pair preserves nesting. The resulting histogram is $H(G)-jp_r$, exactly the change caused by removing $j$ source pairs. The range ends when a neighboring count runs out or the source reaches its own width bound.

For odd-width $2P_n,S_n$ at step nine, $a=10,b=47$, $D=732$, $G_0=196$ and $G_2=143$. The switched pairing therefore gives the tenth-step vector at **every odd width from 1,179 to 1,465**, including the common boundary. Inside this interval, increasing the width by two adds a gap 0 and a gap 2 and removes a gap 1. One step earlier, increasing the width by two simply adds one gap 4. Widths 1,273, 1,275 and 1,277 all undergo this same change and have three different outcomes.

## Where the merged starts actually land

The exact census covers **every odd width from 49 through 12,001**, or 5,977 widths. All entries in the table count steps *after* the merger at step six. A period of one means a fixed point. [Full census](data/shift7-merged-orbits.csv)

| Width | Further steps to cycle entry | Eventual period |
|---:|---:|---:|
| 49 | 15 | 51 |
| 1,273 | 8,854 | 2,155 |
| 1,275 | 8,260 | 1 |
| 1,277 | 1,567 | 5,952 |
| 3,831 | 7,938 | 129,845 |
| 8,675 | 5,752 | 367,578 |

Exactly four widths in the scanned range send these two starts to fixed points. Width 87 reaches the odd $W$ ray at $j=4$. Widths 119, 339 and 1,275 reach the existing shift-7 fixed-point cone at $(a,b)=(0,10),(10,34),(7,127)$ in that cone's own parameters. The largest period in the scan is 367,578 at width 8,675. The return law predicts when the regular initial motion ends. A later width formula gives the eventual period and the full transient from a graph of one-step decimal constraints. [Exact width formula](shift7-width-period.md) [Fixed-point cone and ray definitions](structural-analysis.md#sharp-cutoffs-for-shift-7)

The scanner starts from the fifth gap vector $Q(x_5)$. Its numerical image is the common sixth word. Distinct gap vectors have distinct numerical images, so equality tests on this trajectory give the exact numerical period and time from the merger. The scanner uses constant auxiliary memory. An independent visited-state scan reproduced all 5,977 rows. The Python verifier also checks selected complete orbits by literal decimal subtraction, including all three neighboring widths above.

~~~sh
python3 -I notes/scripts/verify_shift7_return.py
python3 -I notes/scripts/verify_shift7_return.py --width 1000000000001 --probe 2
c++ -O3 -std=c++17 notes/scripts/shift7_merged_orbit.cpp -o /tmp/shift7_merged_orbit
/tmp/shift7_merged_orbit 1275
/tmp/shift7_merged_orbit 49 12001 | diff - notes/data/shift7-merged-orbits.csv
~~~

# Why the middle column matters at widths 7, 13 and 22

The pairs of widths 6/7, 12/13 and 22/23 each have the same paired-difference state space. This lets us change the middle column while keeping the input state and the shift fixed. The competing cycles at the neighboring width can be redirected into the observed fixed point by changing just four, five and five transitions, respectively. These counts are minimal. A second certificate proves convergence even when most of the remaining transitions can switch between widths arbitrarily.

## The digit insertion rule

Write $m=\lfloor n/2\rfloor$ and let $d=(d_1,\ldots,d_m)$ be the differences between opposite sorted digits, largest difference first. For a shift $c$, the column coefficients, starting at the units column, are
\[
c-d_1,\ldots,c-d_m,\quad [t],\quad c+d_m,\ldots,c+d_1 .
\]
Omitting $[t]$ gives width $2m$. Taking $t=c$ gives width $2m+1$. The other choices $0\le t\le9$ give controls in which only the central digit of the additive constant changes. At odd width the constant is $cR_{2m+1}+(t-c)10^m$, with reduction modulo $10^{2m+1}$ as usual.

**Digit insertion lemma.** Suppose the lower half ends without a borrow. This happens if $d_1\le c$ or $d_m<c$. The odd output has exactly the even output's digits together with one copy of $t$. Let $b_1\le\cdots\le b_{2m}$ be the even output digits and let $E_i,O_i$ be the even and odd output differences. Then
\[
O_i\ge E_i,\qquad \sum_{i=1}^{m}(O_i-E_i)=\operatorname{dist}\bigl(t,[b_m,b_{m+1}]\bigr).
\]

*Proof.* The outgoing carry from the inserted column is zero, so the upper columns write the same digits. Insertion can only lower the $i$th smallest digit or raise the $i$th largest. Below the median interval, $t$ displaces $b_m$ from the lower half. Above it, $t$ displaces $b_{m+1}$ from the upper half. Inside the interval, the old extremes still pair. Subtracting the sum of the lower half from the sum of the upper half gives the formula. ∎

**Cycle transfer criterion.** For a cycle on which the middle borrow is clear at every state, the other parity follows the same directed edges exactly when $t$ belongs to the intersection of the even-output median intervals along the cycle. Indeed, the nonnegative gap increments all vanish precisely when their sum is zero. Even when other states cross the middle borrow, one clear state with $t$ outside its interval suffices to break the old cycle.

Every neighboring cycle listed below has such a state. On the six-digit four-cycle, gaps 542 give median interval $[8,9]$, so inserting 4 increases the total gap by 4. At width 12 the fixed state 885420 has interval $[6,6]$, so inserting 7 dislodges it. On a 23-digit two-cycle, state 98765443222 has even-output interval $[5,5]$, so removing 7 reduces the gap sum by 2. Breaking each old cycle is necessary. The forced-state certificate below also excludes replacements.

For a specified fixed state, the lemma immediately restricts the possible central digits. If its gap sum exceeds the even output's by $\delta>0$, the only candidates are $b_m-\delta$ and $b_{m+1}+\delta$. Checking the individual gaps settles ties. All three fixed states have a clear borrow at the middle.

| Gap state | Even output's median interval | Required increment | Choices preserving this fixed state | Choice attracting all starts |
|---|---|---:|---|---|
| 953 | [5,7] | 1 | 4, 8 | 4 |
| 986432 | [4,5] | 2 | 7 | 7 |
| 98765543310 | [4,4] | 0 | omit the middle, or insert 4 | omit the middle |

At width 13, inserting 2 gives the right total increment but produces gaps 986531 instead of 986432. In the other two rows an alternative center preserves a competing cycle. At $m=3,c=4$, inserting 8 also fixes 953 and supports the competing cycle $763\to875\to851\to763$. At $m=11,c=7$, inserting 4 fixes 98765543310 and supports the five-cycle beginning at 98765442221. At each of the three values of $(m,c)$ the verifier gives a nontrivial cycle or two distinct non-repdigit fixed states for **every** other central choice. This covers thirty alternatives.

## Why shift 7 always admits this comparison after one step

**Lemma.** At shift 7 and every width $n\ge4$, the smallest paired difference of every ordinary output is below 7. Thus every subsequent step has a clear borrow at the middle. In particular, when $m\ge2$, the insertion formula applies after the first step under any sequence of the two ordinary parity choices.

*Proof.* Let $L$ count output digits in $\{0,1,2\}$ and $M$ count those in $\{3,4,5,6\}$. We first show $L\le M+2$. In the bulk histogram of §2, the five mirror classes give the unordered digit pairs $(7,7),(6,8),(5,9),(4,1),(3,2)$. Hence $M-L=s_1+s_2$ before boundary corrections, with $s_j=z_j+z_{9-j}$.

When $d_1>7>d_m$, the borrow-start correction stays among digits 7–9. The two downward corrections can increase $L-M$ only by moving a 3 to a 2. At the borrow end this requires the largest present difference below 7 to be 4. At the carry start it requires the smallest present difference at least 3 to be 5. They cannot both occur, since the first condition requires a 4. When $d_1\le7$, the $z_7$ moves from 9 to 0 use at most the $s_2$ surplus, and one carry-start move can add at most 2 to $L-M$. In the remaining regime all differences are at least 7 and some exceed 7. The lower columns then write digits 7–9, the upper columns write digits at least 3, and an odd middle writes 6. Thus $L=0$. Repdigit inputs give only 7s. These cases use the [column formulas](structural-analysis.md#2-column-formulas-and-the-mirror-sum-reduction).

If the smallest paired difference were at least 7, each of the $m$ pairs would have a low digit at most 2 and a high digit at least 7. Hence $m\le L\le M+2\le (n\bmod 2)+2$. This excludes every $n\ge4$ except 4, 5 and 7. Direct decimal arithmetic at those three widths gives a maximum smallest difference of 5 in each case. ∎

## Why competing cycles disappear

Let $U$ be the ordinary parity at the exceptional width and $V$ the ordinary parity at the neighboring width with the same $m$. At a state where they differ, allow a fresh choice of $U$ or $V$ on **each visit**. Specify a set $S$ of states at which the choice must be $U$.

**Theorem.** The sets in the verifier force every allowed trajectory to reach the indicated fixed state. The maximum is over all nonzero gap states and all allowed choices. A step in this table is one transition of the gap state.

| Exceptional width and shift | Neighbor | States where $U\ne V$ | States forced to use $U$ | Other differing states left free | Maximum steps |
|---|---:|---:|---:|---:|---:|
| (7,4) | 6 | 93 | 8 | 85 | 32 |
| (13,7) | 12 | 3,312 | 23 | 3,289 | 68 |
| (22,7) | 23 | 118,867 | 56 | 118,811 | 131 |

*Proof by finite certificate.* For each nonzero state the verifier subtracts the ascending decimal realizer from its descending one using integer arithmetic, adds the shift and sorts the resulting digits. It constructs both successors this way. On $S$ it keeps the $U$ edge. Elsewhere it keeps both. At the root the sole allowed edge fixes it. At every other vertex it verifies a height equal to one plus the largest successor height, rejecting a return to any active vertex. Every allowed edge then strictly lowers height until arrival at the root. Selecting $U$ everywhere proves universality of the three ordinary maps. The assertion also covers $2^{118811}$ distinct fixed policies in the last row and choices that vary on repeated visits. ∎

The eight specified states at width 7 are 553, 643, 651, 742, 751, 753, 953 and 964. The longer lists are in the verifier. These three set sizes are sufficient bounds. They were obtained by starting with all differing states forced and releasing opposite-parity edges while excluding new cycles.

## The minimum change from the neighboring map

A separate question has an exact minimum. Start with $V$ everywhere and change selected states to their $U$ successor. How many states must change for *this map* to acquire the exceptional fixed state as its universal attractor?

| Target | Periods of $V$ | Minimum changes | One set attaining it |
|---|---|---:|---|
| (7,4) | 4, 19 | 4 | 542, 764, 964, 953 |
| (13,7) | 1, 2, 2 | 5 | 885420, 866520, 963321, 976431, 986432 |
| (22,7) | 2, 2, 15 | 5 | 98765443222, 98765553210, 98666544321, 98665553210, 98765543310 |

*Proof.* Each old cycle needs an exit and the new root needs its fixed edge. One additional change in a transient state is necessary in every row. To see this, take all old periodic states, add their $U$ successors, and follow $V$ from those successors until the set closes. This gives sets of 36, 26 and 81 states, respectively. Each excludes the new root. Changing only old cycle edges and the root therefore traps an orbit inside this set. The displayed changes attain the lower bounds, as the verifier checks. At width 7 the returns between changed states are particularly short. From 542 the map reaches 764 in five steps, 764 reaches 964 in one, and 964 reaches the fixed state 953 in one. ∎

This locates which middle-column decisions can eliminate competing cycles at each exceptional width. The widths can now be selected by fixed-point equations and a digit-sum condition. Four explicit balanced starts give an independent dynamical proof of necessity. [Fixed-point equations](balanced-fixed-points.md) · [Dynamical obstruction](balance-obstruction.md)

Run `node notes/scripts/verify_center_column.js` from the repository root. [Standalone verifier](scripts/verify_center_column.js)

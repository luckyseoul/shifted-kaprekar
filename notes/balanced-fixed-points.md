# What forces the widths 7, 13 and 22?

For a padded decimal word, let $K_n$ be descending sort minus ascending sort. The shifted map adds $cR_n$ and reduces modulo $10^n$, where $R_n=(10^n-1)/9$. Throughout, a fixed point and a starting value are non-repdigits. Call a word **balanced** if its digit sum is $9\lceil n/2\rceil$. This benchmark comes from ordinary subtraction. For any non-repdigit, $s_{10}(K_n)=9(\lceil n/2\rceil+z_0)$, where $z_0$ counts equal outer pairs. [Digit-sum identity](descending-runs.md)

**Theorem 1.** At shifts 4 and 7, the complete list of balanced fixed points at *all widths* $n\ge2$ is as follows. Within each of the three outer-pair patterns at widths above four, the fixed-point equation alone forces the width, including its parity.

| Shift | Width | Fixed point | Digit sum |
|---:|---:|---|---:|
| 7 | 4 | 6129 | 18 |
| 4 | 7 | 3974085 | 36 |
| 7 | 13 | 7642097543088 | 63 |
| 7 | 22 | 7654332108776443220988 | 99 |

**Theorem 2.** For every positive decimal repdigit shift $1\le c\le9$ and every $n\ge5$, exactly $(7,4),(13,7),(22,7)$ satisfy both conditions below.

1. There is exactly one non-repdigit fixed point.
2. Its digit sum is $9\lceil n/2\rceil$.

Fixed-point equations select these pairs. The convergence check below follows returns to the balanced digit sum. The published classification therefore gives an equivalence between this static condition and universality on the stated domain. A subsequent dynamical proof establishes necessity independently. It exhibits a competing balanced starting orbit at every unbalanced sole fixed point. A case-free explanation of that escape property remains open. [Four-start obstruction](balance-obstruction.md) · [Classification and fixed-point families](../release/STRUCTURAL_RESULTS.md)

## How paired digits force a width

Pair the largest sorted digit with the smallest and work inward. For each positive difference $d$, all its occurrences have the same endpoints $(l_d,l_d+d)$. Moving inward can only raise the low digit or lower the high digit. Either change makes the difference smaller. Let $z_d$ count these positive pairs. All remaining central digits are equal to some $k$, and we denote their number by $t$. When $t=0$, no median digit is needed. Thus

$$n=2\sum_{d>0}z_d+t.$$

Here the center refers to the **sorted digits**. Its position in the unsorted decimal fixed point can be different.

Write $\mathbf e_j$ for one copy of digit $j$. The histogram required by the pairs is

$$\sum_{d>0}z_d(\mathbf e_{l_d}+\mathbf e_{l_d+d})+t\mathbf e_k.$$

In each of the three patterns below, the smallest positive difference is below $c$. The borrow therefore clears before the middle. Inserting $t$ central columns writes exactly $t$ copies of the shift digit $c$ and leaves the outer columns alone. Equate the required histogram above to the histogram written by the positive-gap columns plus $t\mathbf e_c$. The equations give the following solutions **with the width, parity, digit sum and central digit all unspecified**.

| Shift | Positive pairs from outside in, with forced multiplicities | Forced sorted center | Resulting width |
|---:|---|---|---:|
| 4 | (0,9), (3,8), (4,7) | one 5 | $2(3)+1=7$ |
| 7 | (0,9), (0,8), (2,8), (3,7), (4,7), (4,6) | one 5 | $2(6)+1=13$ |
| 7 | (0,9), (0,8), (1,8), (2,8), (2,7) twice, (3,7), (3,6) twice, (4,5) | two 4s | $2(10)+2=22$ |

At shift 4, take the three pair types in the first row and allow any positive multiplicity. The output writes one 0, $z_3-1$ copies of 1, and one 3. The required counts of those digits are $z_9,0,z_5$. Hence $z_9=z_3=z_5=1$. With those pairs fixed, the remaining equation is $t(\mathbf e_k-\mathbf e_4)=\mathbf e_5-\mathbf e_4$. Thus $k=5,t=1$.

At shift 7 in the last row, the innermost positive pair is (4,5), so the middle can contain 4s or 5s. For 4s, the equations force the displayed counts and $t=2$. For 5s, there is no nonnegative solution. This excludes every odd width on these same pair types even when all their multiplicities can vary. The verifier solves all possible middle digits for each row. [Exact verifier](scripts/verify_balanced_fixed_points.py)

The comparison with **495 and 6174** also has a direct explanation. In ordinary subtraction, the borrow persists across all $t$ central columns, so they write 9s. If the only positive pair is (4,9), occurring $z$ times, the outer columns write $z$ fours and $z$ fives. Matching input and output then requires $z$ central fives. This produces a fixed point at *every* width $3z$, beginning with 495, 549945 and 554999445. Only $z=1$ attains the balanced sum on this family. For 6174 the positive pair types are (1,7) and (4,6). Its allowed sorted middle digits range from 4 to 6, so a central block would introduce output 9s absent from the input. Thus $t=0$. The equations for digits 1 and 2 force one copy of each pair, giving width four.

## Why the list is exhaustive at unbounded width

The digit-reversal coordinates give $K_n=10^{n-m}a-\operatorname{rev}_m(a)$, where $a$ is the descending word of paired differences and $m=\lfloor n/2\rfloor$. Hence the shifted numeric output is already determined by the difference counts $z_d$. It is fixed precisely when its digits can pair back to those same counts. The following construction tests this condition without fixing $m$. [Digit-reversal map and proof](kaprekar-structural-maps.md)

1. Start with endpoints (0,9). In each of nine steps either raise the low endpoint by one or lower the high endpoint by one. The resulting nested sequence has one pair of every difference 9 through 0. There are $2^9=512$ such sequences. Any actual pairing extends to at least one of them by filling the missing differences. At odd width the final equal pair can be chosen at the middle digit. Conversely, any positive multiplicities on selected nested pairs realize those pairings by sorting their endpoints, with one additional middle digit at odd width.
2. Choose which differences occur and the parity $e$. Omit the empty support and the support containing just gap 0. Distinct full sequences can give identical endpoints on this support. Retain each distinct restriction once, distinguishing the middle digit at odd width.
3. The histogram written by the shift is affine in the positive multiplicities on each case. Read the raw column coefficients from the units end, first $c-d$ for descending $d$, then the optional middle $c$, then $c+d$ for ascending $d$. Incoming carry $q$ writes $(u+q)\bmod10$ and leaves $\lfloor(u+q)/10\rfloor$. On a run of equal coefficients the carry is stable after the first column, with one possible exception for these shifts. Coefficient 10 receiving a borrow writes 9, then writes 0 in the second column, and then writes 1 on each further repeat. This requires even width and smallest gap $10-c\ge c$ with some gap exceeding $c$. Split that run into length one and length at least two. Its exit carry is now fixed within each case. Adding one more occurrence of any free gap therefore adds the same pair of output digits throughout the case. The verifier computes the intercept and those columns by literal subtraction and addition.
4. Equate the written and required digit counts in ten integer equations. Add the balance equation $\sum_{j=0}^9 j h_j=9(\sum_d z_d+e)$, writing $h_j$ for the required histogram. Subtract the minimum multiplicities so that every unknown is a nonnegative integer. Exact row reduction either finds a unique solution or proves infeasibility. A sign contradiction or a row whose coefficient gcd fails to divide its right side suffices in every rank-deficient case here. The verifier stops on any system it cannot decide. Equal histograms suffice because the computed output has the prescribed paired differences and hence reproduces itself on the next step.

| Shift | Parity | Systems checked | Feasible systems and widths |
|---:|---|---:|---|
| 4 | Even | 107,653 | 0 |
| 4 | Odd | 152,172 | 1 at width 7 |
| 7 | Even | 107,605 | 2 at widths 4 and 22 |
| 7 | Odd | 152,172 | 1 at width 13 |

These 519,602 systems range over unbounded digit counts. A separate C++ implementation using integer elimination and integer-set feasibility gave the same four solutions.

## Other positive shifts

The same equations, solved at all nine shifts, list every balanced fixed point at every width. Shifts 3, 6 and 9 have none for a reason that needs no computation, since a balanced fixed point always overflows and so needs $cn\equiv1\pmod9$. [Complete list and overflow lemma](overflow-residue.md)

For $c=1$ at even width $2m\ge4$, the ordinary fixed word with digits $6,3^{m-2},1,7,6^{m-2},4$ has differences $6,3^{m-2},2$. A superscript indicates repeated digits. Subtracting its sorted arrangements reproduces the word. Adding 1 to each digit leaves the differences unchanged and gives a shift-1 fixed point with sum $9m+2m=11m$. Thus a unique fixed point at such a width could not be balanced. [Shift transfer and the classical family](structural-analysis.md#3-shift-transfer-and-rigidity)

For odd shift-1 widths from 19 onward, and above the published separate parity cutoffs for shifts 2, 3, 5, 6, 8 and 9, two explicit fixed points exclude uniqueness. Below those cutoffs, a balanced output requires $cn\bmod9\in\{0,1\}$, because the ordinary subtraction is divisible by 9 and overflow removes either zero or one copy of $10^n$. This leaves 21 other cases. Direct fixed-point tests inspect 590,777 nonzero gap words, finding no additional case with a unique fixed point whose digit sum is balanced. The verifier also checks fixed-point uniqueness without a digit-sum filter at the three winning widths. This proves Theorem 2. [Published two-fixed-point cutoffs](../release/STRUCTURAL_RESULTS.md#exhausting-every-negative-case)

## Why every starting number reaches these fixed points

Consider only numerical outputs that the map can produce in one step. Let $S$ contain those with digit sum $9\lceil n/2\rceil$, and let $R$ take each member of $S$ to the next member visited after at least one ordinary step. The section is specified by the subtraction rule's digit sum, independently of the numerical fixed point.

**The section can be read directly from the incoming gaps.** Write $g$ for the largest gap. At width 7, shift 4, the output is balanced exactly when $g\ge6$ and **one** gap is 4 or 5. At shift 7, count all gaps from 3 through 6, including 7s only if $g=7$. The output is balanced exactly when this count is **three** at width 13 or **six** at width 22.

To prove this, start at raw column sum $cn$. Each outgoing borrow adds 9 to the digit sum, each positive carry subtracts 9, and the final overflow costs one more. At shift 4 and odd width the middle clears any borrow. If $g>4$ the low columns borrow on all gaps at least 4. The high columns carry on all gaps at least 6. Subtracting the counts gives

$$s_{10}(F_{n,4}(x))=4n+9\,\mathbf1_{g>4}(z_4+z_5)-\mathbf1_{g\ge6}.$$

At shift 7 the high columns carry on all gaps at least 3. Even if a borrow reaches the high half at even width, every gap then exceeds or equals 7, so the first high column still carries. The low columns borrow on gaps at least 7 only if $g>7$. Thus at every width

$$s_{10}(F_{n,7}(x))=7n-9(z_3+z_4+z_5+z_6+\mathbf1_{g=7}z_7)-\mathbf1_{g\ge3}.$$

Setting these sums equal to $9\lceil n/2\rceil$ gives the three entry rules. The verifier checks each formula against the literal output at every state in the corresponding graphs.

| Width | Possible outputs | Balanced outputs | Longest first entry from a possible output | Longest first return | Outputs after three returns | Returns to reduce all of $S$ to one |
|---:|---:|---:|---:|---:|---:|---:|
| 7 | 219 | 52 | 10 | 4 | 6 | 7 |
| 13 | 5,004 | 1,070 | 14 | 13 | 12 | 13 |
| 22 | 167,959 | 20,874 | 17 | 17 | 23 | 9 |

The first-entry and first-return columns count ordinary iterations. Every raw input gives a possible output in its first step. The check starts with every possible output outside $S$, advances one ordinary step and removes those that enter $S$. The surviving set empties at the tabulated time. Successively applying $R$ to all of $S$ leaves a singleton in the stated number of returns. Its ordinary successor is itself. This proves convergence at the three selected widths. At width 22, the balanced return sets have sizes 20,874, 352, 50, 23, 13, 8, 5, 3, 2 and 1.

At width four, shift 7 also has a balanced fixed point, 6129. All possible outputs visit the balanced section there too, but its return map retains three points. The ordinary two-cycle $0954\to6858\to0954$ survives.

The restriction to positive shifts in Theorem 2 also matters. At eleven digits the unshifted map has the unique balanced fixed point 86431976532. The orbit of 88431976512 returns to itself after five steps.

Run from the repository root with Python 3.10 or later. The verifier uses the standard library.

~~~sh
python3 -I notes/scripts/verify_balanced_fixed_points.py
~~~

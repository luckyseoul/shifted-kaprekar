# Kaprekar constants for repeating sequences of shifts

At five digits, applying shifts **1, 4, 2, 5, 6, 3, 7, 8, 9**, in that order, sends all **99,990** non-repdigit starts to **83951** in one pass. Repeating the nine steps returns to 83951 at the end of each round.

With the order free, exactly 252 five-digit numbers can be forced from all non-repdigit starts. They form a single set preserved by all nine positive shifts. [Common trap and last-shift recovery](shift-recovery.md)

A shift `c` sorts and subtracts anew, adds the width-`n` repdigit made up of `c`s, and keeps the last `n` digits, including leading zeros. A *round* applies each listed shift in order. A *universal round constant* is a number reached from every non-repdigit start at a round boundary and fixed by the whole round. The intermediate numbers can differ.

| Width | Shifts in order | Round constant | Sharp maximum rounds |
|---:|---|---:|---:|
| 5 | 3, 5 | 29508 | 8 |
| 5 | 1, 2, 1, 5, 3, 7, 4, 6 | 51608 | 1 |
| 5 | 1, 4, 2, 5, 6, 3, 7, 8, 9 | 83951 | 1 |
| 6 | 1, 2, 3 | 173285 | 8 |
| 9 | 1, 2, 3 | 197530865 | 7 |
| 13 | 2, 4 | 3198764209866 | 16 |
| 22 | 2, 3, 4 | 3309986655533321988756 | 25 |

For instance, at five digits the two phases are `29508 → 29264 → 29508`. At six digits the three phases are `173285 → 862854 → 863076 → 173285`.

## A constant with a free choice at every round

At five digits, start each round with shift 4, choose any of 7, 8 or 9, and finish with 6. Every sequence of choices reaches **39629** within five rounds. The numbers of possible round-end values, taking the union over all choices each time, are **99990, 27, 10, 5, 2, 1**. The two possibilities after four rounds establish sharpness.

From 39629, shift 4 gives 20377. The middle choice gives 52720, 63831 or 74942 respectively. All three have the same sorted subtraction, 72963. Adding 66666 and keeping five digits returns 39629.

## Minimum lengths for a five-digit constant in one pass

For the nine-shift word ending at 83951, the counts of possible numeric values along the pass are **99990, 54, 19, 14, 10, 10, 7, 3, 2, 1**. The two penultimate values are 50862 and 73830. Both give the subtraction 83952, and adding 99999 produces 83951 modulo 100000.

Write $K(x)$ for the sorted subtraction. After any given prefix, a final shift acts as a translation on the set of possible $K$ values. A one-pass constant therefore requires a singleton subtraction set before the last shift. An exhaustive breadth-first calculation over possible image sets gives the minimum sizes **54, 19, 11, 6, 4, 2, 2, 1** for prefix lengths 0 through 7. Thus eight shifts are necessary for *any* five-digit one-pass constant. The eight-step word in the table attains this bound.

With positive shifts, the only singleton subtractions after seven steps are 74943 and 84942. Adding one of the nine allowed offsets gives 18 possible eight-step constants. They exclude 83951, so **nine is the minimum for 83951 itself**. Allowing the zero shift also gives eight as the minimum for any constant and nine for 83951. Among all permutations of the nine positive shifts, exactly 33 are one-pass constant maps. Exactly one of those permutations yields 83951.

## Two- and three-step census at widths 5 through 22

The [catalog](data/multiple-shift-constants.csv) contains all positive mixed shift words of length two or three that have a universal round constant in this width range. Each word uses at least two distinct positive digits. Repeated letters are allowed. Cyclic rotations use the same periodic rule at different starting phases, so the catalog fixes the lexicographically least rotation. Phase values and sharp round counts refer to this displayed order.

There are **169 successful width–word pairs** among **4,968** tested. Of those, 11 have two steps and 158 have three. They give **153 distinct width–constant pairs** at the displayed phase. Every width from 5 through 22 has a hit. At width 22, the only hit in this census is `234`.

For completeness, sort the digits of an input in decreasing order and pair the outer digits. If their differences are $d_0\ge\cdots\ge d_{m-1}$ for $m=\lfloor n/2\rfloor$, then

$$
K(x)=\sum_{i=0}^{m-1}d_i(10^{n-1-i}-10^i).
$$

Every such tuple is realized by its digits followed by zeros. The tuple of all zeros corresponds exactly to the repdigits. Enumerating the other tuples therefore covers every allowed start. One shift sends subtraction $u$ to $K((u+cR_n)\bmod 10^n)$, where $R_n=(10^n-1)/9$.

The scanner tracks possible subtractions just before the final shift in each round. Translation by that final offset is one-to-one, so their counts equal the counts of numeric round-end values. Successive round images are nested. Their first singleton gives the exact worst-case round count. Equal successive sizes above one establish that the word has multiple recurrent round-end values. A second computation using column carries and indegree peeling agreed on every outcome, phase value and sharp bound.

## Reproduce

Run these commands from the repository root with Python 3 and its standard library.

    python3 -I notes/scripts/multiple_shift_constants.py check 22 234
    python3 -I notes/scripts/verify_five_digit_multishift.py
    python3 -I notes/scripts/multiple_shift_constants.py scan 5 22 > /tmp/multiple-shifts.csv
    diff notes/data/multiple-shift-constants.csv /tmp/multiple-shifts.csv

An optional independent check uses NumPy and reads the committed CSV.

    python3 -I independent-checks/multiple_shift_census.py

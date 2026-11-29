# A balanced start enters a shift-7 two-cycle at every width from 30

**Theorem.** At every decimal width $n\ge30$, there is an explicit non-repdigit of digit sum $9\lceil n/2\rceil$ whose first shift-7 iterate belongs to a cycle of exact period two. Width 29 has no two-cycle. For $n\ge5$, the only shift-7 widths at which every balanced start avoids nontrivial cycles are 13 and 22. At each other width a balanced start enters a nontrivial cycle within one iteration.

The threshold 30 concerns a two-cycle at **every subsequent width**. For example, width 25 already has one. At width 30 the following start has digit sum 135. One step takes it to the first row of the alternating pair.

~~~text
start    000000133333566666666666788889
phase 1  766665311110877776444441988888
phase 2  755555311110877776444441999998
~~~

Here $F_{n,c}$ sorts the $n$ digits in descending and ascending order, subtracts, adds $c(10^n-1)/9$, and keeps the last $n$ digits. Leading zeros count. A **balanced** start has the minimum digit sum of a nonzero ordinary Kaprekar subtraction at that width. The definition only prescribes its digit sum. [Ordinary sum formula](descending-runs.md) · [Verifier and witness generator](scripts/verify_balanced_cycle_entry.py)

## Two alternating gap vectors

Let $m=\lfloor n/2\rfloor$ and $e=n\bmod2$. Pair the smallest and largest sorted digits and work inward. Let $z_d$ count the pairs with difference $d$. All words with the same vector $z$ produce the same numerical output, denoted $U(z)$. Let $T(z)$ be the gap vector of that output. Use the following vectors in digit order $0,\ldots,9$.

| Vector | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $A_0$ | 0 | 1 | 3 | 2 | 2 | 1 | 1 | 1 | 2 | 1 |
| $B_0$ | 2 | 0 | 3 | 0 | 1 | 2 | 2 | 1 | 1 | 2 |
| $P$ | 1 | 0 | 0 | 0 | 2 | 0 | 0 | 2 | 0 | 0 |
| $Q$ | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 0 |
| $R$ | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 0 |

For all integers $u,v\ge0$, put $A=A_0+uP+vQ+eR$ and $B=B_0+uP+vQ+eR$. The two carry identities are

$$T(A)=B,\qquad T(B)=A,\qquad n=28+10u+6v+5e.$$

The numbers of gap-9 pairs, one and two, distinguish the phases for every parameter choice. Appending the same five pairs $P$ to both phases adds ten digits. Appending the same three pairs $Q$ adds six. In both cases the carry output acquires exactly the digits the opposite phase needs. This is what preserves the cycle as the width grows.

**Verification by columns.** A run of equal gaps $d$ contributes coefficient $7-d$ in the low half and $7+d$ in the high half. Process the low half in descending gap order, the optional middle coefficient 7, then the high half in ascending gap order. Write the residue of the coefficient plus incoming carry modulo 10 and pass its floor quotient. The resulting digit-count vectors are affine in $u,v,e$.

| Contribution, in digit order 0 through 9 | Digit counts |
|---|---|
| $U(A)$ at $u=v=e=0$ | (2,1,3,3,3,4,3,1,4,4) |
| $U(B)$ at $u=v=e=0$ | (1,2,2,3,2,4,1,7,2,4) |
| Increase $u$ by one, either phase | (0,0,2,2,0,2,0,2,0,2) |
| Increase $v$ by one, either phase | (0,0,1,1,0,1,1,0,1,1) |
| Change $e$ from zero to one, either phase | (0,0,1,1,0,1,0,1,0,1) |

The increments can be read directly from the columns. One extra gap 0 writes the digits $(7,7)$. Extra gaps 1, 4, 5 and 7 write $(6,8)$, $(3,2)$, $(2,3)$ and $(9,5)$, respectively, in low/high order. For example, gap 7 keeps the low borrow alive, so $7-7-1$ writes 9. Its high column receives a carry, so $7+7+1$ writes 5. There is always a gap 6 to clear the low borrow before the gaps 5 and 4. An extra gap 4 is placed after any first high column that starts the carry at 4. Thus $P$ adds two copies each of digits $2,3,5,7,9$, and $Q$ adds one each of $2,3,5,6,8,9$. Changing parity adds one gap 4, one gap 7 and the middle digit 7.

To check the partner, choose a lower endpoint $l_d$ for each pair of gap $d$. Paired endpoints are $l_d$ and $l_d+d$. The strings of lower endpoints for $A$ and $B$ respectively are `5554332210` and `5544332210`, indexed by increasing $d$. The intervals nest. Both sorted middles are 5 when $e=1$. Counting the pairs of $B$ gives precisely the histogram of $U(A)$ in the table, and counting the pairs of $A$ gives the histogram of $U(B)$. The verifier carries affine multiplicities symbolically on the cells $u,v\in\{0\},\{1\},2+\mathbb Z_{\ge0}$ on each axis. It emits exceptional columns individually and the rest of a constant-carry run at once. This checks the table at vanishing gap counts as well as throughout both unbounded parameters.

The digit sums of $U(A)$ and $U(B)$ exceed $9\lceil n/2\rceil$ by $15+7u+6v-e$ and $24+7u+6v-e$. The two sums differ by exactly nine throughout the family.

## Constructing a balanced starting word

A nested choice of lower endpoints gives a word of the desired gaps by sorting all the paired endpoints and adding one middle digit $l_0$ if $e=1$. Its excess above the balanced sum is

$$\sum_{d=0}^9(2l_d+d-9)z_d+e(l_0-9).$$

In the following six rows the excess vanishes for every $v\ge0$. Substitution gives zero both at $v=0$ and in the coefficient of $v$.

| Parity $e$ | $u$ | Gap vector of start | Lower endpoints $l_0\ldots l_9$ |
|---:|---:|---|---|
| 0 | 0 | $A$ | `4443222100` |
| 0 | 1 | $B$ | `6543221000` |
| 0 | 2 | $A$ | `5543321000` |
| 1 | 0 | $A$ | `4443322100` |
| 1 | 1 | $A$ | `5544321000` |
| 1 | 2 | $A$ | `6543321000` |

Choose $u$ from $0,1,2$ to make $v=(n-28-5e-10u)/6$ a nonnegative integer. This works for $48,49,50,51,52,53$, and adding six to $n$ increases $v$ by one. The widths from 30 through 47 outside this formula are $30,31,32,35,36,37,41,42,47$. Each has an explicit balanced start with a verified period-two first image. The smaller widths from 5 through 29 outside the formula likewise have one-step witnesses of possibly longer period, apart from the two universal maps. At widths 13 and 22 the previously verified full graphs end at their fixed points. [Finite witnesses](data/balanced-cycle-entry.csv) · [Positive graphs](balance-obstruction.md#independent-proof-over-all-widths)

At width 29 all $\binom{23}{9}-1=817{,}189$ nonzero gap vectors were checked by direct sorted decimal subtraction. For each first image $y$, either $F(y)=y$ or $F^2(y)\ne y$. Since every cycle member is an image, this proves sharpness.

## Distance from a balanced start to a competing cycle

Across the 102 width/shift pairs with a sole unbalanced fixed point at $n\ge5$, a balanced word enters a competing cycle **within one step in 100 cases**. The sharp minimum is **two steps** at $(24,4)$ and $(8,8)$. Explicit starts there are `011222344555556666666679` and `04555566`, reaching cycles of periods five and four. The formula above covers 60 of the 73 unbalanced singleton cases at shift 7. The finite file provides the other witnesses. This statement uses the previously proved all-width list of singleton fixed points. [Singleton data](data/balance-obstructions.csv) · [Proof of exhaustiveness](balance-obstruction.md#independent-proof-over-all-widths)

To prove the lower bound of two, write the descending gap word as the integer $g$ and let $L=10^{n-m}$. The ordinary subtraction is $K=Lg-\operatorname{rev}_m(g)$ with $0\le\operatorname{rev}_m(g)<L$, so $g=\lceil K/L\rceil$. Removing the shift modulo $10^n$ recovers $K$. Hence every predecessor of a periodic word has the same gaps as its predecessor along the cycle. Equivalently, a balanced word enters a competing cycle within one step exactly when it realizes the gaps of some member of that cycle.

The verifier enumerates every nontrivial cycle at the two exceptional pairs. For each member it tests every possible choice of lower endpoints in the excess formula. There are 512 staircases, since shrinking the interval from $[0,9]$ down to a single digit takes nine decisions, each removing the left or right endpoint. Every actual collection of outer digit pairs nests, and skipped gaps can be filled by such decisions. None of the staircases gives zero excess at either exception.

The four specified ordinary starts in the [earlier obstruction](balance-obstruction.md#four-balanced-starts) have a separate basin-selection question. At width 30 and shift 7, all four reach cycles of period 29. The balanced start displayed above reaches period two. The carry identities give explicit competing basins over an unbounded range. For $2P_n$ and $S_n$ at every odd shift-7 width $n\ge49$, the two starts merge on step six and the width graph built from decimal carries identifies their eventual cycle. A parity coefficient decides fixed-point capture. Comparable width rules for $8P_n,9P_n$ at odd widths and for the four starts at even widths remain open. [Width graph and merger](shift7-width-period.md) · [Capture criterion](shift7-width-parity.md)

The two numeric phases converge to $-112$ and $-122$ in both $\mathbb Z_2$ and $\mathbb Z_5$. Applying the limiting map to the canonical truncations sends them to distinct fixed points. [Exact suffix precision and 10-adic dynamics](ten-adic-limit.md)

## Reproduction

Run from the repository root with Python 3.10 or later. The first command verifies the symbolic identities, finite certificates and sharp bounds. The second constructs a starting word and prints both members of its cycle.

~~~sh
python3 -I notes/scripts/verify_balanced_cycle_entry.py
python3 -I notes/scripts/verify_balanced_cycle_entry.py --width 100
~~~

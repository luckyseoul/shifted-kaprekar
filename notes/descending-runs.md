# The shared digit sum and descending runs of the five constants

All five universal decimal fixed points have digit sum $9\lceil n/2\rceil$, the smallest possible for a nonzero ordinary Kaprekar output of that width. Splitting each at its upward jumps also reveals a shared shape. The two classical constants have one rise apiece, and the three positive single-shift constants have two.

| Width | Shift | Descending runs | Digit sum |
|---:|---:|---|---:|
| 3 | 0 | `4 / 95` | 18 |
| 4 | 0 | `61 / 74` | 18 |
| 7 | 4 | `3 / 9740 / 85` | 36 |
| 13 | 7 | `76420 / 975430 / 88` | 63 |
| 22 | 7 | `765433210 / 8776443220 / 988` | 99 |

## The digit-sum test

For a non-repdigit input let $m=\lfloor n/2\rfloor$, and let $z_0$ count equal pairs when the sorted digits are paired from the outside in. Ordinary decimal subtraction gives the exact identity

$$
s_{10}(K(x))=9\bigl(\lceil n/2\rceil+z_0\bigr).
$$

The raw column differences sum to zero. An outgoing borrow adds ten to its column and subtracts one from the next, increasing the digit sum by nine. Every low-half column borrows, including any with difference zero after the units borrow. The borrow crosses the middle column at odd width and continues across the $z_0$ zero differences in the high half. The first positive high difference clears it. This counts every borrow. Strictly positive paired differences attain the minimum at every width.

For a shift $c$ the raw column sum is $nc$. With $B$ outgoing borrows, $C$ outgoing positive carries (including overflow) and final overflow $\epsilon$, the digit sum is $nc+9(B-C)-\epsilon$. At widths 7, 13 and 22 the pairs $(B,C)$ are $(2,1),(2,5),(3,9)$ and each $\epsilon=1$. These give exactly 36, 63 and 99.

| Shift | Widths in complete fixed-point census | Non-repdigit fixed points | Widths attaining the classical minimum |
|---:|---|---:|---|
| 4 | 5–37 | 46 | 7 |
| 7 | 5–181 | 253 | 13, 22 |

The verifier reconstructs all 299 numbers from the archived states and checks each fixed-point equation directly. Two infinite families also admit an exact exclusion. In the published shift-4 and shift-7 cones with parameters $a,b$ and width parity $e$, the digit sum minus $9\lceil n/2\rceil$ is respectively $11a-b+3+e$ and $7b-5a+13-7e$, by summing their digit histograms. The shift-4 bound $b\le2a+e$ gives a surplus of at least $9a+3$. The shift-7 bound $b\ge2a-1+e$ gives at least $9a+6$. Both are positive throughout the respective domains. The all-width fixed-point calculation now shows that these are the only three balanced fixed points for shifts 4 and 7 at widths at least five. [Cone formulas](../release/STRUCTURAL_RESULTS.md#three-explicit-fixed-cones) · [All-width proof](balanced-fixed-points.md)

At four digits, shift 7 fixes 6129, whose digits also sum to 18, while `0954 → 6858 → 0954` is a competing cycle. This gives a direct counterexample to inferring universality from digit sum alone.

## A bound for every input

Let $K(x)$ be descending sort minus ascending sort at fixed width $n\ge2$ in base $b\ge2$. Add the repdigit $cR_n$, where $0\le c<b$ and $R_n=(b^n-1)/(b-1)$, then keep the last $n$ digits.

**Theorem.** Write $d_1\ge d_2\ge\cdots$ for the differences obtained by pairing the sorted digits from the outside in. Count the rises of the output from left to right. If there are at least two pairs and $d_1=d_2>c$, the units digit rises by exactly one from the tens digit. Set that last rise aside in this case. The number of remaining rises is at most

$$
\mathbf{1}_{d_1>c}+\left\lfloor\frac{K(x)+cR_n}{b^n}\right\rfloor.
$$

The two terms count an initial borrow and a final overflow. Each is at most one. In particular **every standard Kaprekar output has at most one rise, plus the possible final unit rise. Every repdigit-shifted output has at most two, plus the same exception.** Both bounds are sharp in decimal. Standard subtraction sends 1100 to `10 / 8 / 9`. At shift 4, $66000-00066+44444$ gives `10 / 3 / 7 / 8` after the overflow.

**Proof.** Write the sorted input digits as $a_0\le\cdots\le a_{n-1}$. From units to leading column the raw coefficients are $t_i=c+a_i-a_{n-1-i}$. They are nondecreasing. Write $q_0=0$ for the incoming units carry and let $q_{i+1}=\lfloor(t_i+q_i)/b\rfloor$. The output digit is $y_i=t_i+q_i-bq_{i+1}$.

The carries belong to $\{-1,0,1\}$. After the units column they can only increase or stay equal. Indeed, $q_1=-1$ is already the minimum, and if $q_1=0$ then $t_1\ge t_0\ge0$ forces $q_2\ge0$. Induction follows from monotonicity of $t_i$ and of the floor operation. The total increase from $q_1$ to $q_n$ is exactly the displayed bound, since $q_1=-\mathbf{1}_{d_1>c}$ and $q_n$ is the overflow.

A rise toward the right requires $y_i>y_{i+1}$. Subtracting the digit formulas gives

$$
y_i-y_{i+1}=t_i-t_{i+1}+q_i-q_{i+1}+b(q_{i+2}-q_{i+1}).
$$

For $i\ge1$ the first two terms are nonpositive. Thus each rise needs a distinct strict carry increase. At $i=0$ a rise without a carry increase requires $q_1=q_2=-1$ and $t_0=t_1$. Then $y_0-y_1=1$. This happens precisely when the two outer gaps agree and exceed $c$. With only one gap a units borrow makes $t_0<t_1$. This accounts for every adjacent comparison.

## Why the two shift-7 constants read `76 … 88`

Both have two zeros, with 9 and 8 as their largest two digits. This gives outer paired differences 9 and 8. At the right end, $7-9=-2$ writes 8 and borrows. The next column computes $7-8-1=-2$ and also writes 8. The third gap is at least 6, so its high column already produces a carry. The two outer high columns then compute $7+9+1=17$ and $7+8+1=16$, supplying the leading 76. In each fixed point the first high column for difference 3 writes the zero in $7+3=10$, and the low column for difference 6 writes $7-6-1=0$.

At six digits, `631 / 764` has the same one-rise pattern as 6174, while 549945 is another fixed point of the very same unshifted map. The run bound explains the shape after each step. Convergence of every start to one constant is a further property of its orbit graph. [Classical fixed points, OEIS A099009](https://oeis.org/A099009)

Run `python3 -I notes/scripts/verify_descending_runs.py` from the repository root with Python 3.10+. The verifier uses direct integer subtraction and addition for every gap tuple and shift at decimal widths 2 through 16, every gap tuple at $(22,7)$, and all shifts at widths 2 through 7 in bases 2 through 12.

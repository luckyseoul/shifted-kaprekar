# The 10-adic limit of the width lifts

The numeric phases of the shift-7 two-cycle family converge to $-112$ and $-122$ as the width increases. Both limits exist in $\mathbb Z_2$ and $\mathbb Z_5$. Taking the last $n$ digits of either limit and applying the width-$n$ map gives a different outcome. The two limits go to distinct fixed points. In fact, every orbit of the canonical 10-adic shift-7 map eventually reaches a fixed point.

Here $\mathbb Z_{10}=\varprojlim \mathbb Z/10^n\mathbb Z$. Convergence means that every prescribed number of final decimal digits eventually agrees. The Chinese remainder theorem identifies this ring with $\mathbb Z_2\times\mathbb Z_5$. [AMS, *Arithmetic of the p-adic Numbers*, pp. 49–50](https://www.ams.org/bookstore/pspdf/stml-37-prev.pdf) · [Finite-width carry family and notation](balanced-cycle-entry.md)

## The exact precision of the two lifts

Use the gap counts $A,B$ from the finite family at width $n=28+10u+6v+5e$, with $e=0,1$ and $u,v\ge0$. Write $X=U(A)$ and $Y=U(B)$ for the actual numerical outputs. The finite map swaps $X$ and $Y$. Both gap vectors have $L=1+2u+v+e$ copies of gap 7. Above these, $A$ has gaps $9,8,8$ and $B$ has $9,9,8$. Both have a gap 6 immediately below the run of 7s.

The units columns at shift 7 therefore end in 888 for $X$ and 878 for $Y$. Each gap 7 with the borrow still active writes 9. The next gap 6 clears the borrow and writes 0. The exact suffixes, read in ordinary order, are a zero, then $L$ nines, then 888 or 878. Consequently, with $k=L+3$,

$$v_2(X+112)=v_5(X+112)=v_2(Y+122)=v_5(Y+122)=k.$$

In each case dividing the difference from the limit by $10^k$ leaves a number ending in 1. The six-digit lift adds one digit of precision, and the ten-digit lift adds two. In both lifts the old zero just above the $k$ shared digits becomes a nine. Thus reduction modulo the *old full width* fails, even though the precision tends to infinity. The limits hold along every route with $n\to\infty$.

Different cycles can have these same limits. At width $28+30j$, choose $u=3i$ and $v=5(j-i)$ for $0\le i\le j$. The phase with one gap-9 pair has $3i$ gap-0 pairs. This distinguishes at least $j+1$ two-cycles at that width.

For completeness, repeatedly applying either one of the two lifts from a fixed phase gives no limit in $\mathbb Z_p$ for any other prime. In the raw subtraction, a run of equal gaps contributes geometric sums of powers of 10. Along one lift their endpoint exponents are affine in the iteration count. There is always exactly one overflow since the outermost gap is 9 and the shift is 7. Hence nine times the output is an integer linear combination of powers of 10 with affine exponents, including a constant term. For $p\ne2,5$, each term is periodic modulo $9p^h$ for every $h$, so the output is periodic modulo $p^h$. Two successive outputs are distinct integers. Some $p^h$ distinguishes them, and periodicity prevents eventual agreement at that precision.

## The limiting map and the two fixed images

For $x\in\mathbb Z_{10}$ let $x_n$ be its last $n$ digits. Use the finite sort, subtraction, repdigit addition and reduction to define

$$G_c(x)=\lim_{n\to\infty} F_{n,c}(x_n).$$

This pointwise limit exists for every $x$ and every decimal shift $0\le c\le9$. For each rank $i$ counted from zero, the $i$-th largest digit of $x_n$ eventually stabilizes, since it is bounded and nondecreasing. The $i$-th smallest stabilizes for the corresponding reason. Write $d_i$ for their limiting difference. The signed coefficient in column $i$ from the right is eventually $c-d_i$. For the last $h$ output digits, only the first $h$ such coefficients matter.

Let $s$ and $t$ be the smallest and largest digits appearing infinitely often in $x$, and put $d=t-s$. Outside $[s,t]$ there are only finitely many digits, so $d_i=d$ for all sufficiently large $i$. In particular,

$$G_c(x)=\frac{d-c}{9}-\sum_{i\ge0}(d_i-d)10^i.$$

The sum on the right is finite and nonnegative. It follows by summing the decimal columns, using $\sum_{i\ge0}10^i=-1/9$. Every first image has an eventually constant decimal expansion, since nine times it is an integer. One direct check is that $-r/9$ has repeated digit $r$, and adding an ordinary integer changes at most a finite suffix, apart from the familiar eventually-zero or eventually-nine cases for integers.

The decimal expansions of $-112$ and $-122$ have nines to the left of 888 and 878. Thus their limiting positive gaps are $(1,1,1)$ and $(2,1,1)$ in units-first column order. This gives

| Input | Canonical shift-7 image | Decimal suffix of the image |
|---|---|---|
| $-112$ | $-7/9-111=-1006/9$ | $\ldots777666$ |
| $-122$ | $-7/9-112=-1015/9$ | $\ldots777665$ |

Both images are fixed. Each has a background of 7s, and its digits below 7 reproduce the same three gaps. Taking the limits of the finite cycles and applying $G_7$ therefore give different answers.

There is a precise continuity criterion. The continuity points of $G_c$ on $\mathbb Z_{10}$ are exactly the words containing infinitely many zeros and infinitely many nines. At such a word, a suffix with $h$ copies of each extreme forces the first $h$ gaps to be 9 in every extension. Conversely, every word can be approached by words containing infinitely many of both digits, whose image is always $(9-c)/9$. The displayed formula takes this value only when $d=9$, since $d\le9$ and the finite sum is nonnegative. In particular, both integer phase limits are discontinuity points.

## Which decimal shifts have genuine limiting cycles?

For the ordinary map ($c=0$), every orbit reaches zero. After the first image the digits are eventually constant, so at the second image $d=0$ and the formula gives a nonpositive integer. For $a\ge1$, the digits of $-a$ are the nines' complement of the padded digits of $a-1$. Its positive gaps are the nonzero digits of $a-1$ in decreasing order. Hence $G_0(-a)$ is minus the integer obtained by sorting the digits of $a-1$ in increasing order. Its magnitude is at most $a-1$.

For a positive shift, after two iterations every point has the form

$$x=-c/9-\sum_{j=1}^r b_j10^{j-1},\qquad 9\ge b_1\ge\cdots\ge b_r\ge1.$$

Indeed the first image has a single recurring digit, hence $d=0$ there, and its positive limiting gaps form a decreasing list. The empty list is allowed. For $1\le c\le9$, subtract the finite list $b_j$ from the infinite string of $c$ digits to write $x$. Its new gap list pairs the finite digits above and below $c$, with extra digits on either side paired against $c$. Its weight, the sum of these gaps, is exactly the sum of the absolute deviations of the written digits from $c$.

If the list is empty or $b_1\le c$, there is no borrow. The deviations below $c$ reproduce the original list and $G_c(x)=x$. If $b_1>c$, let $h$ be the last index with $b_h\ge c$. The first column has deviation $10-b_1$. Each of the next borrowed columns through $h$ has deviation $9-b_j$. The clearing column has deviation $b_{h+1}+1$, where a missing digit is zero. All later deviations equal $b_j$. Subtracting the new weight from the old gives

$$2b_1-11+\sum_{j=2}^{h}(2b_j-9).$$

For $5\le c\le8$ this decrease is at least $2c-9>0$. At $c=9$ the borrow-free case always applies. A strictly decreasing nonnegative integer weight proves finite-time arrival at a fixed point. At shift 7 every nonfixed step on these lists loses at least five units. The fixed points for shifts 5 through 9 are exactly the displayed rationals with empty list or $b_1\le c$.

For $1\le c\le4$, take the one-entry lists $(5)$ and $(6)$. Both start a borrow. For a single entry $b>c$ the next gap is $11-b$, computed from the altered units digit and its neighbor. Thus $-c/9-5$ and $-c/9-6$ form an actual two-cycle. **Among decimal shifts 0 through 9, the canonical map has a nontrivial periodic orbit exactly for shifts 1 through 4.**

At shift 7, canonical truncation sends the two limiting phases to distinct fixed points. At finite odd widths $n\ge49$, $2P_n$ and $S_n$ merge on step six. The finite decimal carries determine their eventual cycle and the time from merger to cycle entry. A separate parity formula decides whether that cycle is a fixed point. A simple description of the capturing widths, and comparable width rules for $8P_n,9P_n$ at odd widths and for the four starts at even widths, remain open. [Finite-width cycle and entry](shift7-width-period.md) · [Capture criterion](shift7-width-parity.md)

[Integer-arithmetic verifier](scripts/verify_ten_adic_limit.js)

~~~sh
node notes/scripts/verify_ten_adic_limit.js
~~~

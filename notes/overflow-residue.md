# Overflow puts every balanced width in one class mod 9

For a padded decimal word $x$ of width $n$, write $K_n(x)$ for descending sort minus ascending sort, $R_n=(10^n-1)/9$ and $F_{n,c}(x)=(K_n(x)+cR_n)\bmod 10^n$. Say that $F$ **overflows** at $x$ when $K_n(x)+cR_n\ge10^n$. A word is **balanced** when its digit sum is $H_n=9\lceil n/2\rceil$, the least digit sum of a nonzero ordinary subtraction. All fixed points below are non-repdigits. [Digit-sum identity](descending-runs.md)

**Theorem 1.** Let $n\ge3$ and $1\le c\le9$.

1. The fixed points of $F_{n,c}$ without overflow are exactly the words $y+cR_n$ with $y=K_n(y)$ an ordinary fixed point whose digits are all at most $9-c$. Their digit sums are at least $H_n+cn$.
2. Every ordinary fixed point has a digit 7, 8 or 9. Hence for $c\ge3$ **every** fixed point overflows, and for $c\in\{3,6,9\}$ every fixed point has digit sum $\equiv2\pmod 3$.
3. Every balanced fixed point overflows. Consequently $cn\equiv1\pmod9$ whenever $F_{n,c}$ has a balanced fixed point.

**Corollary 2.** If $F_{n,c}$ is universal with $n\ge5$ and $c\ge1$, then $cn\equiv1\pmod9$. So $3\nmid c$, a universal shift-4 width is $\equiv7\pmod9$ and a universal shift-7 width is $\equiv4\pmod9$.

*Proof of the corollary.* A universal map has a unique fixed point, and that fixed point is balanced by the [four-start obstruction](balance-obstruction.md). Apply part 3. ∎

Part 3 alone explains why the balanced shift-7 fixed points 6129, 7642097543088 and 7654332108776443220988 sit at widths 4, 13 and 22, nine apart. The corollary also uses the computer-assisted necessity of balance. With it, the pattern $cn\equiv1\pmod9$ at all three universal pairs follows; the [structural notes §8](structural-analysis.md#8-open-problem-1-what-the-structure-says-about-the-three-pairs) recorded it with no mechanism found. Given that necessity, which is proved the same way for every shift, shifts divisible by 3 are excluded by arithmetic alone. The published proof states that it has no conceptual explanation for $c\equiv1\pmod3$; part 3 accounts for the exclusion of $c\equiv0\pmod3$. [Published remark](../release/STRUCTURAL_RESULTS.md#exhausting-every-negative-case)

## Proof

Let $d_0\ge\dots\ge d_{m-1}$ be the paired differences of the fixed point $x$, with $m=\lfloor n/2\rfloor$ and $g=d_0\ge1$. Counting columns from the units, the raw coefficient is $c-d_i$ in low column $i$, $c$ in the middle column of an odd width, and $c+d_j$ in column $n-1-j$. A column writes its coefficient plus the incoming carry modulo 10 and passes the floor quotient. Since $x$ is fixed, its own differences are $d$, so its largest digit minus its smallest digit is exactly $g$.

Suppose there is no overflow. The column below the top has coefficient at least $c\ge1$ and incoming carry at least $-1$, so the top column receives a carry $q\ge0$. It writes $T=c+g+q\le9$.

- If $g\le c$, the units column writes $c-g$, so the digits of $x$ spread by at least $T-(c-g)\ge2g>g$. This is impossible.
- If $g>c$, every digit of $x$ is at least $T-g\ge c$. Subtracting $c$ from each digit therefore needs no borrow and keeps every paired difference, so $y=x-cR_n$ satisfies $K_n(y)=K_n(x)=x-cR_n=y$. Conversely, if $y=K_n(y)$ has digits at most $9-c$, then $x=y+cR_n$ adds $c$ to each digit, $K_n(x)=y$, and $x=K_n(x)+cR_n<10^n$ is a fixed point without overflow. The digit sums satisfy $s(x)=s(y)+cn=9(\lceil n/2\rceil+z_0)+cn\ge H_n+cn$, where $z_0$ counts equal pairs.

This proves part 1, and with it part 3: a balanced fixed point overflows, so $x=K_n(x)+cR_n-10^n\equiv cn-1\pmod9$, because $K_n(x)\equiv0$ and $R_n\equiv n$. A balanced word is $\equiv0\pmod 9$.

For part 2, suppose $y=K_n(y)$ has every digit at most 6. The units column borrows and writes $10-g$, so $g\ge4$. With a borrow every later low column borrows again and writes $9-d_i\le6$, so $d_i\ge3$. An odd middle column would then write 9, so $n$ is even. The first high column writes $d_{m-1}-1$ and clears the borrow, and the rest write $d_j$. All digits lie in $[2,6]$. So $g=4$, and the digits include a 2, which needs $d_{m-1}=3$. With $a$ differences 4 and $b$ differences 3, the digits are one 2, $b-1$ threes, $a$ fours, $a-1$ fives and $b+1$ sixes. Pairing them from the outside gives differences $4$, then $b-1$ threes, then one 2, then $a-1$ ones. The 2 contradicts the gaps $\{3,4\}$. For $c\ge3$, part 1 would need such a $y$. The residue mod 3 follows from $cn-1\equiv2$. ∎

Part 2 is sharp. The classical words 6174, 631764, 63317664, … have largest digit 7, and part 1 turns them into the non-overflowing fixed points 7285, 742875, … at shift 1 and 8396, 853986, … at shift 2. These are the only non-overflowing fixed points at every width up to 37. Equivalently, by part 1, the 6174 family is the only family of ordinary fixed points without a digit 9 in that range. [Classical family and shift transfer](structural-analysis.md#3-shift-transfer-and-rigidity)

## Every balanced fixed point

[Theorem 1 of the balanced-fixed-point note](balanced-fixed-points.md) solved the digit-count equations together with the balance equation at shifts 4 and 7. The same construction, run at all nine positive shifts, covers 2,338,219 pairing and carry systems. Integer elimination decides all but eight. Those eight have a one-parameter rational solution line, and their integer points are found exactly. The result is the complete list at all widths.

| Shift | Widths with a balanced fixed point | Residue $n\bmod 9$ | Alone at its width? |
|---:|---|---:|---|
| 1 | every $n\equiv1\pmod9$ from 10 on except 19 and 55 | 1 | never |
| 2 | 14 (two), 23 (two), 41, 59, 77, 122, 185 | 5 | never |
| 3, 6, 9 | none (Theorem 1) | — | — |
| 4 | 7 | 7 | yes, 3974085 |
| 5 | 11 (three) | 2 | never |
| 7 | 4, 13, 22 | 4 | yes |
| 8 | none, although widths $\equiv8$ are allowed | — | — |

The equations also return the two-digit word 18 at shift 5, outside the range $n\ge3$. At shift 1 the widths 10, 28, 37, 46, 64, 73, 91 and 109 come from isolated solutions. Two unbounded families supply the rest. With gap counts in digit order 0 through 9 they are

$$(7+2k,2,0,0,15+3k,1+k,2,0,12+3k,2)\ \text{at}\ n=82+18k,$$
$$(11+2k,2,0,0,24+3k,1+k,2,0,21+3k,2)\ \text{at}\ n=127+18k,$$

with $k\ge0$; the odd family has sorted middle digit 5. Their members are checked literally up to width 400 and at widths 1126 and 1135. At shift 2, one of the two balanced fixed points at width 23 and those at 41, 59 and 77 lie on one line of gap counts, $(2,0,2,0,0,0,2,3,1,1)+k(1,0,3,0,0,0,3,-1,3,0)$, which stops when the gap-7 pairs run out.

The last column records uniqueness. At $(11,5)$, $(14,2)$ and $(23,2)$ the balanced fixed points share their width. Elsewhere a second fixed point comes from published families. At even widths of shifts 1 and 2 it is the transferred 6174 word. At odd shift-1 widths it is the cone $(a,2,0,0,3,2a,2,0,0,2)$ with $m=3a+9$. At odd shift-2 widths it is the row $(0,0,t,1,t-1,1,0,1,t-1,1)$ with $m=3t+2$. [Published cones](../release/STRUCTURAL_RESULTS.md#three-explicit-fixed-cones) · [Appendix A](../release/STRUCTURAL_RESULTS.md#appendix-a-families-and-witnesses-for-c0235689)

So for $n\ge3$ a balanced fixed point is the only fixed point at its width exactly at $(4,7),(7,4),(13,7),(22,7)$. With the necessity of balance, the congruence $c\equiv1\pmod3$ now splits into three statements. For $c\equiv0$, Theorem 1 excludes a balanced fixed point by hand. For $c=8$ there is none at any width. For $c=2$ and $5$, balanced fixed points exist but never alone. The last two come from the all-width equations rather than an argument.

**Cross-checks.** A separate C program enumerates every digit multiset at widths 3–26, 254,186,790 in all, and forms the columns of $D-A+cR_n$ without any paired differences. It reproduces the fixed-point counts of the Python check at widths 3–22. Up to width 26 it confirms the overflow statements and finds exactly the twelve balanced fixed points that the table places at widths 3–26. Direct enumeration of every gap word reproduces the table at thirteen larger widths in the allowed residue classes: $(41,2),(46,1),(59,2),(64,1)$ have exactly one balanced fixed point, and $(29,5),(32,2),(35,8),(38,5),(44,8),(47,5),(50,2),(53,8),(55,1)$ have none. Below width 38 the table agrees with the archived exhaustive census.

## Other bases

Parts 1 and 3 never use the base. In base $b$, a balanced fixed point, of digit sum $(b-1)\lceil n/2\rceil$, overflows and satisfies $cn\equiv1\pmod{b-1}$. What fails to transfer is the necessity of balance. The base scan in [OPEN_PROBLEMS.md](../OPEN_PROBLEMS.md#5-other-bases) lists 24 universal pairs with $n\ge5$ and $c\ge1$. All 24 were rechecked from scratch, and 21 of them lie outside the residue class, so their attractors cannot be balanced.

| Base | $(n,c)$ | Attractor | Digit sum minus $(b-1)\lceil n/2\rceil$ | $cn\bmod(b-1)$ |
|---:|---|---|---:|---:|
| 11 | (26,4) | 4430AA8777664422110A887545 | +3 | 4 |
| 8 | (17,3) | 33066654320777534 | +8 | 2 |
| 5 | (22,1) | 1044433221110443322212 | +5 | 2 |
| 5 | (19,1) | 1044332211044332212 | +2 | 3 |
| 7 | (5,5) | 41520 | −6 | 1 |

Inside the class, base 3 $(7,1)$ and base 4 $(5,2)$ are balanced and base 7 $(5,5)$ is not. The infinite families in base 3 (shift 2) and base 4 (shift 1) lie outside the class at every width, and the base-2 family has digit sum one below the minimum. Universality in general bases therefore does not force balance. In base 10 the necessity rests on the orbit checks of the four-start obstruction. Any proof of it must use the base, since the same statement fails in bases 5, 8 and 11.

## A near miss at width 49

Let $\delta=(0,1,-1,1,0,0,0,1,0,0)$: one more pair each of gaps 1, 3 and 7, one fewer of gap 2, and four more digits. In the pairings below, gaps 1, 2, 3 and 7 have lower endpoints 4, 3, 3 and 1. Each gap writes one low and one high output digit, and here the added outputs $(6,8)+(4,1)+(9,5)-(5,9)$ equal the added pair endpoints $(4,5)+(3,6)+(1,8)-(3,5)$. That is why each step stays fixed; all six points are checked literally. The offset $s(x)-H_n$ rises by one per step, since $7\cdot4\equiv1\pmod9$.

| Width | Fixed point of $F_{n,7}$ | Offset |
|---:|---|---:|
| 18 | 764332097754322088 | −1 |
| 22 | 7654332108776443220988 | 0 |
| 33 | 776443333220999777555433222210878 | −4 |
| 37, 41 | the next two points on the same line | −3, −2 |
| 45 | 776555443333221110888777666444433222210999878 | −1 |

The 22-digit attractor ends a two-point line, since the next step would need $-1$ gaps 2. A parallel line runs from width 33 to 45 and would reach balance at 49, which lies in the allowed class $49\equiv4\pmod9$. It also runs out of gap-2 pairs one step early. Up to width 181, the only shift-7 fixed points above width 22 within 5 of balance are the four points of this line and two with offset +5, at widths 24 and 33. Above width 45 every one has offset at least 14.

## What remains

- A hand proof that shifts 2, 5 and 8 never carry a lone balanced fixed point. Together with the necessity of balance, this would complete a conceptual account of $c\equiv1\pmod3$.
- A conceptual proof that universality forces balance in base 10. It has to use the base.
- The four balanced starts $2P_n,8P_n,9P_n,S_n$ at shift 7 and widths 20–69 have tails of up to 107 iterations ($n=61$) and periods of up to 110 ($n=50$). At every odd width $n\ge49$, $2P_n$ and $S_n$ first agree on step six. The width graph built from the decimal carries determines their eventual cycle and the time from merger to cycle entry. A coefficient modulo two decides fixed-point capture. A simple arithmetic description of the capturing widths remains open, as do comparable width rules for $8P_n,9P_n$ at odd widths and for the four starts at even widths. The number of capturing widths, though not their identity, follows from the visit density near the entrance targets. [Period and cycle](shift7-width-period.md) · [Fixed-point capture](shift7-width-parity.md) · [Capture statistics](shift7-capture-statistics.md)

## Reproduction

From the repository root, with Python 3.10+ (standard library) and a C compiler:

~~~sh
python3 -I notes/scripts/verify_overflow_residue.py          # about a minute; --quick skips base 11
gcc -O2 -o /tmp/overflow_brute notes/scripts/overflow_brute.c && /tmp/overflow_brute 26
gcc -O2 -o /tmp/fpw notes/scripts/fixed_points_at_width.c && /tmp/fpw 55 1
~~~

The Python verifier checks parts 1–3 exhaustively at widths 3–22 and on all 1,818 archived fixed points. It also rebuilds the balanced list from the equations, solves the eight rank-deficient systems exactly, exhibits the second fixed points, reruns universality for all 30 cross-base cases, and replays the near miss and the orbit statistics.

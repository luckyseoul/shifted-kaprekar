# Kaprekar shifts from π, the golden ratio and e

Every large-width limit of normalized outputs of the original repdigit rule is rational. Its full limit set has a simple description in terms of nonincreasing decimals. Allowing arbitrary additive offsets gives a different phenomenon. Two consecutive 17-digit blocks of $e$ each give a fixed point reached from **every one of the $10^{17}$ starting strings**. Using successive digits of $e$ as repdigit shifts brings all five-digit non-repdigits to **06174** on step 40.

## What limits can the original rule approach?

Normalize an $n$-digit output by dividing by $10^n$, and regard 0 and 1 as the same point since the map reduces modulo $10^n$. Let $\mathcal D$ consist of decimals $0.d_1d_2\ldots$ with $9\ge d_1\ge d_2\ge\cdots\ge0$.

**Theorem.** For a fixed repdigit shift $c$, the set of all possible limits as $n\to\infty$, allowing the starting string to vary with $n$, is exactly

$$
\{(v+c/9)\bmod1:v\in\mathcal D\}.
$$

Every such $v$ has at most nine strict digit decreases. Its tail is therefore constant, and its denominator divides $9\cdot10^k$ for some $k$. Varying $c$ gives a finite union of the displayed sets. In particular, a sequence of normalized fixed points of the original maps cannot tend to an irrational, even if its shifts vary.

**Proof.** Put $m=\lfloor n/2\rfloor$. Write the nonincreasing paired differences of the sorted input as the $m$-digit integer $a$, and write $v(a)$ for its width-$m$ reversal. Pairing the positional weights gives $K_n=10^{n-m}a-v(a)$. Consequently the normalized shifted output is

$$
\left(\frac{a}{10^m}+\frac c9-\frac{v(a)+c/9}{10^n}\right)\bmod1.
$$

The last fraction is at most $10^{-(n-m)}$. The decimal for $a/10^m$ followed by zeros belongs to $\mathcal D$. To see that this set is closed, take a subsequence of digit strings that stabilizes in each successive position. The limiting digits are still nonincreasing. Conversely, take the first $m$ digits of any member of $\mathcal D$ as the paired differences. Appending $n-m$ zeros realizes exactly those differences, and the formula converges to the claimed point. The contribution $v=0$ can equally be obtained modulo one using all-nine differences, so restricting the inputs to non-repdigits gives the same limit set.

The following are **consecutive attainable limits** around each fractional part when all ten repdigit shifts are allowed. The last column is the distance to the closer endpoint. This describes limits of one-step outputs. A finite-width output may enter a gap by up to $10^{-\lceil n/2\rceil}$ from its boundary.

| Fractional part | Lower limit | Upper limit | Nearest distance |
|---|---:|---:|---:|
| π − 3 | $2/15$ | $32/225$ | 0.000629569 |
| φ − 1 | $139/225$ | $232/375$ | 0.000256211 |
| e − 2 | $323/450$ | $6469/9000$ | 0.000495949 |

For a length-$k$ nonincreasing prefix of integer value $a$ and last digit $r$, the smallest continuation appends zeros and the largest repeats $r$. Both endpoints are attained. The verifier translates these intervals by multiples of $1/9$ and refines until they separate the named constant. The closest endpoints on the two sides are then exact.

## Using the digits as a fixed additive offset

Write $K_n(x)$ for descending sort minus ascending sort, retaining leading zeros. Given a block with numeric value $A$, iterate $G_{n,A}(x)=(K_n(x)+A)\bmod 10^n$. The initial tests used widths 5 through 22, with prefixes beginning at the first significant digit or the first fractional digit. Those two choices coincide for $\ln 2$ and Euler's constant $\gamma$. The seven sources were $\pi,\varphi,e,\sqrt2,\sqrt3,\ln2,\gamma$. We used truncation throughout. [Decimal reference for π, e and γ](https://dlmf.nist.gov/3.12) · [Golden ratio digits](https://mathworld.wolfram.com/GoldenRatioDigits.html)

These are all six successes in **216** direct-offset tests. The last column is the exact worst-case time to reach the fixed point.

| Source | Width | Digits used as $A$ | Universal fixed point | Steps |
|---|---:|---|---|---:|
| π, including 3 | 5 | `31415` | `95369` | 7 |
| φ, including 1 | 6 | `161803` | `881776` | 20 |
| ln 2, fractional | 8 | `69314718` | `42523481` | 10 |
| e, including 2 | 10 | `2718281828` | `0362277361` | 18 |
| e, including 2 | 17 | `27182818284590452` | `14838229273134774` | 14 |
| e, fractional | 17 | `71828182845904523` | `69383402843648944` | 33 |

Their digit sums are 32, 37, 29, 37, 75 and 85. All six differ from $9\lceil n/2\rceil$, the common digit sum of the five universal repdigit-shift constants at their respective widths.

We also tested whether a prescribed block $p$ could itself be the attractor for some offset. Fixedness forces a unique offset $A=(p-K_n(p))\bmod 10^n$. Global attraction is then a separate test. Of the same 216 prefixes, just **61803**, the first five fractional digits of $\varphi$, passes. Its required offset is **76861** and the sharp bound is **8**. Across all 100,000 five-digit offsets, 3,997 give a globally attracting fixed point. The corresponding 3,997 possible targets are distinct because a fixed target determines its offset. Five of the 60 distinct permutations of `31415` succeed as offsets. Four of the 120 permutations of `61803` succeed as targets, including leading-zero strings.

## How unusual is the 17-digit pair?

The two offsets from $e$ share the 16 middle digits of `271828182845904523`. Holding that overlap fixed, precisely 2, 3, 4 and 6 work on its left and only 3 works on its right. We also held the two outside digits fixed and shuffled the middle. Among 4,096 distinct rearrangements excluding the original, 18 succeeded on the left alone, 14 on the right alone and none on both. This controls the digit counts of each 17-digit block.

A follow-up tested the first **1,000 overlapping 17-digit windows** of each source, starting at its first significant digit. Each window was tested both as the offset and as the literal target under its unique compatible offset.

| Source | Successful offsets | Successful targets | Adjacent successful offsets, zero-based starts |
|---|---:|---:|---|
| π | 3 | 6 | — |
| φ | 1 | 1 | — |
| e | 6 | 3 | 0 and 1 |
| √2 | 2 | 2 | — |
| √3 | 4 | 2 | 589 and 590 |
| ln 2 | 1 | 4 | — |
| γ | 0 | 2 | — |

The $\sqrt3$ offsets are `70726401924910676` and `07264019249106768`. They attract to `69481833901454887` in at most 66 steps and `06129441226649879` in at most 26. For a literal π target, its window starting at 181 is `64462294895493038`. With offset `66707073907748817` that exact number attracts every start within 74 steps. The follow-up selected width 17 after observing the pair in $e$. The shuffle and window frequencies describe these finite searches. [All positive windows, offsets, targets and maximum-time witnesses](data/named-constant-attractors.csv)

## Original repdigit shifts and starting numbers

For **every width $n\ge5$**, neither prefix convention for any of the seven sources gives even a one-step output of any original map $F_{n,c}=(K_n+cR_n)\bmod 10^n$, $R_n=(10^n-1)/9$. This still holds after adding or subtracting a single repdigit modulo $10^n$, or cyclically relabeling every digit $a\mapsto(a+s)\bmod10$.

The proof uses the ascent bound. Three rises before the units digit, or two before it and a final rise greater than one, exclude an output and every extension of that prefix. This applies to each digitwise rotation as soon as a forbidden prefix appears. For an arithmetic translation $p+sR_n$, $-9\le s\le9$, an output would give $p\equiv K_n+(c-s)R_n$. Since $9R_n\equiv-1\pmod{10^n}$, at least one of $p-1,p,p+1$ would then be an ordinary repdigit-shift output. A digit in 1 through 8 after the forbidden prefix keeps a change of one from propagating into it, regardless of later digits. Across all cases these obstructions take over by width 11. The verifier checks every smaller relevant width exactly. [Ascent theorem](descending-runs.md) · [Inverse test](shift-recovery.md)

A separate finite check searched the first 1,000 starting positions of each decimal for the three published 7-, 13- and 22-digit attractors. It found zero matches, including after either kind of translation.

As **starts** in the three published maps, the fractional prefixes give the following hitting times.

| Source | (7,4) | (13,7) | (22,7) |
|---|---:|---:|---:|
| π | 11 | 11 | 21 |
| φ | 7 | 16 | 45 |
| e | 13 | 12 | 28 |

Only 2,306,681,309,994,858,412 of the $10^{22}-10$ non-repdigit starts take 45 or more steps at (22,7), about **0.0231%**. Every permutation of the digits of `6180339887498948482045` takes those same 45 steps because sorting gives the same first image and the fixed point has a different digit multiset. [Full hitting-time distribution](../independent-checks/step_distributions.txt)

## Using one fractional digit per step

At step $k$, use fractional digit $c_k$ in $F_{n,c_k}$. Track all non-repdigit starts. The entries are the first steps at which every start has the same **number**, after which all follow the same path.

| Source | 5 digits | 7 digits | 13 digits | 22 digits |
|---|---:|---:|---:|---:|
| π | 37 | 109 | 265 | 723 |
| φ | 79 | 120 | 138 | 388 |
| e | 40 | 86 | 60 | 312 |
| √2 | 21 | 74 | 204 | 651 |
| √3 | 36 | 82 | 98 | 243 |
| ln 2 | 39 | 159 | 67 | 414 |
| γ | 10 | 178 | 105 | 281 |

At width five, $e$ leaves exactly `70738` and `73708` after 39 steps. Both subtract to 83952. Digit 40 is 2, so adding 22222 gives **06174** modulo 100000. Digit 41 is 4 and the common path moves to **19387**. Of 10,000 shuffles of the first 39 digits with digit 40 fixed, 6,995 synchronized by step 40, 175 first synchronized on step 40, and 14 first synchronized there at `06174`.

For π, φ and e the common path is necessarily aperiodic. At widths at least three, a numeric output uniquely identifies the last repdigit shift. An eventually periodic output sequence would therefore yield an eventually periodic decimal expansion of the driving constant, contradicting its irrationality. This argument requires no assumption about digit frequencies. [Last-shift theorem](shift-recovery.md)

## Verification

For a fixed $A$, a subtraction value $u$ evolves by $u\mapsto K_n((u+A)\bmod10^n)$. Enumerating the nonincreasing paired differences includes every possible $u$, including zero. A nontrivial cycle or two fixed roots certify failure. With a single fixed root and maximum quotient depth $h$, the sharp numeric bound is $h+1$, since the final translation by $A$ is injective. The verifier independently checks each positive result by shrinking the entire numeric image until its first singleton and following the listed witness. For varying shifts the same injectivity identifies the first numeric agreement.

Run `python3 -I notes/scripts/named_constant_shifts.py` with Python 3.10+ and its standard library. Add `--catalog` to regenerate the CSV. The input file contains 1,024 fractional digits per constant, checked against lower and upper 4,096-bit MPFR evaluations and a separate mpmath evaluation. The shuffle seed is 6174. [Verifier](scripts/named_constant_shifts.py) · [Input digits](data/mathematical-constant-digits.txt)

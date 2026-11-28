# Why global attraction forces the ordinary minimum digit sum

For a decimal width $n\ge5$ and a positive repdigit shift $1\le c\le9$, let $F$ subtract the ascending arrangement from the descending arrangement, add $c(10^n-1)/9$, and keep the last $n$ digits. Leading zeros are retained. All starts and fixed points below are non-repdigits. Write $H_n=9\lceil n/2\rceil$, the least digit sum of any nonzero ordinary width-$n$ Kaprekar subtraction.

**Theorem.** If a fixed point $x$ has digit sum different from $H_n$, then either there is a second fixed point or one of four explicit starts of digit sum $H_n$ enters a cycle of period greater than one. Consequently a universally attracting fixed point must have digit sum $H_n$.

This is an independent computer-assisted proof of necessity. It uses the fixed-point equations and forward orbits. Its inputs contain no list of universal pairs, cutoff widths, previously found competing cycles or conjectured root digit sums. The four starts were selected from the following ten after their orbits were computed. [Verifier](scripts/verify_balance_obstruction.py) · [All fixed points and orbit witnesses for the singleton cases](data/balance-obstructions.csv)

## Four balanced starts

Put $m=\lfloor n/2\rfloor$, $B=10^{n-m}$ and

$$P_n=\frac{10^m-1}{9}(B-1),\qquad S_n=2P_n+(10^{m-1}-1)(B+1).$$

The four starts are **$2P_n,\ 8P_n,\ 9P_n,\ S_n$**. Replacing $2P_n$ with $6P_n$ also works.

These numbers come from the digit-reversal map. A descending word $a$ of $m$ paired differences gives the ordinary subtraction $Ba-\operatorname{rev}_m(a)$. Its zero diagonal is $a=\operatorname{rev}_m(a)$. A descending palindrome has equal first and last digit and hence all its digits are equal. Its nine nonzero words therefore give $P_n,2P_n,\dots,9P_n$. The tenth word moves one unit from the innermost gap of the all-2 word to its outermost gap. It reads $3,2,\ldots,2,1$ and gives $S_n$. This is the smallest positive constant gap on which that change preserves strict positivity of every gap. All ten ordinary subtractions have sum $H_n$ because none of their source gaps is zero. They are used as **starting numbers** for the shifted map. [Digit-reversal formula](kaprekar-structural-maps.md) · [Ordinary digit-sum formula](descending-runs.md)

## Independent proof over all widths

1. A universal map must have exactly one non-repdigit fixed point. Find every width with that property using the ten fixed-point digit-count equations alone. A nested pairing of the sorted digits specifies the input counts. The decimal carry rules specify the output counts, affine in the multiplicities after splitting the exceptional carry at coefficient 10. These equations apply to every positive shift. The low coefficients are at most 9 and receive no positive carry. In the high half the only delayed stabilization on repeating a coefficient occurs at 10 with incoming carry $-1$. The previously derived split into one copy or at least two covers this case. The enumeration imposes **no digit-sum equation**. [Construction of the equations](balanced-fixed-points.md#why-the-list-is-exhaustive-at-unbounded-width)
2. For each shift and parity form the integer relation $m\mapsto(z_0,\ldots,z_9)$ of fixed gap counts, with $m=\sum z_d$. Equal gap vectors yield the same numeric output, and a fixed numeric output recovers its gap vector. Take the union over all pairing and carry cases. At each $m$ the fiber is finite. The lexicographically least and greatest vectors agree precisely when the fiber has one element. Intersect the two graphs and impose only $2m+e\ge5$, where $e$ is the parity. Exact integer projection proves the result is bounded before any of its integer points are enumerated. Of 2,338,219 pairing and carry systems, 405 are feasible before the width restriction. Exactly **105** width/shift pairs have a sole fixed point at $n\ge5$. The largest such width is 171. [Projection code](scripts/project_singleton_widths.py) · [Integer Set Library manual](https://libisl.sourceforge.io/user.html)
3. From all ten starts at each of those 105 pairs, sort and subtract actual decimal words until one repeats. Compare the resulting orbits to the root and its digit sum. There are **102** unbalanced roots. For 101, some constant-gap start enters a competing cycle. At the remaining one, $S_n$ does. The escaping-start sets intersect $\{2P_n,8P_n,9P_n,S_n\}$ in every one of the 102 cases. This proves the theorem. A distinct fixed point already supplies a competing start whenever the fixed point is not unique.
4. The three remaining test suites reach the balanced roots at $(7,4),(13,7),(22,7)$. As a separate check of sufficiency, the verifier constructs every possible first output of each surviving map and repeatedly advances the entire image until only the reported fixed point remains. Thus, **under the unique-fixed-point hypothesis**, capture of the four starts, the root having digit sum $H_n$, and universality are equivalent on this decimal domain.

Four is sharp within the ten stated starts. Each row below shows *all* starts in that family which escape the indicated fixed point. The four rows impose disjoint requirements. Checking the other cases leaves exactly the two four-element choices above.

| Width | Shift | Unique fixed point | Escaping starts |
|---:|---:|---|---|
| 9 | 3 | 297530864 | $S_n$ |
| 10 | 7 | 7530864198 | $8P_n$ |
| 7 | 5 | 4975306 | $9P_n$ |
| 12 | 4 | 319955328866 | $2P_n,\ 6P_n$ |

At $(9,3)$, even **every** ordinary start whose positive source gaps differ by at most one reaches 297530864. The word 3221 has gap spread two and gives $S_9=322098777$. Three iterations take it to 307530854, followed by the cycle

$$307530854\to205531055\to887629878\to054432206\to985531077\to307530854.$$

The uniqueness hypothesis matters. At width 10 and shift 6 all ten starts reach 6307665197, whose digit sum is 50. Another fixed point is 6409753187. Here global attraction already fails at that second fixed point.

## What happens near the fixed point

Among the 102 unbalanced sole fixed points, **100 have a competing basin one unit digit edit away**. An edit raises or lowers one digit by one without wrapping. The sharp nearest distances for the two exceptions are two edits at $(10,7)$ and three at $(7,5)$. At each of the 102 nearest distances there are escaping starts on both sides of the root's digit sum. One strictly reduces its distance from $H_n$, and another moves it farther away.

For example, 297530864 has sum 44. Raising its 8 to 9 gives **297530964**, with the ordinary minimum sum 45. One iteration reaches the five-cycle above. Lowering the leading 2 to 1 instead gives **197530864**, with sum 43. It reaches the very same cycle in one iteration.

To certify minimality, search the histogram of the fixed word in increasing edit distance. Each move transfers one occurrence between neighboring digit bins. Any such path can be realized by edits to individual positions. Any sequence of position edits induces such a path. All permutations of a resulting histogram have the same first image. The verifier tests every smaller radius, excludes repdigits as escape witnesses, and records actual padded words in the two directions. [The two edit witnesses and the cycle certificate for each root](data/balance-obstructions.csv)

The necessity is specific to base 10. In bases 5, 8 and 11 there are universal maps whose width lies outside the class $cn\equiv1\pmod{b-1}$, so their attractors cannot be balanced. [Cross-base check](overflow-residue.md#other-bases)

The proof explains necessity through competing basins accessible from a fixed family of ordinary balanced starts. Its remaining finite step is the orbit check at the 105 singleton cases. A uniform carry-rule derivation of this escape property would give a case-free explanation. A [subsequent carry calculation](balanced-cycle-entry.md) constructs balanced one-step entrants into a competing two-cycle at every shift-7 width from 30 onward. The four specified starts can reach different cycles.

## Reproduction

From the repository root, the full check uses Python 3.10+ and the system Integer Set Library, available as libisl23 on Debian and Ubuntu. The second command replays all the archived orbit and edit witnesses and verifies the complete positive basins using the Python standard library.

~~~sh
python3 -I notes/scripts/verify_balance_obstruction.py
python3 -I notes/scripts/verify_balance_obstruction.py --orbits-only
~~~

A separate calculation used C++ to construct the digit equations and classified widths by intersections of the individual cases' domains and their internal multiplicities. It reproduced all 105 widths and fixed gap vectors. A column-carry implementation also reproduced all 1,050 balanced-start outcomes, the 102 archived cycle entries and periods, and the 204 local escape witnesses.

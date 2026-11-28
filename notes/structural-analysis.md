# Structural analysis: Open Problems 1, 2 and 4b

Notes written after the classification was published
([10.5281/zenodo.24251809](https://doi.org/10.5281/zenodo.24251809)). They
work on Open Problem 1 (why (7,4), (13,7) and (22,7)) and Open Problem 2 (why
c ≡ 1 (mod 3)), and they settle the conjecture in Open Problem 4b.

Labels:
- **Theorem / Proposition / Corollary**: proved here, and also checked by an
  exhaustive computation over small widths.
- **Observation**: computed evidence, no proof.

Scripts are in [`scripts/`](scripts/) and data in [`data/`](data/). Section 10
lists the commands that reproduce every number.

---

## Summary

1. **Explicit column formulas (§2).** For c ≥ 1, the output digit histogram of
   F_{n,c} is a "tent" on Z/9 built from the five mirror sums
   s_j = z_j + z_{9−j}. In the main regime (largest paired difference above c,
   smallest below c), at most three unit corrections are added, at the two ends
   of the borrow chain and the start of the carry chain. The other two regimes
   have similar explicit formulas. As a consequence, Φ_c depends only on s, four
   boundary values and, when v_max ≤ c, the count z_c. Every fixed point at a
   width can be found by searching about m⁴/24 mirror-sum vectors instead of
   about m⁹/9! states.
2. **Shift transfer (§3).** A numeric fixed point x with no digit 9 transfers to
   the fixed point x + R_n at shift c + 1. With no digit 0 it transfers to
   x − R_n at shift c − 1. If its largest paired difference is d_0, its state
   stays fixed over a run of 10 − d_0 shifts, clipped to 0–9. Fixed points
   whose digits span 0–9 are called *rigid*. Theorem 3.1 never transfers them.
   Among the rigid fixed points with 5 ≤ n ≤ 37, all but five are fixed for one
   shift only; the five exceptions are coincidences at n ≤ 11.
   All three universal attractors are rigid and fixed for their own shift only.
3. **Where c mod 3 enters (§4, §5).** In the main regime (largest paired
   difference above c, smallest below c), a zero digit can only be written at
   the end of the borrow chain, by difference c − 1, or at the start of the
   carry chain, by difference 10 − c. These two values form one mirror class,
   J(c) = {c − 1, 10 − c}. **J(c) consists of multiples of 3 exactly when
   c ≡ 1 (mod 3).** The other two regimes have extra zero sources (§5), but
   none of them helps shifts 4 and 7: every rigid fixed point of those two
   shifts contains a difference 3 or 6. In the column arithmetic, the residue of
   c mod 3 shows up in two places: J(c), and the digit sets of the two sectors
   (§4).
   - J(4) = J(7) = {3, 6}.
   - J(1) = {0, 9}. Every rigid state already contains a 9, so shift 1 gets
     its zero for free.
4. **Rigid fixed points are scarcest at c = 4 and c = 7 (§5).**
   Over 5 ≤ n ≤ 37 the counts per shift are 64, 169, 50, **24**, 272, 209,
   **19**, 115, 488 for c = 1, …, 9. Shift 4's other early fixed points are
   inherited from shift 3 through shift transfer (22 of its 46 for n ≤ 37).
   Shift 7 has few fixed points of either kind (27 for n ≤ 37).
5. **Near-repdigit dynamics (§6).** States that are a repdigit plus a defect of
   k nonzero differences follow a finite defect map. It does not depend on the
   width once m ≥ max(k + 1, |U|, |W|), where U and W are the defect's output
   digits above and below c; n ≥ 4k + 2 always suffices. With k ≤ 9 the map
   has fixed patterns only for c = 5 and c = 6; larger defects were not
   searched. The certified rays for shifts 5 and 6 are among them.
6. **Open Problem 4b is settled (§7).** The ten unanimous cycles for
   5 ≤ n ≤ 47 are all of them. For n ≥ 48, every F_{n,c} has a non-repdigit
   fixed point or two distinct attractors. The new ingredients:
   - The classical 6174 family shifted by R_n is fixed for c = 1 at every even
     width: 7285, 742875, 74428775, …
   - A 208-width certificate covers c = 4 and c = 7.
7. **Fixed-point-free widths (§7).** For n ≥ 5, F_{n,7} has no non-repdigit
   fixed point at exactly 24 widths, the largest being 81. F_{n,4} has none at
   exactly 8 widths, the largest being 25.
8. **Sharp two-fixed-point cutoffs (§9).**
   - **Shift 4:** every even width from 32 and every odd width from 45 has at
     least two non-repdigit fixed points. Widths 30 and 43 have exactly one.
   - **Shift 7:** the same holds from 172 (even) and 173 (odd). Widths 170 and
     171 have exactly one. The paper's odd cutoff was already least.
   - Below these cutoffs, 54 shift-7 widths have exactly one fixed point. A
     shorter certificate there needs families of cycles.
9. **Still open (§8, §9).**
   - Problem 2: the J(c) mechanism locates the congruence and matches the
     scarcity data. No proof yet shows that J(c) = {3, 6} rules out early
     two-fixed-point families.
   - Problem 1 asks for an arithmetic prediction of the three widths. A
     [center-column comparison](center-column.md) identifies the transitions
     that force global convergence at those widths.

---

## 1. Notation

- F_{n,c}(x) = (D_n(x) − A_n(x) + c·R_n) mod 10^n, with m = ⌊n/2⌋ and
  e = n mod 2.
- Paired differences: d_0 ≥ … ≥ d_{m−1}. The state is z_v = #{i : d_i = v}.
- Column coefficients, from the units column upward:
  c − d_0, …, c − d_{m−1}, [c if e = 1], c + d_{m−1}, …, c + d_0.
  The lower m columns are the *low half*; the upper m columns are the *high
  half*.
- Mirror sums: s_j = z_j + z_{9−j} for j = 0, …, 4. The *class* of a difference
  d is min(d, 9 − d).
- Boundary values:
  - v_max and v_min: the largest and smallest differences present.
  - v_f: the largest present difference below c.
  - v_g: the smallest present difference that is at least 10 − c.
- r(k) = ((k − 1) mod 9) + 1 ∈ {1, …, 9} is the representative of k mod 9.
- dist(k, c) = min((k − c) mod 9, (c − k) mod 9) ∈ {0, …, 4}.
- A state or fixed point is *rigid* when z_9 ≥ 1, that is, when its digits
  include both 0 and 9.

## 2. Column formulas and the mirror-sum reduction

**Bulk digits.** Consider a low-half column with difference d. If it lies inside
a borrow run (borrow in = borrow out = 1, which happens when d ≥ c), it writes
c − d − 1 + 10 = r(c − d). Below the run (d < c, no borrow) it writes
c − d = r(c − d).

The high half behaves the same way:
- below the carry run (c + d ≤ 9), a column writes c + d = r(c + d);
- inside the run (carry in = carry out = 1), it writes c + d + 1 − 10 = r(c + d).

The middle column writes c. So every column away from the ends of the two chains
writes the representative of c ∓ d.

**Lemma 2.1 (bulk histogram).** If every column wrote its bulk digit, the output
histogram would be

  b(s)[k] = s_{dist(k,c)} for k ≠ c,  b(s)[c] = 2s_0 + e  (k = 1, …, 9),

with no zeros. A pair with difference d contributes r(c − d) and r(c + d). These
are the two residues at distance min(d, 9 − d) from c on Z/9.

**Corrections.** Each item says what one column writes in place of its bulk
digit.
- **B1, borrow start.** The units column, when v_max > c, writes
  c − v_max + 10 = r(c − v_max) + 1.
- **B2, borrow end.** The first low column with d < c after a borrow run writes
  c − v_f − 1 = r(c − v_f) − 1. Its difference is v_f because d decreases
  upward.
- **B3, unborrowed run.** When v_max ≤ c, the run d = c has no borrow and writes
  0 instead of r(0) = 9, in all z_c columns.
- **B6, carry start.** The first high column with c + d ≥ 10, which has d = v_g,
  writes c + v_g − 10 = r(c + v_g) − 1.

**Theorem 2.2 (regime formulas).** Let 1 ≤ c ≤ 9 and let z be a non-repdigit
state with mirror sums s. Write δ(k → k ± 1) for "one digit moves from k to
k ± 1", and treat any term involving v_g as absent when no difference
d ≥ 10 − c is present.

- **(A) v_max > c > v_min:**
  h = b(s) + δ(r(c − v_max) → +1) + δ(r(c − v_f) → −1) + δ(r(c + v_g) → −1).
- **(B) v_max ≤ c:**
  h = b(s) with z_c digits moved from 9 to 0, + δ(r(c + v_g) → −1).
- **(C) v_min ≥ c and v_max > c (the borrow chain crosses the middle):**
  h = b(s) + δ(r(c − v_max) → +1), plus one of:
  - e = 1: the middle writes c − 1, so δ(c → −1); then B6 as in (A);
  - e = 0 and c + v_min ≤ 9: the first high column writes c + v_min − 1, so
    δ(c + v_min → −1); then B6 as in (A);
  - e = 0 and c + v_min = 10: the first high column writes 9 instead of 1, and
    the carry chain starts at the next column, so δ(1 → 9) + δ(r(c + d′) → −1),
    where d′ is the difference of that next column;
  - e = 0 and c + v_min ≥ 11: the first high column absorbs the borrow and
    starts the carry chain, so one digit moves from r(c + v_min) to
    r(c + v_min) − 2.

  In the third case every present difference is ≥ 10 − c, so its mirror
  partner (≤ c − 1) is absent and z, hence d′, is determined by s. Regime C
  therefore also depends only on s and the boundary values.

*Proof.* In (A) the borrow chain runs from the units column, where B1 applies,
through every column with d ≥ c. It ends at the first column with d < c, where B2
applies. The remaining low columns and the middle column get no borrow. In the
high half, d increases upward, so the columns with c + d ≥ 10 form one run
reaching the top. It starts at v_g, where B6 applies, and its final carry is the
overflow ε. In (B) no column borrows at all. In (C) every low column borrows,
so the borrow reaches the middle column (e = 1) or the first high column
(e = 0), and the four cases are the possible outcomes of that column. Every other
column writes its bulk digit. ∎

Check (`check_formulas.py 8`, all c, both parities, every state with m ≤ 8): (A)
holds on 505,832 states, (B) on 184,574 and (C) on 97,076, with no exception.

**Corollary 2.3 (mirror-sum reduction).** For c ≥ 1, Φ_c(z) depends only on s(z)
and on (v_min, v_max, v_f, v_g, z_c·[v_max ≤ c]).

`mirror_sum_check.py` checks this for every state with m ≤ 9: 92,368 states per
shift and parity, and no conflicts for c = 1, …, 9. Shift 0 also needs z_0,
because there the runs d = 0 and d = 9 behave differently. The check finds
33,162 conflicts per parity for c = 0 without it.

**Corollary 2.4 (complete fixed-point solver).** In regimes A and B, a fixed
point satisfies z = PD(h(s, boundary values)), where PD pairs the largest digit
with the smallest. So enumerating every s with Σs = m together with the few
boundary values finds every fixed point in these regimes. Regime C has support in
{c, …, 9} and is enumerated directly.

`fixed_point_solver.py validate` reproduces the exhaustive fixed-point lists in
all 307 cases available: c = 1, …, 9 for 5 ≤ n ≤ 37, and c = 7 for
38 ≤ n ≤ 47. At n = 80 the solver searches C(44,4) = 135,751 mirror-sum
vectors. The state space there has C(49,9) ≈ 2.05·10⁹ states.

## 3. Shift transfer and rigidity

**Theorem 3.1.** F_{n,c+1}(x) ≡ F_{n,c}(x) + R_n (mod 10^n).
- If F_{n,c}(x) contains no digit 9, then F_{n,c+1}(x) is F_{n,c}(x) with every
  digit raised by one, and Q(F_{n,c+1}(x)) = Q(F_{n,c}(x)).
- Symmetrically, if F_{n,c}(x) contains no 0, it transfers down to c − 1.

*Proof.* The congruence is immediate from the definition. Adding 11…1 to a
number with no digit 9 produces no carry, and a common shift of all digits leaves
the paired differences unchanged. ∎

Check: every case with m ≤ 7 (220,366 transfers), and every fixed point with
5 ≤ n ≤ 37 (1,764 transfers).

**Corollary 3.2.** Let z be fixed for shift c, and let its fixed point have
digit range [lo, hi]. Then z is fixed for every c′ with
c − lo ≤ c′ ≤ c + 9 − hi. Since hi − lo = d_0, this is a run of 10 − d_0
consecutive shifts, cut to the range 0–9. The same holds for cycles, using the
union of the ranges along the orbit. A rigid fixed point (d_0 = 9) is never
transferred. It can still be fixed for a second, non-adjacent shift by
coincidence. Among the fixed points with 5 ≤ n ≤ 37 this happens for five
rigid states, all with n ≤ 11; for example, z = (0,1,0,1,0,1,0,1,0,1) at n = 10
is fixed for shifts 0, 1 and 7. The three universal attractors are fixed for
their own shift only.

**Observation 3.3 (shared fixed points, 5 ≤ n ≤ 37).** Every non-rigid fixed
point falls into one of these groups:

| Fixed for shifts | Fixed points | What they are |
|---|---:|---|
| 0, 1, 2 | 16 | the 6174 family at even n (Example 3.4) |
| 3, 4 | 22 | unit-sector states of shift 3, differences mainly 1, 5, 7 (§4) |
| 6, 7 | 7 | sporadic |
| 7, 8, 9 | 1 | sporadic |
| 8, 9 | 22 | rays and sporadic points |
| 9 only | 45 | digits 0–8: a 0 blocks transfer down, and there is no shift 10 |

**Example 3.4 (the 6174 family).** The classical Kaprekar fixed points 6174,
631764, 63317664, … have paired differences (6, 3^{m−2}, 2) and digits in
[1, 7]. The same paired-difference states give the following shifted fixed points.

- c = 1: 7285, 742875, 74428775, …
- c = 2: 8396, 853986, 85539886, …

This is checked for every even n from 4 to 400.

**Corollary 3.5 (neighbour test).** Suppose (n, c) is universal with a rigid
attractor. Then every attractor of F_{n,c−1} must write a 9 somewhere on its
orbit, and every attractor of F_{n,c+1} must write a 0. Otherwise it transfers
to c as a second attractor.

The test holds for every attractor of the neighbouring shifts at all three
universal widths:
- n = 7: shifts 3 and 5;
- n = 13 and n = 22: shifts 6 and 8.

## 4. Bulk conjugacy and the mod-3 sectors

**Proposition 4.1.**
- **(a) Conjugate shifts share their bulk.** The map k ↦ 10 − k carries b(s)
  for shift c to b(s) for shift 10 − c. Paired differences do not change under
  an order-reversing affine map of the digits, so c and 10 − c have the same
  bulk dynamics. The conjugate classes are {1, 9}, {2, 8}, {3, 7}, {4, 6} and
  {5}.
- **(b) The corrections do not match.** Reflecting shift c's output by
  k ↦ 10 − k gives the bulk of shift 10 − c plus corrections of signs
  (−1, +1, +1). Shift 10 − c itself applies corrections (+1, −1, −1) at its own
  boundary columns. So conjugate shifts agree in the bulk, while their boundary
  corrections have opposite signs and in general sit at different columns. The zero digit is the extreme case: a 0 at the bottom of
  the order reflects to 10, which is not a digit.
- **(c) Conjugation and residues mod 3.** Since c + (10 − c) ≡ 1 (mod 3),
  conjugation swaps residues 0 and 1 and fixes residue 2. The residue-1 shifts
  1, 4, 7 are exactly the partners of 9, 6, 3.
- **(d) Class doubling and sector digit sets.** If the two bulk digits of a
  class-j pair end up paired with each other, the new difference lies in class
  2j. On (Z/9)/±1 the classes 0 and 3 are fixed, and 1 → 2 → 4 → 1.
  - The 3-divisible classes {0, 3} write digits ≡ c (mod 3).
  - The unit classes {1, 2, 4} write digits ≢ c (mod 3).
  - So each sector's digit set depends only on c mod 3. The unit sector uses
    {2,3,5,6,8,9} when c ≡ 1, {1,2,4,5,7,8} when c ≡ 0, and {1,3,4,6,7,9} when
    c ≡ 2.
  - The first two sets differ by +1. This is why five rays of shift 3 with
    differences in {1, 5, 7} transfer to shift 4 (Theorem 3.1); they are listed
    in §7.

A similar doubling governs the classical four-digit map. In every odd base
B > 3, Chen, Ono, Schwartz and Thakur show that every nonconstant orbit enters,
within three steps, a region on which the map is conjugate to projective
doubling {[r],[s]} ↦ {[2r],[2s]} on residue classes mod B (J. Integer Seq. 29
(2026), Article 26.4.7; reference [20] of the paper). Here the doubling acts on
mirror classes mod 9, and only in the bulk; the boundary corrections of §2 break
it.

## 5. Where zeros come from

**Proposition 5.1.** Let 1 ≤ c ≤ 8 and let z lie in regime A
(v_max > c > v_min). The output contains a 0 exactly at the B2 column when
v_f = c − 1, and at the B6 column when v_g = 10 − c. In particular it has at
most two zeros.

*Proof.* Bulk digits lie in 1–9. B1 writes r(c − v_max) + 1, which is at most
9, because r(c − v_max) = 9 would force v_max ≡ c (mod 9). B2 writes 0 exactly
when r(c − v_f) = 1, that is, when v_f = c − 1. B6 writes 0 exactly when
r(c + v_g) = 1, that is, when v_g = 10 − c, since 10 ≤ c + v_g ≤ 18. ∎

**Proposition 5.1′ (zeros in the other regimes).**
- **Regime B (v_max ≤ c):** zeros exactly at the z_c columns of the unborrowed
  run d = c (B3), and at the B6 column when v_g = 10 − c.
- **Regime C (v_min ≥ c, v_max > c):** zeros only at
  - the carry-start column when its difference is 10 − c (when e = 0 and
    v_min = 10 − c, the chain starts one column late);
  - the middle column, when c = 1 and e = 1;
  - the first high column, when e = 0 and v_min = 11 − c. This needs every
    difference to be ≥ 11 − c ≥ c, so it happens only for c ≤ 5.
- Whenever v_max > c (regimes A and C) an output has at most two zeros.

Example: F_{6,2}(999000) = 220223. Every difference is 9 = 11 − 2, so this is
regime C with e = 0, and the zero comes from the first high column, not from
J(2) = {1, 8}.

*Proof.* In (B) no column borrows: a low column writes c − d, which is 0 exactly
when d = c, and the high half is as in (A). In (C) the low half lies inside the
borrow chain and writes digits in 1–9. The middle writes c − 1, which is 0 only
for c = 1. When e = 0 the first high column writes (c + v_min − 1) mod 10. That
is 0 exactly when c + v_min = 11, and in that case the carry chain starts there,
so B6 writes no second zero. When c + v_min = 10 the column writes 9 and the
chain starts at the next column, which writes 0 exactly when its difference is
10 − c. ∎

Check (`check_formulas.py 8`): all 788,005 zero digits of all outputs with
m ≤ 8 fall under Proposition 5.1 or 5.1′. No output with v_max > c has more
than two zeros.

**Definition.** J(c) = {c − 1, 10 − c}. Because (c − 1) + (10 − c) = 9, J(c)
is a single mirror class, and its class index is ≡ ±(c − 1) (mod 3).

**Corollary 5.2.** J(c) consists of multiples of 3 exactly when c ≡ 1 (mod 3).

| c | J(c) | Class | Multiples of 3 |
|---:|---|---:|---|
| 1 | {0, 9} | 0 | yes |
| 2 | {1, 8} | 1 | no |
| 3 | {2, 7} | 2 | no |
| 4 | **{3, 6}** | 3 | **yes** |
| 5 | {4, 5} | 4 | no |
| 6 | {5, 4} | 4 | no |
| 7 | **{6, 3}** | 3 | **yes** |
| 8 | {7, 2} | 2 | no |
| 9 | {8, 1} | 1 | no |

Shift 9 is a special case: its rigid states lie in regime B, and their zeros come
from the B3 run d = 9, plus B6 when the difference 1 is present.

**Corollary 5.3 (zero supply of rigid states).** Let z be rigid (z_9 ≥ 1).
- **c = 9:** z lies in regime B. The run d = 9 writes z_9 zeros, and B6 adds
  one when the difference 1 is present.
- **1 ≤ c ≤ 8:** v_max = 9 > c, so z lies in regime A or C. Every output then
  has at most two zeros, so z_9 ≤ 2 for every rigid fixed point.
- **c = 1:** 9 is the only difference ≥ 10 − c, so the carry chain starts on a
  difference 9 = 10 − c and writes a zero, in every rigid state with m ≥ 2.
  (In regime C with e = 0 and every difference 9, it starts one column late.)
- **2 ≤ c ≤ 8, regime A:** a zero needs a difference from J(c) at the right
  boundary position (Proposition 5.1). In regime C it can also come from the
  first high column, as in F_{6,2}(999000) = 220223 (Proposition 5.1′).
- **c ∈ {4, 7}:** every rigid *fixed point* contains a difference 3 or 6.

*Proof of the last item.* In regime A this is Proposition 5.1. Regime C has no
fixed point for c = 7: when every difference is ≥ 7, every output digit is ≥ 3,
so no output difference reaches 7.

For c = 4, a regime-C zero comes either from the carry start on difference 6,
or from the first high column when e = 0 and v_min = 7. In the second case:
- every difference is 7, 8 or 9;
- the low half writes digits in [4, 7];
- the high half writes one 0, then digits in [2, 4].

So for m ≥ 2 the second pair has difference at most 7 − 2 = 5 < 7, and z is not
fixed. ∎

**Observation 5.4 (rigid fixed points, 5 ≤ n ≤ 37, 33 widths).**

| c | Rigid fixed points | Widths with ≥ 1 | Every width has ≥ 1 from | Widths with ≥ 2 |
|---:|---:|---:|---:|---:|
| 1 | 64 | 31 | 8 | 19 |
| 2 | 169 | 28 | 12 | 27 |
| 3 | 50 | 27 | 15 | 16 |
| **4** | **24** | **18** | **32** | **5** |
| 5 | 272 | 32 | 6 | 30 |
| 6 | 209 | 30 | 8 | 28 |
| **7** | **19** | **15** | **37** | **3** |
| 8 | 115 | 29 | 15 | 24 |
| 9 | 488 | 32 | 7 | 31 |

Shift 9 also has 45 fixed points with digits 0–8. They cannot transfer in
either direction, so in effect they are rigid as well.

The solver extends the census to n ≤ 100 (`rigid_census.py`,
`data/rigid_census_c{4,7}_n5-100.txt`):
- **c = 4:** a rigid fixed point at every width 44 ≤ n ≤ 100.
- **c = 7:** in the range 48 ≤ n ≤ 100, no rigid fixed point at
  n ∈ {50, 52, 53, 54, 62, 63, 70, 71, 72, 80, 81, 90}. From 91 on, the shift-7
  cone supplies one at every width.

**What this says about the congruence.** The shifts whose zero class is {3, 6}
are exactly the two shifts poor in rigid fixed points, and exactly the two
universal shifts. The classification's condition c ≡ 1 (mod 3) splits in two:
- "J(c) consists of multiples of 3" is the congruence itself;
- "J(c) ≠ {0, 9}" removes shift 1. Shift 1 gets a zero from its ever-present 9,
  is rich in rigid fixed points, and is never universal for n ≥ 5.

All other shifts are rich in rigid fixed points and lose universality early.

## 6. Near-repdigit dynamics

**Theorem 6.1 (corrected in revision 2).** Let c ≥ 1 and
D = (d_0 ≥ … ≥ d_{k−1} > 0). Running the column rule on D alone gives 2k + 1
digits:
- k low-half digits;
- k high-half digits;
- the first zero column, which writes c − 1 if the borrow chain reaches it and c
  otherwise.

Let U and W be those of these digits that lie above and below c. If z has
nonzero part D and

  m ≥ max(k + 1, |U|, |W|)  (m = ⌊n/2⌋),

then the nonzero part of Φ_c(z) is D′. Here D′ pairs U (in descending order)
with W (in ascending order) and pairs the surplus with c. It depends only on D
and c. Since |U| + |W| ≤ 2k + 1, the condition n ≥ 4k + 2 always suffices.

*Proof.* With m ≥ k + 1 there is a zero column in the low half. The borrow chain
from the units column ends there at the latest, because c − 0 − 1 ≥ 0. The other
zero columns and the middle column write c, and the carry chain starts at a
nonzero high column. So every digit other than the 2k + 1 above is c.

Sorting puts U at the top, W at the bottom and the c's between them. Pair i
joins the i-th largest and the i-th smallest digit. When |U| ≤ m and |W| ≤ m,
every digit of U lies on the top side of a pair and every digit of W on the
bottom side. So the pairs are (U_i, W_i), then the surplus against c, then
(c, c). ∎

**The bound is needed.** Take c = 1 and D = (2, 1, 1). The column rule gives
U = {9, 9, 9, 3, 2, 2} and W = {0}, so the theorem needs m ≥ 6.
- At n = 10 (m = 5) one digit of U falls into the bottom half, and the image is
  (9, 8, 8, 2).
- From n = 12 on, the image is (9, 8, 8, 2, 1, 1).

The first version of this note claimed the bound n ≥ 2k + 4; this example
refutes it.

Check (`near_repdigit.py 9`):
- For all 48,619 patterns with k ≤ 9 and all nine shifts, the defect map agrees
  with the real map at five widths from the threshold up. That is 2,187,855
  comparisons, with no mismatch.
- For 294,873 pattern–shift pairs the real image differs somewhere between
  n = 2k + 2 and the threshold, so the bound cannot be dropped.

**Fixed patterns and cycles with defect size k ≤ 9.** Larger defects were not
searched, and nothing below is a statement about them.
- **c = 5, fixed:** (9, 4, 2), and (9, 6^j, 5, 2, 1) for 0 ≤ j ≤ 5, which is the
  search limit. A direct computation extends the second pattern to every j ≥ 0.
  Its image pairs (9,0) → 9, j × (8,2) → 6, (7,2) → 5, (6,4) → 2 and
  (6,5) → 1, with |U| = k and |W| = k − 1, so it needs only one zero pair. It is
  a two-parameter family: j, and the number of zero pairs.
- **c = 5, cycles:**
  - the 3-cycle (3, 2^j) → (6, 4^j) → (9, 8^j) → (3, 2^j). The search finds it
    for 1 ≤ j ≤ 8, and the same direct computation gives it for every j ≥ 1;
  - a 4-cycle through (5,2,2);
  - 5-cycles through (5,5,2,1) and (7,4,3,1);
  - a 21-cycle through (5,2).
- **c = 6, fixed:** (9,6,4,1), (9,7,4,3,1), (9,7,5,3,2), (9,9,5,4,3,3),
  (9,9,6,5,4,3,2,1) and (9,9,6,6,5,4,2,2,2). No cycle with k ≤ 9.
- **c ∈ {1, 2, 3, 4, 7, 8, 9}:** no fixed pattern and no cycle with k ≤ 9.
  Every orbit that starts with k ≤ 9 reaches a defect larger than 9. It cannot
  reach the repdigit, because the units column never writes c.

Each listed pattern and cycle was also checked on the real map at its own
threshold, for both parities.

The paper's certified rays are (9,4,2) and (9,5,2,1), the j = 0 member, for
shift 5, and (9,6,4,1) and (9,7,4,3,1) for shift 6. Every fixed pattern found
contains a J(c) difference, and that difference writes the 0 that pairs with the
9. In the c = 6 list, the 4 = 10 − c acts at B6 and the 5 = c − 1 at B2. The
conjugate shift 4 has no fixed pattern with k ≤ 9.

## 7. Open Problem 4b settled

**Theorem 7.1.** For n ≥ 5, F_{n,c} has a unanimous cycle exactly at:

(5,1), (5,2), (6,7), (7,0), (7,3), (7,7), (8,7), (9,4), (10,4), (17,7).

*Proof.* For n ≤ 47 this is the exhaustive enumeration. For n ≥ 48 we show that
every F_{n,c} has a non-repdigit fixed point or two distinct attractors; either
one rules out a unanimous cycle.

- **c ∈ {0, 2, 3, 5, 6, 8, 9}:** two fixed points for n ≥ 28, from the paper's
  certificate.
- **c = 1, odd n:** two fixed points for n ≥ 25, from the paper.
- **c = 1, even n:** the 6174 family shifted by R_n (Example 3.4) is fixed at
  every even n ≥ 4. The paper excluded even c = 1 from universality using the
  seven-cycle alone; this supplies the missing fixed point.
- **c = 4, 48 ≤ n < 124 (even) / 131 (odd):** one fixed point at each of the 79
  widths: 73 from the paper's shift-4 cone and 6 from one of five shift-3 rays
  that transfer by Theorem 3.1. The rays are listed as (z_0, …, z_9), with
  m = ⌊n/2⌋ and t = ⌊m/3⌋:

  | Parity | m (mod 3) | z | Fixed for c = 4 exactly when |
  |---|---|---|---|
  | even | 0 | (0,t,0,0,0,t,0,t−1,1,0) | t ≥ 2 (n ≥ 12) |
  | even | 1 | (2,t−3,0,0,4,t−3,0,t,1,0) | t ≥ 4 (n ≥ 26) |
  | even | 2 | (1,t−1,0,0,2,t−1,0,t,1,0) | t ≥ 2 (n ≥ 16) |
  | odd | 1 | (1,t−2,0,0,3,t−2,0,t,1,0) | t ≥ 3 (n ≥ 21) |
  | odd | 2 | (0,t,0,0,1,t,0,t,1,0) | t ≥ 1 (n ≥ 11) |

  "Exactly" counts parameters with nonnegative coordinates: each smaller such
  t fails (`certify_rays.py`).

- **c = 7, 48 ≤ n < 182 (even) / 173 (odd):** one fixed point at 120 widths.
  - 114 come from the cone. The solver supplies rigid fixed points at n = 51,
    60 and 61. The unit-sector ray (1,t−2,1,0,1,t−1,0,t−2,2,0) covers
    n = 6t ∈ {54, 72, 90}.
  - At the remaining nine widths, 50, 52, 53, 62, 63, 70, 71, 80 and 81, there
    is no non-repdigit fixed point (Corollary 7.2). There, two distinct cycles
    were found from random starts and verified exactly.
- **c = 4 and c = 7 above their cutoffs:** two fixed points on the cones, from
  the paper.

The witnesses are in `data/unanimous-cycles-certificate.json`.
`verify_unanimous_certificate.py` checks them with its own implementation of F,
sharing no code with the rest of the repository. It also confirms that all 208
required widths are covered. ∎

**Corollary 7.2 (fixed-point-free widths).** For n ≥ 5:
- F_{n,7} has no non-repdigit fixed point exactly for n ∈ {6, 7, 8, 15, 16, 17,
  20, 21, 23, 26, 32, 34, 35, 40, 44, 50, 52, 53, 62, 63, 70, 71, 80, 81};
- F_{n,4} has none exactly for n ∈ {5, 6, 8, 9, 10, 14, 15, 25}.

*Proof.* For n ≤ 47 this is the enumeration. For n ≥ 48 the certificate supplies
a fixed point everywhere except at the nine shift-7 widths. At those widths:
- the solver finds no fixed point in regimes A or B;
- regime C is empty for c = 7. When every difference is ≥ 7, every output digit
  is ≥ 3, so no output difference reaches 7. ∎

## 8. Open Problem 1: what the structure says about the three pairs

**The attractors.** Each universal attractor is rigid, and gets its zero digits
from J(c) = {3, 6}.

| (n, c) | Attractor | Paired differences | Zeros |
|---|---|---|---|
| (7, 4) | 3974085 | (9, 5, 3) | one, from B2 at v_f = 3 (4 − 3 − 1 = 0) |
| (13, 7) | 7642097543088 | (9, 8, 6, 4, 3, 2) | two, from B2 at v_f = 6 and B6 at v_g = 3 |
| (22, 7) | 7654332108776443220988 | (9, 8, 7, 6, 5, 5, 4, 3, 3, 1, 0) | the same two |

For (13, 7) and (22, 7), the two zeros pair with 9 and 8, which reproduces
d_0 = 9 and d_1 = 8. The solver confirms that each attractor is the only fixed
point at its width, in agreement with the enumeration.

**One fixed point is common; no cycles is rare.** Widths where shift 4 or 7 has
exactly one fixed point occur often (Observation 5.4 and the census). In every
such width except 7, 13 and 22 a cycle is present. A comparison with the
neighbor of opposite parity identifies how the middle column breaks each old
cycle. Prescribing that column at 8, 23 or 56 states respectively forces
global convergence even with arbitrary parity choices elsewhere.
[Proof and verifier](center-column.md)

**The c·n ≡ 1 (mod 9) observation.**
- Every rigid fixed point with c ≥ 1 has ε = 1, because the top column has
  c + 9 + (carry) ≥ 10. So x* ≡ c·n − 1 (mod 9), and the observation says that
  the three attractors are multiples of 9.
- Mean attractor counts for 5 ≤ n ≤ 37, grouped by c·n mod 9:
  - c = 4: residue 1 averages 2.50 attractors; the other residues average 2.67
    to 5.00.
  - c = 7: residue 1 averages 2.67; the others average 2.75 to 4.67.
- The residue-1 widths are slightly below average but not separated from the
  rest. The residue-1 pairs (16,4), (25,4), (34,4) and (31,7) are not universal.
- No mechanism was found. Under a naive independence model, three of three
  landing in one residue class has probability about 1/81.
- *Update (28 November 2026).* Explained, given the necessity of balance from
  [balance-obstruction.md](balance-obstruction.md). Every balanced fixed point
  overflows, rigid or not, so a balanced width satisfies c·n ≡ 1 (mod 9).
  [Proof and complete list of balanced fixed points](overflow-residue.md)

**(13, 7) and (22, 7) are not on one unbounded affine ray of count vectors.**
Their count vectors are z = (0,0,1,1,1,0,1,0,1,1) at m = 6 and
z = (1,1,0,2,1,2,1,1,1,1) at m = 11. Any ray containing both lies on the line

  z(λ) = (0,0,1,1,1,0,1,0,1,1) + λ·(1,1,−1,1,0,2,0,1,0,0).

On that line z_0 = λ and z_2 = 1 − λ, so a nonnegative point needs 0 ≤ λ ≤ 1.
The direction has entries ±1, so an integer point needs integer λ. The only count
vectors on the line are therefore the two attractors (λ = 0 and λ = 1); going
toward larger m, z_2 turns negative at once. Hence no unbounded affine ray of
count vectors contains both. Families with two or more parameters are not
excluded.

Two further observations, not proofs:
- Their boundary data differ: v_min is 2 against 0, z_7 is 0 against 1, and the
  parities differ.
- In mirror-sum coordinates the line does continue, as
  s(λ) = (1,1,1,2,1) + λ·(1,1,0,1,2). At λ = 2 (m = 16) the solver finds no
  fixed point with s = (3,3,1,4,5), for n = 32 or n = 33. The only fixed point at
  n = 31 is the rigid state (0,2,3,1,1,2,1,3,0,2).

## 9. Open Problem 2: status

**Established.**
- c enters the column arithmetic in two ways:
  - the tent arrangement, which is shared within each conjugate pair;
  - the boundary corrections at the chain ends (B1, B2, B6 in regime A; B3 and
    B6 in regime B; the middle or first high column, plus B1 and B6, in
    regime C).
- The zero-producing class J(c) consists of multiples of 3 exactly when
  c ≡ 1 (mod 3), and for shifts 4 and 7 every rigid fixed point uses it
  (Corollary 5.3).
- The early two-fixed-point families of the seven shifts outside {1, 4, 7} are
  rays: 60 ray states in the certificate, of which 46 are rigid. The other 14
  are shared:
  - with shift 1: the 6174 family, from shifts 0 and 2;
  - with shift 4: the unit-sector rays of shift 3;
  - with shift 9: rays of shift 8.
- The residue-1 shifts get their early fixed points by transfer:
  - shift 1 from shifts 0 and 2;
  - shift 4 from shift 3, through five rays.
  - Shift 7 inherits none of the certified rays.

**Missing.** A proof that J(c) = {3, 6} prevents rigid two-fixed-point families
below some explicit width. The naive argument fails: the conjugate shifts 3 and
6 also get their zeros from bounded defects. For example, every near-repdigit
fixed pattern of shift 6 with k ≤ 9 gets its zero from a single difference 4 or
5. The
difference is in which defect configurations close up, and that is still a
case analysis.

A route that might work: the number of same-residue pairs in PD(h) equals
s_0 + s_3. For rigid states in regime A, h is b(s) plus three explicit unit moves
(Theorem 2.2). Comparing the two counts residue by residue may show directly
that closing a zero via {3, 6} forces a minimum mass.

**Relevance to Problem 3.** The census finds rigid rays beyond the cones. Each is
a fixed point for every integer k in the stated domain:

| Shift | z | Width | Domain |
|---:|---|---|---|
| 4 | (1,k,1,2,1,k+2,0,k,2,1) | n = 6k + 21 | k ≥ 1 |
| 4 | (1,k,1,1,1,k+1,0,k,1,1) | n = 6k + 14 | k ≥ 1 |
| 4 | (0,k,1,0,2,k,1,k−1,1,1) | n = 6k + 11 | k ≥ 1 |
| 7 | (0,k,3,1,1,k,1,k+1,0,2) | n = 6k + 19 | k ≥ 0 |

These domains were first certified symbolically in review of `a216bc1`.
`certify_rays.py` confirms them independently: indep_core's symbolic evaluator
proves the identity beyond its threshold, and a direct check covers the smaller
k. At k = 0 the first two shift-4 formulas have nonnegative coordinates but are
not fixed points.

### Sharp cutoffs for shift 4

**Theorem 9.1.** For shift 4, every even $n\ge32$ and every odd $n\ge45$
has at least two distinct non-repdigit numeric fixed points. These are the
least cutoffs of their respective parities.

Using only the previously certified rays and the shift-4 cone gave sufficient
cutoffs of 68 for even widths and 117 for odd widths.

*Construction.* Write $e=n\bmod2$. The first two shift-4 rays in the table
above are slices of one two-parameter family $P_e$. The five transferred rays
in §7 are slices of a second family $T_e$. Their parameters are integers.

| Family | Domain | Count vector in order $z_0,\ldots,z_9$ | Width |
|---|---|---|---|
| $P_e(a,k)$ | $a,k\ge1$, $h=2a-1+e$ | $(a,k,1,h,1,k+h,0,k,h,1)$ | $14a+6k+7e$ |
| $T_e(a,k)$ | $a\ge0$, $k\ge1$, $H=2a+e$, $k+H\ge2$ | $(a,k,0,0,H,k,0,k+H-1,1,0)$ | $10a+6k+5e$ |

Both families lie in regime A. The triples $(v_{\max},v_f,v_g)$ are $(9,3,7)$
and $(8,1,7)$, respectively. Substitution in Theorem 2.2(A) gives the following
output histograms in digit order 0 through 9.

| Family | Output digit counts |
|---|---|
| $P_e$ | $(1,h,k,k+h,h+2,k+h+1,k+1,h,k+h+1,k+h+1)$ |
| $T_e$ | $(0,1,k+H-1,k,H,k,k+H,0,k+H,k+H)$ |

Pairing the smallest and largest remaining digits consumes the histograms in
the order shown below. Exponents denote multiplicities. At odd width the
unpaired middle digit is 5 for $P_e$ and 6 for $T_e$.

| Family | Successive pairs |
|---|---|
| $P_e$ | $(0,9),(1,9)^h,(2,9)^k,(3,8)^{k+h},(4,8),(4,7)^h,(4,6),(5,6)^k,(5,5)^a$ |
| $T_e$ | $(1,9),(2,9)^{k+H-1},(3,8)^k,(4,8)^H,(5,6)^k,(6,6)^a$ |

The pair differences reproduce the stated count vector in each case. For a
realizer $x$ of that vector, $F(x)$ has the same state as $x$, so
$F(F(x))=F(x)$. Distinct states therefore give distinct numeric fixed points.
The families are disjoint because $z_9$ is 1 for $P_e$ and 0 for $T_e$.
The output for $T_e$ has no zero, so its state also transfers to shift 3.

With the parity and boundary triple fixed, both the column histogram and the
histogram assembled from the listed pairs are affine in $a,k$. The verifier
checks their value at a domain corner and both first differences. For
$T_0$ it uses the two corners $(0,2)$ and $(1,1)$, whose upper quadrants
cover the domain.

*Coverage.* In each row, adding any integer $j\ge0$ to both displayed values
of $k$ increases the width by $6j$. The states in the row with two $T_0$
entries differ in $z_0$ at every such width.

| Starting width | First state | Second state |
|---:|---|---|
| 32 | $P_0(1,3)$ | $T_0(2,2)$ |
| 34 | $P_0(2,1)$ | $T_0(1,4)$ |
| 36 | $T_0(0,6)$ | $T_0(3,1)$ |
| 45 | $P_1(1,4)$ | $T_1(1,5)$ |
| 47 | $P_1(2,2)$ | $T_1(0,7)$ |
| 55 | $P_1(3,1)$ | $T_1(2,5)$ |

These six residue classes cover the asserted ranges except at 49. At 49 use
$T_1(2,4)$ and $(2,2,2,4,2,4,2,0,4,2)$, the point $a=b=2$ of the paper's
shift-4 cone. Their $z_9$ values are 0 and 2.

*Sharpness.* Complete quotient enumeration finds exactly one non-repdigit
fixed point at width 30 and exactly one at width 43. The respective fixed
states are $(0,5,0,0,0,5,0,4,1,0)$ and $(2,3,0,0,5,3,0,7,1,0)$.
These are the immediately preceding widths of each parity. ∎

**Corollary 9.2.** For $n\ge5$, shift 4 has exactly one non-repdigit fixed
point precisely at widths $7,12,16,19,20,21,22,24,30,31,43$. It has none at
the eight widths in Corollary 7.2 and at least two at every other width.
This follows from Theorem 9.1 and enumeration through width 43. The new tails
cover 89 of the published finite negative cases (46 even and 43 odd).

Writing $m=\lfloor n/2\rfloor$, the width formulas are
$m=7a+3k+3e$ and $m=5a+3k+2e$. Each fixes $a$ modulo 3 and then uniquely
determines $k$. The upper limits on $a$ are $m/7+O(1)$
for $P_e$ and $m/5+O(1)$ for $T_e$. Distinct values of $a$ give distinct
$z_0$. These two families alone therefore supply $2n/35+O(1)$ distinct
non-repdigit fixed points as $n$ increases.

### Sharp cutoffs for shift 7

**Theorem 9.3.** For shift 7, every even $n\ge172$ and every odd $n\ge173$
has at least two distinct non-repdigit fixed points. Both cutoffs are least:
widths 170 and 171 each have exactly one. The paper's odd cutoff, 173, was
therefore already optimal; its even cutoff drops from 182 to 172.

*Cone count.* The paper's shift-7 cone is
$z=(a,\,b-2a+2-e,\,b,\,4,\,2a-1+e,\,b-2a+1-e,\,b,\,2,\,b,\,2)$ with
$m=5b-a+10-e$, $a\ge1-e$ and $b\ge\max(1,2a-1+e)$. At mass $m$ its points
are $a=a_0,a_0+5,\ldots$ with $a\le(m-5-4e)/9$. Here $a_0$ is the least
$a\ge1-e$ with $a\equiv10-e-m\pmod 5$. So the cone has two points exactly
when $m\ge9a_0+50+4e$.
- Odd $n\ge173$ ($m\ge86$): $a_0\le4$, and $a_0=4$ forces $m\equiv0\pmod5$,
  hence $m\ge90=9\cdot4+54$. There are always two points.
- Even $n\ge172$ ($m\ge86$): the condition fails only for $a_0=5$, that is
  $m\equiv0\pmod5$ with $m<95$. That leaves $m=90$, width 180.

*Width 180.* The cone has the single point $(5,9,17,4,9,8,17,2,17,2)$ there.
The unit-sector ray $U_7(t)$ in the table below gives a second at $t=30$. Its
$z_9$ is 0, against 2 for every cone point.

*Sharpness.* `fixcount.c` lists every fixed state at widths 170 and 171. Each
width has one, the cone point $(5,8,16,4,9,7,16,2,16,2)$ and
$(4,9,16,4,8,8,16,2,16,2)$ respectively. The program implements Corollary 2.4:
- regimes A and B are solved over all mirror-sum vectors with the formulas of
  Theorem 2.2;
- regime C is enumerated state by state;
- every hit is re-checked by column arithmetic.

It reproduces all 307 exhaustive fixed-point lists. ∎

The shift-7 rays below are certified on their stated domains with indep_core's
symbolic evaluator; each smaller parameter with nonnegative coordinates fails.

| Ray | $z$ | Width | Domain |
|---|---|---|---|
| $U_7$ | $(1,t-2,1,0,1,t-1,0,t-2,2,0)$ | $n=6t$ | $t\ge2$ |
| $W$, even | $(j,2,2j+1,1,2j+2,1,2j+2,1,2j,2)$ | $n=18j+24$ | $j\ge0$ |
| $W$, odd | $(j-1,2,2j,1,2j+1,1,2j+1,1,2j-1,2)$ | $n=18j+15$ | $j\ge1$ |
| $7D$ | $(0,k,3,1,1,k,1,k+1,0,2)$ | $n=6k+19$ | $k\ge0$ |

The two slices of $W$ form one family,
$(a,2,b,1,b+1,1,b+1,1,b-1,2)$ at $n=9b+15$, with the parity alternating in
$b$. For $120\le n\le181$ the solver finds 125 fixed states, and each belongs
to the cone, $U_7$, $7D$ or $W$: 96, 11, 11 and 7 states respectively.

**Corollary 9.4.** Take $n\ge5$. Shift 7 has no non-repdigit fixed point at
exactly the 24 widths of Corollary 7.2. It has exactly one at exactly these 75
widths:

9–13, 19, 22, 25, 27–31, 36, 38, 39, 41, 43, 45–47, 51, 54, 56–59, 61, 64, 65,
68, 72, 74–77, 82, 83, 86, 88–90, 92–95, 98–101, 104, 106, 107, 110–113, 116,
117, 122, 124, 125, 130, 131, 134, 135, 140, 142, 143, 152, 153, 160, 161, 170
and 171.

Every other width has at least two. This follows from three sources:
Theorem 9.3, enumeration through width 47, and `fixcount.c` for widths 48–181
(`data/shift7_fixed_point_counts_n5-181.json`).

**What this means for Problem 3.** Between 48 and 171, 54 widths have exactly
one fixed point. At each of them, a proof of non-universality needs a second
attractor, and it must be a cycle. So no family of fixed points can shorten the
shift-7 machine-checked part below 172/173; going further needs families of
cycles. At the nine widths with no fixed point at all, universality already
fails. Certifying that absence, however, takes a complete enumeration, while a
single cycle is a short certificate.

## 10. Reproducing

All commands run from `notes/scripts/` with the Python standard library. The
scripts import `independent-checks/indep_core.py`, except
`verify_unanimous_certificate.py`, which is self-contained.

| Command | What it checks | Time |
|---|---|---|
| `python3 -I check_formulas.py 8` | Theorem 2.2 (A, B, C), Theorem 3.1, Propositions 5.1 and 5.1′, every state with m ≤ 8 | 15 s |
| `python3 -I mirror_sum_check.py 9` | Corollary 2.3, every state with m ≤ 9 | 20 s |
| `python3 -I fixed_point_solver.py validate` | the solver against all 307 exhaustive fixed-point lists | 5 min |
| `python3 -I fixed_point_solver.py 7 50 52` | every fixed point of F_{n,7} at the given widths | seconds |
| `python3 -I near_repdigit.py 9` | Theorem 6.1 on every defect pattern with k ≤ 9, and the fixed patterns and cycles | 35 s |
| `python3 -I certify_rays.py` | ray domains in §7 and §9, and certified shift-4 fixed points for 48 ≤ n ≤ 140 | < 1 s |
| `python3 -I verify_shift4_cutoffs.py` | both two-parameter families, twelve rays, width 49 and the complete counts for widths 5–43 | ~1 min |
| `gcc -O2 -o fixcount fixcount.c && ./fixcount 7 170 171` | every non-repdigit fixed state at the given widths (complete solver in C; each hit re-checked by column arithmetic) | ~10 s per width near 170 |
| `python3 -I verify_shift7_cutoffs.py [--full]` | Theorem 9.3 and Corollary 9.4; `--full` reruns every width 48–181 | 35 s (`--full`: ~25 min) |
| `python3 -I rigid_census.py 7 5 100` | rigid census for one shift | ~10 min |
| `python3 -I make_unanimous_certificate.py` | rebuilds the Theorem 7.1 certificate | 1 min |
| `python3 -I verify_unanimous_certificate.py` | independent check of the certificate | < 1 s |
| `gcc -O2 -o attractors attractors.c && ./attractors 5 37 4 7` | attractor dump (JSON lines) behind the data files | ~1 min |

Data files:
- `data/attractors_c1-9_n5-37.jsonl.gz` and `data/attractors_c7_n38-47.jsonl`:
  every attractor, with basin size and up to 40 member states.
- `data/rigid_census_c{4,7}_n5-100.txt`.
- `data/shift7_fixed_point_counts_n5-181.json` and
  `data/shift7_fixed_states_n48-181.txt`: shift-7 fixed-point counts, and every
  fixed state from width 48.
- `data/unanimous-cycles-certificate.json`.

## Revision history

- **Commit `6d83825`** (16 November 2026): first version.
- **Revision 2** (16 November 2026), after review of `6d83825`:
  - **Theorem 6.1.** The width bound n ≥ 2k + 4 was false. For c = 1 and
    D = (2, 1, 1) the image is (9,8,8,2) at n = 10 and (9,8,8,2,1,1) at
    n = 12. The bound is now m ≥ max(k + 1, |U|, |W|), with n ≥ 4k + 2
    sufficient, and it has a proof. `near_repdigit.py` used to check the real
    map only on the cycle members it found; it now checks the theorem on every
    pattern with k ≤ 9.
  - **Corollary 5.3.** The zero-source rule was stated for all rigid states but
    proved only in regime A; F_{6,2}(999000) = 220223 is a counterexample. The
    revision:
    - adds Proposition 5.1′, which gives the zero sources in regimes B and C;
    - limits the J(c) rule to regime A;
    - gives a separate argument that every rigid fixed point of shifts 4 and 7
      contains a difference 3 or 6.

    Theorem 2.2(C) now has an explicit formula, checked together with (A) and
    (B).
  - **§6 exclusions.** The statements that only shifts 5 and 6 have fixed
    patterns, and that the other shifts have none, now carry the limit k ≤ 9,
    which is all the search covers.
- **Revision 3** (17 November 2026), after review of `a216bc1`:
  - `near_repdigit.py` printed failures but exited with status 0. It now exits 1
    when any comparison or cycle check fails. Mutation tests confirm this: a
    wrong expected image and a wrong cycle successor each give status 1.
  - **Ray domains.** The four rays in §9 and the five transferred rays in §7
    now state their parameter domains, certified by `certify_rays.py`.
  - The §9 estimate "lower the shift-4 cutoff to about 50" was replaced by the
    certified result: even n ≥ 68, odd n ≥ 117.
  - **§8.** "(13,7) and (22,7) do not lie on one family" was too broad. It now
    says what is proved: no unbounded affine ray of count vectors contains
    both, because z_2 drops from 1 to 0 between them. Families with more
    parameters are left open.
- **Revision 4** (17 November 2026, commits `51e4d86` and `bfeb3d0`):
  - Theorem 9.1 and Corollary 9.2 give the sharp shift-4 cutoffs, 32 and 45.
    They replace the 68/117 bound.
  - The center-column note on Problem 1 is added and linked from §8.
- **Revision 5** (18 November 2026):
  - Theorem 9.3 and Corollary 9.4 give the sharp shift-7 cutoffs, 172 and 173,
    and the complete list of shift-7 widths with zero or one fixed point.
  - New: `fixcount.c`, the certified shift-7 rays U7 and W, and
    `verify_shift7_cutoffs.py`.
  - §4 notes the parallel with Chen–Ono–Schwartz–Thakur's projective doubling.
- **Revision 6** (28 November 2026):
  - §8. The c·n ≡ 1 (mod 9) observation is explained, given the necessity of
    balance: every balanced fixed point overflows. See
    [overflow-residue.md](overflow-residue.md).

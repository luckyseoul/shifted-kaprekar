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
   s_j = z_j + z_{9−j}. At most three unit corrections are added, at the two ends
   of the borrow chain and the start of the carry chain. As a consequence, Φ_c
   depends only on s and four boundary values. Every fixed point at a width can
   be found by searching about m⁴/24 mirror-sum vectors instead of about m⁹/9!
   states.
2. **Shift transfer (§3).** F_{n,c+1} ≡ F_{n,c} + R_n (mod 10^n). A fixed point
   whose digits avoid 9 is also fixed for c + 1; one whose digits avoid 0 is
   also fixed for c − 1. A fixed point whose largest paired difference is d_0 is
   fixed for a run of 10 − d_0 consecutive shifts (cut to 0–9). Fixed points
   whose digits span 0–9 are called *rigid*. Theorem 3.1 never transfers them,
   and apart from five coincidences at n ≤ 11 each is fixed for one shift only.
   All three universal attractors are rigid and fixed for their own shift only.
3. **Where c mod 3 enters (§4, §5).** A zero digit can only be written at the end
   of the borrow chain, by difference c − 1, or at the start of the carry chain,
   by difference 10 − c. These two values form one mirror class,
   J(c) = {c − 1, 10 − c}. **J(c) consists of multiples of 3 exactly when
   c ≡ 1 (mod 3).** In the column arithmetic, the residue of c mod 3 shows up
   in two places: this one, and the digit sets of the two sectors (§4).
   - J(4) = J(7) = {3, 6}.
   - J(1) = {0, 9}. Every rigid state already contains a 9, so shift 1 gets
     its zero for free.
4. **Rigid fixed points are scarcest at c = 4 and c = 7 (§5).**
   Over 5 ≤ n ≤ 37 the counts per shift are 64, 169, 50, **24**, 272, 209,
   **19**, 115, 488 for c = 1, …, 9. Shift 4's other early fixed points are
   inherited from shift 3 through shift transfer (22 of its 46 for n ≤ 37).
   Shift 7 has few fixed points of either kind (27 for n ≤ 37).
5. **Near-repdigit dynamics (§6).** States that are a repdigit plus a bounded
   defect follow a finite, width-independent defect map. That map has fixed
   points only for c = 5 and c = 6. The certified rays for shifts 5 and 6 are
   among them.
6. **Open Problem 4b is settled (§7).** The ten unanimous cycles for
   5 ≤ n ≤ 47 are all of them. For n ≥ 48, every F_{n,c} has a non-repdigit
   fixed point or two distinct attractors. The new ingredients:
   - The classical 6174 family shifted by R_n is fixed for c = 1 at every even
     width: 7285, 742875, 74428775, …
   - A 208-width certificate covers c = 4 and c = 7.
7. **Fixed-point-free widths (§7).** For n ≥ 5, F_{n,7} has no non-repdigit
   fixed point at exactly 24 widths, the largest being 81. F_{n,4} has none at
   exactly 8 widths, the largest being 25.
8. **Still open (§8, §9).**
   - Problem 2: the J(c) mechanism locates the congruence and matches the
     scarcity data. No proof yet shows that J(c) = {3, 6} rules out early
     two-fixed-point families.
   - Problem 1: the fixed-point side is now fully computable. Universality also
     needs every cycle to be absent, and nothing here controls cycles.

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
- **(C) v_min ≥ c and v_max > c (the borrow chain crosses the middle):** B1 and
  B6 apply as in (A). If e = 1, the middle digit is c − 1. If e = 0, the first
  high column (difference v_min) receives the borrow. The count z_{v_min}
  matters only when e = 0 and v_min = 10 − c. In that case the mirror partner
  c − 1 of v_min is absent, so z_{v_min} = s_{class(v_min)}. Regime C therefore
  also depends only on s and the boundary values.

*Proof.* In (A) the borrow chain runs from the units column, where B1 applies,
through every column with d ≥ c. It ends at the first column with d < c, where B2
applies. The remaining low columns and the middle column get no borrow. In the
high half, d increases upward, so the columns with c + d ≥ 10 form one run
reaching the top. It starts at v_g, where B6 applies, and its final carry is the
overflow ε. In (B) no column borrows at all. Every other column writes its bulk
digit. ∎

Check (`check_formulas.py`, all c, both parities, every state with m ≤ 7): (A)
holds on 214,092 states and (B) on 87,354, with no exception.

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
[1, 7]. So they are also fixed for c = 1 and c = 2:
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
  boundary columns. So conjugate shifts agree in the bulk and disagree at every
  boundary correction. The zero digit is the extreme case: a 0 at the bottom of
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

## 5. Where zeros come from

**Proposition 5.1.** Let 1 ≤ c ≤ 8 and let z lie in regime A
(v_max > c > v_min). The output contains a 0 exactly at the B2 column when
v_f = c − 1, and at the B6 column when v_g = 10 − c. In particular it has at
most two zeros.

*Proof.* Bulk digits lie in 1–9. B1 writes r(c − v_max) + 1, which is at most
9, because r(c − v_max) = 9 would force v_max ≡ c (mod 9). B2 writes 0 exactly
when r(c − v_f) = 1, that is, when v_f = c − 1. B6 writes 0 exactly when
r(c + v_g) = 1, that is, when v_g = 10 − c, since 10 ≤ c + v_g ≤ 18. ∎

Check: 189,890 zero digits in regime A, with no exception. In regime C two more
zeros are possible: the middle digit when c = 1 and e = 1, and the first high
column when e = 0 and v_min = 11 − c.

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
from the B3 run d = 9 instead.

**Corollary 5.3 (zero supply of rigid states).** Let z be rigid.
- **c = 9:** the run d = 9 writes z_9 zeros.
- **c = 1:** 9 is the only difference ≥ 10 − c, so v_g = 9 = 10 − c. B6 writes a
  zero in every rigid state.
- **2 ≤ c ≤ 8:** a zero needs a difference from J(c) at the right boundary
  position. There are at most two zeros, so z_9 ≤ 2 in every rigid fixed point.
- **c ∈ {4, 7}:** that difference must be 3 or 6.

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

**Theorem 6.1.** Let c ≥ 1. Let z have k nonzero differences
D = (d_0 ≥ … ≥ d_{k−1} > 0) and at least two zero differences, with n ≥ 2k + 4.
Then Φ_c(z) has the same shape, and its nonzero part D′ depends only on D and c,
not on n.

*Proof.* The borrow chain from the units column ends at or before the first zero
column, since c − 0 − 1 ≥ 0. The zero columns and the middle column write c. The
carry chain starts at or above the first nonzero high column. So the non-c digits
are 2k + 1 values determined by D: k low-half digits, k high-half digits, and the
first zero column, which writes c − 1 if the borrow reaches it.

Sorting puts every c in one middle block. Pairing matches the digits above c
against the digits below c, and pairs the surplus with c's. The c block is long
enough once n ≥ 2k + 4. ∎

`near_repdigit.py` evaluates the map for every D with k ≤ 9 and checks each
result against the real map at three widths.
- **c = 5, fixed:** (9, 4, 2) and (9, 6^j, 5, 2, 1) for every j ≥ 0.
  - For j ≥ 0 the image is (9,0) → 9, j × (8,2) → 6, (7,2) → 5, (6,4) → 2 and
    (6,5) → 1. So the second pattern is a two-parameter family: j, and the
    number of zero pairs.
  - **c = 5, cycles:** a 3-cycle through (3, 2^j) for each j ≥ 1, a 4-cycle
    through (5,2,2), 5-cycles through (5,5,2,1) and (7,4,3,1), and a 21-cycle
    through (5,2).
- **c = 6, fixed:** (9,6,4,1), (9,7,4,3,1), (9,7,5,3,2), (9,9,5,4,3,3),
  (9,9,6,5,4,3,2,1) and (9,9,6,6,5,4,2,2,2). There are no cycles.
- **c ∈ {1, 2, 3, 4, 7, 8, 9}:** no fixed pattern and no cycle with k ≤ 9. Every
  orbit leaves the near-repdigit region.

The paper's certified rays are (9,4,2) and (9,5,2,1), the j = 0 member, for
shift 5, and (9,6,4,1) and (9,7,4,3,1) for shift 6. Every fixed pattern contains a J(c) difference, and that difference
writes the 0 that pairs with the 9. In the c = 6 list, the 4 = 10 − c acts at B6
and the 5 = c − 1 at B2. The conjugate shift 4 has no fixed pattern at all.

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

  | Parity | m (mod 3) | z |
  |---|---|---|
  | even | 0 | (0,t,0,0,0,t,0,t−1,1,0) |
  | even | 1 | (2,t−3,0,0,4,t−3,0,t,1,0) |
  | even | 2 | (1,t−1,0,0,2,t−1,0,t,1,0) |
  | odd | 1 | (1,t−2,0,0,3,t−2,0,t,1,0) |
  | odd | 2 | (0,t,0,0,1,t,0,t,1,0) |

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
such width except 7, 13 and 22 a cycle is present. The question in Problem 1 is
therefore why every cycle vanishes at those three widths. The fixed-point theory
above does not address cycles.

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

**(13, 7) and (22, 7) do not lie on one family.**
- Their boundary data differ: v_min is 2 against 0, z_7 is 0 against 1, and the
  parities differ.
- The extrapolated mirror-sum vector (3,3,1,4,5) at m = 16 gives no fixed
  point. The solver and the enumeration agree on this for n = 32 and n = 33.
- The only fixed point at n = 31 is the rigid state (0,2,3,1,1,2,1,3,0,2).

## 9. Open Problem 2: status

**Established.**
- c enters F only through two things:
  - the tent arrangement, which is shared within each conjugate pair;
  - three boundary corrections.
- c mod 3 enters the corrections only through J(c).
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
fixed pattern of shift 6 gets its zero from a single difference 4 or 5. The
difference is in which defect configurations close up, and that is still a
case analysis.

A route that might work: the number of same-residue pairs in PD(h) equals
s_0 + s_3. For rigid states, h is b(s) plus three explicit unit moves
(Theorem 2.2). Comparing the two counts residue by residue may show directly
that closing a zero via {3, 6} forces a minimum mass.

**Relevance to Problem 3.** The census finds rigid rays for shift 4 beyond the
cone:
- (1,k,1,2,1,k+2,0,k,2,1) at n = 6k + 21;
- (1,k,1,1,1,k+1,0,k,1,1) at n = 6k + 14;
- (0,k,1,0,2,k,1,k−1,1,1) at n = 6k + 11.

It also finds one for shift 7: (0,k,3,1,1,k,1,k+1,0,2) at n = 6k + 19.

Combined with the transferred shift-3 rays, shift 4 has at least two fixed points
at every width 50 ≤ n ≤ 100. The census was not extended past 100. Certifying
these rays as affine identities and covering 101 ≤ n < 131 would lower the
shift-4 cutoff from 124/131 to about 50.

## 10. Reproducing

All commands run from `notes/scripts/` with the Python standard library. The
scripts import `independent-checks/indep_core.py`, except
`verify_unanimous_certificate.py`, which is self-contained.

| Command | What it checks | Time |
|---|---|---|
| `python3 -I check_formulas.py 7` | Theorem 2.2 (A, B), Theorem 3.1, Proposition 5.1, every state with m ≤ 7 | 5 s |
| `python3 -I mirror_sum_check.py 9` | Corollary 2.3, every state with m ≤ 9 | 20 s |
| `python3 -I fixed_point_solver.py validate` | the solver against all 307 exhaustive fixed-point lists | 5 min |
| `python3 -I fixed_point_solver.py 7 50 52` | every fixed point of F_{n,7} at the given widths | seconds |
| `python3 -I near_repdigit.py 9` | Theorem 6.1, all defect patterns with k ≤ 9 | 10 s |
| `python3 -I rigid_census.py 7 5 100` | rigid census for one shift | ~10 min |
| `python3 -I make_unanimous_certificate.py` | rebuilds the Theorem 7.1 certificate | 1 min |
| `python3 -I verify_unanimous_certificate.py` | independent check of the certificate | < 1 s |
| `gcc -O2 -o attractors attractors.c && ./attractors 5 37 4 7` | attractor dump (JSON lines) behind the data files | ~1 min |

Data files:
- `data/attractors_c1-9_n5-37.jsonl.gz` and `data/attractors_c7_n38-47.jsonl`:
  every attractor, with basin size and up to 40 member states.
- `data/rigid_census_c{4,7}_n5-100.txt`.
- `data/unanimous-cycles-certificate.json`.

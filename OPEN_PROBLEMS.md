# Open problems

The classification theorem is completely proved: for every n ≥ 2 and every
c ∈ {0,…,9}, F_{n,c} is universal exactly at (3,0), (4,0), (7,4), (13,7) and
(22,7). Nothing below is a gap in that proof. These are the five questions the
proof leaves open. Each one says what is already known and where the
supporting data is.

**Update (16 November 2026).** [notes/structural-analysis.md](notes/structural-analysis.md)
works on problems 1 and 2 and settles the conjecture in 4b. Each problem below
has a "Progress" note linking to the relevant section.

Notation follows the paper:
- F_{n,c}(x) = (D_n(x) − A_n(x) + c·R_n) mod 10^n, with R_n = (10^n − 1)/9.
- m = ⌊n/2⌋ and e = n mod 2.
- z = (z_0,…,z_9) counts the paired differences.

---

## 1. Why exactly these three pairs

**Problem.** Give a conceptual explanation for why universality occurs at
(7,4), (13,7) and (22,7) and nowhere else for n ≥ 5. The published proof
excludes every large width by families and verifies the three positive quotient
graphs. For positive shifts and n ≥ 5, exactly the three universal cases have a unique non-repdigit fixed point and that point has digit sum 9⌈n/2⌉. An independent dynamical proof now forces this digit sum. At least one of four explicit balanced starts enters a competing cycle for each of the 102 unbalanced sole fixed points. Deriving that escape directly from the carry rules, without checking the individual orbits, remains open. [Fixed-point equations](notes/balanced-fixed-points.md) · [Dynamical proof and witnesses](notes/balance-obstruction.md)

At shift 7 a balanced start enters a two-cycle in one step at every width from 30 onward. A single two-parameter carry identity covers every width from 48 onward. Across all 102 unbalanced singleton cases, the minimum over balanced starts is at most two iterations to a competing cycle. The two-step exceptions are $(24,4)$ and $(8,8)$. [Proof and explicit starts](notes/balanced-cycle-entry.md)

**Update (28 November 2026).** A balanced fixed point always overflows past 10^n, so its width satisfies c·n ≡ 1 (mod 9). This explains why the balanced shift-7 fixed points sit at 4, 13 and 22, nine apart. With the necessity of balance, it also explains the shared residue of the three universal pairs. The fixed-point equations, solved at all nine shifts, list every balanced fixed point at every width. One is alone at its width only at (4,7), (7,4), (13,7) and (22,7). Of the next candidate widths at shift 7, 49 is a near miss: a line of fixed points through widths 33–45 runs out of gap-2 pairs one step before reaching balance there. The necessity of balance is specific to base 10, because universal maps in bases 5, 8 and 11 have widths where balance is impossible. At shift 7 and widths 20–69 the four balanced starts have tails of up to 107 iterations and periods of up to 110. [Overflow lemma, complete list, near miss and cross-base check](notes/overflow-residue.md)

The entire basin of the shift-4 family $T_e(a,k)$ is determined by backward iteration. All four prescribed balanced starts miss the family root except at width 12. At shift 7, $2P_n$ and $S_n$ first coincide on step six for every odd width $n\ge49$. Predicting which cycle the four starts eventually enter at general widths remains open. [Basin and merger proofs](notes/finite-basin-capture.md)

The initial shift-7 motion of $2P_n$, $8P_n$ and $S_n$ has a three-step recurrence with sharp width boundaries. Its two coordinates expand over the reals and contract 3-adically. The first change of sorted pairing is explicit. For the two merged starts the terminal periods are now computed at all odd widths through 12,001 starting at 49. Widths 1,273, 1,275 and 1,277 have the same first change at step ten and periods 2,155, 1 and 5,952. The census records actual destinations across this finite range. [Recurrence, first change and census](notes/shift7-gap-return.md)

For the two merged starts, an exact formula now determines the period and the time to entry at every odd width $n\ge49$ without tracing their orbit. A spanning-tree construction identifies the particular cycle. The second-image set has order $n^4$. [Static width formula and verifier](notes/shift7-width-period.md)

All odd shift-7 fixed points from width 49 belong to the cone, $W$, or $7D$. Exact inverse images exclude $7D$ for both merged starts. Among all 5,977 odd widths through 12,001 only 87, 119, 339 and 1,275 hit. On the full domain even a union of three arithmetic progressions cannot describe the captured widths. [Entrance theorem, shared final steps and arithmetic exclusions](notes/shift7-fixed-entry.md)

The mirror sums in the three return phases and their first adjacent changes exclude direct entry into either accessible fixed-point family. Exact inverse images give a delay and a finite cutoff for any prescribed capture time. A band polynomial gives the outcome at each width as a binary coefficient. Two scans at every odd width from 49 through 40,001 find the same four positives. A separate all-width proof gives exactly 87 and 119 for first arrival by step 53. The existence of a fifth width and a simple description by familiar width arithmetic remain open. [Return obstruction, parity formula and all-width early-capture proof](notes/shift7-width-parity.md)

**Update (7 December 2026).** After the opening, the merged orbit passes random-mapping tests: the period is a uniform fraction of the orbit length, and the locally normalized orbit length is Rayleigh distributed. Capture needs an exact landing on a codimension-three cone target or a codimension-four $W$ target. The near-miss density around those targets predicts 3.7–4.0 captures through 12,001, where four occur, and 0.27–0.40 for 12,003–40,001, where none occur. The estimator is unbiased on 124 decoy targets. Expected captures per width fall like $m^{-1.42}$ to $m^{-1.45}$, leaving 0.31–0.38 expected beyond 40,001, half of it beyond width 186,000. No arithmetic selection rule is needed to explain the four widths; the random-mapping description remains a fit, not a theorem. [Capture statistics, decoy calibration and verifier](notes/shift7-capture-statistics.md)

**Known.**
- The three attractors are 3974085, 7642097543088 and 7654332108776443220988.
- Their sharp bounds are 22, 27 and 49 steps.
- Exact step distributions over all 10^n − 10 non-repdigit starts:

| (n,c) | mean steps | starts needing the maximum |
|---|---:|---:|
| (7,4) | 9.51 | 126 |
| (13,7) | 13.19 | 30,888 |
| (22,7) | 19.78 | 70,885,334,520 |

  Data: `independent-checks/step_distributions.txt`.
- The neighbouring widths are not universal but come close. Each of (9,4),
  (10,4) and (17,7) has a single cycle that attracts every start (problem 4).
- The spacing 13 → 22 does not continue: (31,7) has cycles of lengths 20, 4,
  18, 27 and 2, plus a fixed point.

**Progress (structural notes §3, §5, §8).**
- All three attractors are *rigid*: their digits span 0–9, so the shift
  transfer F_{n,c+1} ≡ F_{n,c} + R_n cannot move them to another shift.
- Their zero digits come from the boundary class J(c) = {3, 6}.
- The new fixed-point solver confirms that each attractor is the only fixed
  point at its width.
- (13,7) and (22,7) cannot lie on one unbounded affine ray of count vectors,
  because z_2 drops from 1 to 0 between them. Families with more parameters are
  not excluded.
- The c·n ≡ 1 (mod 9) pattern does not separate attractor counts. It is now
  explained by the overflow lemma: see the update above.
- Changing parity inserts or removes one middle digit wherever the middle
  borrow is clear. The median-interval test breaks every neighboring cycle.
  Choosing the exceptional parity at just 8, 23 or 56 specified states forces
  convergence even if parity varies at all other states. With the neighboring
  rule as the default, the exact minimum numbers of changes are 4, 5 and 5.
  [Center-column proof and certificates](notes/center-column.md)

**Possible routes.**
- Compare the basin structure at (22,7) with (17,7) and (31,7).
- Compare with bases where universality holds for infinitely many widths
  (problem 5). A mechanism that works there and fails in base 10 beyond n = 22
  would explain the finiteness.

---

## 2. Why c ≡ 1 (mod 3)

**Problem.** Prove directly that for n ≥ 5 and c ∉ {1, 4, 7}, F_{n,c} always has
two distinct non-repdigit fixed points or a nontrivial cycle. A direct proof
would not go through the family-by-family certificate.

**Known.**
- The paper derives this restriction from its families and 73 finite
  witnesses. It states that it has no conceptual explanation.
- Every shift outside {1, 4, 7} has a two-fixed-point tail cutoff of 28 or less.
- The surviving shifts have much later cutoffs:
  - c = 1: 25 for odd widths, 8 for even widths (the seven-cycle)
  - c = 4: 124 / 131 (even / odd)
  - c = 7: 182 / 173 (even / odd)

Those are the published proof's bounds. Theorem 9.1 of the
[structural notes](notes/structural-analysis.md#sharp-cutoffs-for-shift-4)
gives the optimal shift-4 pair, 32 / 45.

**One observation.** K_n(x) ≡ 0 (mod 9) and R_n ≡ n (mod 9), so every output
of F_{n,c} is ≡ c·n − ε (mod 9), where ε is the dropped overflow carry. This
alone does not separate c ≡ 1 (mod 3) from the other shifts.

**Update (28 November 2026): c ≡ 0 (mod 3) is explained.** A balanced fixed
point always has ε = 1, because a fixed point without overflow is an ordinary
fixed point plus c·R_n and has digit sum at least 9⌈n/2⌉ + cn. So a balanced
fixed point needs c·n ≡ 1 (mod 9), which is impossible when 3 | c. For c ≥ 3
every fixed point overflows, since every ordinary fixed point has a digit 7, 8
or 9. At shifts 3, 6 and 9 every fixed point therefore has digit sum ≡ 2
(mod 3). Universality forces a balanced fixed point by the four-start
obstruction, which is computer-assisted but treats every shift alike. Given
that obstruction, c ≡ 0 (mod 3) is excluded by this residue alone. The
all-width equations settle the other shifts:
- shift 8 has no balanced fixed point at any width;
- shifts 2 and 5 have balanced fixed points, always beside another fixed point;
- shift 1 has them at every width ≡ 1 (mod 9) from 10 on except 19 and 55,
  never alone.

Still missing: a hand argument for shifts 2, 5 and 8.
[Proof and complete list](notes/overflow-residue.md)

**Progress (structural notes §4, §5, §9).**
- When the largest paired difference exceeds c and the smallest is below c,
  zero digits are written only by the borrow-end column (difference c − 1) and
  the carry-start column (difference 10 − c). Together these form one mirror
  class, J(c). The other regimes add zero sources, but every rigid fixed point
  of shifts 4 and 7 still contains a difference 3 or 6.
- J(c) consists of multiples of 3 exactly when c ≡ 1 (mod 3). In the column
  arithmetic, c mod 3 shows up here and in the sector digit sets.
- J(4) = J(7) = {3, 6}. Shifts 4 and 7 are the only shifts with few rigid fixed
  points: 24 and 19 for 5 ≤ n ≤ 37, against 50 to 488 for the others.
- J(1) = {0, 9}. Every rigid state contains a 9, so shift 1 is rich in rigid
  fixed points.
- Still missing: a proof that J(c) = {3, 6} rules out early two-fixed-point
  families.

---

## 3. A proof with fewer computer-certified cases

**Problem.** Shrink the machine-checked part of the proof. There are 375 finite
witnesses:
- 73 for c ∈ {0,2,3,5,6,8,9}
- 11 for c = 1
- 291 for c ∈ {4,7}

In the published proof the c = 4 and c = 7 tails begin at 124 / 131 and
182 / 173 digits, respectively.

**Progress (structural notes §2, §9).**
- A mirror-sum solver lists every fixed point at a width from C(m+4,4) vectors.
- Its census finds rays beyond the cones. Four are certified on explicit
  domains, for example (1,k,1,2,1,k+2,0,k,2,1) at n = 6k + 21 for c = 4 and every
  k ≥ 1. Five shift-3 rays transfer to c = 4.
- Two explicit families now give sharp shift-4 cutoffs of 32 for even widths
  and 45 for odd widths, using one additional cone point at width 49. At
  widths 30 and 43 there is exactly one non-repdigit fixed point. The tails
  cover 89 of the 375 published finite cases. See
  [Theorem 9.1 and Corollary 9.2](notes/structural-analysis.md#sharp-cutoffs-for-shift-4).
- Shift 7: the even cutoff drops from 182 to 172, and the odd cutoff 173 was
  already least. Between 48 and 171, 54 widths have exactly one fixed point,
  so a shorter shift-7 certificate needs families of cycles. See
  [Theorem 9.3 and Corollary 9.4](notes/structural-analysis.md#sharp-cutoffs-for-shift-7).

**Known.**
- Three cones are already proved by hand in the paper (c = 1, 4, 7), including
  their full two-parameter ranges.
- For n ≤ 47, every (n,c) has been enumerated exhaustively. See
  `independent-checks/base10_landscape_n2_47.csv` for the fixed points and
  cycle lengths per case.
- That table is the natural place to look for new families.

---

## 4. Results the paper does not yet contain

### 4a. No-escape lemma: proved, not yet in the paper

For n ≥ 3, F_{n,c}(x) is a repdigit only when x is a repdigit. It follows that no
non-repdigit start ever reaches a repdigit, so the escape condition in the
definition of universal holds automatically.

The full proof is in `independent-checks/README.md`. The units digit and the
leading digit of K force K to be 55…5 or 44…45, and the second digit then
rules both out. The lemma fails only at n = 2 with c ≥ 5. That matches the
enumeration, which finds escapes at n = 2 for c ≥ 5 and none for 3 ≤ n ≤ 47.

### 4b. Unique attracting cycles: settled (16 November 2026)

**Result.** The conjecture below is true. For n ≥ 5 the ten pairs in the table
are the only unanimous cycles. Proof and certificate are in
[notes/structural-analysis.md §7](notes/structural-analysis.md):
- For every n ≥ 48, F_{n,c} has a non-repdigit fixed point or two distinct
  attractors.
- Even c = 1: the classical 6174 family plus R_n (7285, 742875, 74428775, …) is
  fixed at every even n ≥ 4.
- c = 4 and c = 7: `notes/data/unanimous-cycles-certificate.json` gives a
  witness at each of the 208 widths below the cutoffs.
  - At nine c = 7 widths (50, 52, 53, 62, 63, 70, 71, 80, 81) there is provably
    no fixed point; two distinct cycles are given instead.
- Check: `python3 -I notes/scripts/verify_unanimous_certificate.py` (self-contained).

The original statement of the problem follows.

**Problem.** Classify the pairs (n, c) where a single cycle of length greater
than one attracts every non-repdigit start. Such a cycle is called
"unanimous" (Kay and Downes-Ward 2022).

**Known for 5 ≤ n ≤ 47** (exhaustive enumeration):

| (n,c) | cycle length |
|---|---:|
| (5,1) | 6 |
| (5,2) | 3 |
| (6,7) | 6 |
| (7,0) | 8 (classical) |
| (7,3) | 3 |
| (7,7) | 3 |
| (8,7) | 5 |
| (9,4) | 9 |
| (10,4) | 12 |
| (17,7) | 3 |

None occur for 18 ≤ n ≤ 47.

**What a full classification needs.**
- A width with any non-repdigit fixed point cannot have a unanimous cycle. Every
  two-fixed-point tail is therefore already settled. That covers all
  c ∉ {1, 4, 7} for n ≥ 48 and odd c = 1 for n ≥ 25.
- Two parts remain:
  - **Even c = 1 with n ≥ 48.** The paper excludes universality there using
    only the seven-cycle, so a second attractor family is needed.
  - **208 finite widths in 48 ≤ n < cutoff for c = 4 or 7.** The certified
    witness at each of these is a single cycle, so each needs a second
    attractor.

**Conjecture.** The ten pairs in the table are the complete list for n ≥ 5.
*(Proved; see the result at the top of 4b.)*

---

## 5. Other bases

The same operator works in any base b with shift c·(b^n − 1)/(b − 1) mod b^n,
c ∈ {0,…,b−1}. A scan of bases 2–16 used `independent-checks/quotb.c`. The
widths covered are in `independent-checks/base_scan.txt`: n ≤ 60 for b ≤ 7,
then decreasing to n ≤ 19 at b = 16.

As a check on the scanner, the c = 0 column reproduces the known base-4
seven-digit and base-5 nine-digit Kaprekar constants (Walden 2005).

Three patterns hold at every width in the scanned range, with exact
attractors. These are conjectures; proving any of them is a self-contained
follow-up paper.

**5a. Base 2, c = 1.** Universal for every odd n ≥ 3. The attractor is
`1^k 01 0^(k+1)` with n = 2k + 3. It is not universal for any even n.

**5b. Base 3, c = 2.** Universal for every n ≥ 2. The attractor is:
- `2^(k−1) 12 0^k` for n = 2k + 1
- `2^(k−1) 01 0^(k−1)` for n = 2k

**5c. Base 4, c = 1.** Universal for every n ≡ 3 (mod 6) with n ≥ 21, and also
at n = 5 and n = 9. The attractor is `10 3^j 22 1^j 0 33 2^j 12` with
j = (n − 9)/3. The sharp bounds are not monotone: 9, 11 and 10 steps at
n = 21, 27 and 33.

**Possibly a fourth family.** Base 5, c = 1 is universal at
n = 6, 8, 10, 12, 15, 19 and 22. From n = 12 onward the attractors share a
visible shape (`10 4^a … 0 4^a … 212`).

**Sporadic large cases**, analogous to the decimal (22,7):

| base | (n,c) | sharp steps |
|---:|---|---:|
| 11 | (26,4) | 51 |
| 8 | (17,3) | 19 |
| 8 | (9,5) | 17 |
| 13 | (6,3) | 24 |
| 9 | (6,3) | 24 |

**How to prove a family conjecture.**
1. **The fixed point.** Proving the attractor is fixed for every width is
   routine. It uses the same affine column-and-pairing method as the decimal
   cones.
2. **Universality.** This is the hard part. The decimal paper only needed it
   for three finite widths, which complete graphs could check. An infinite
   family needs a uniform convergence argument. A decreasing potential on the
   paired-difference counts is the natural thing to try.

Every universal pair found in the scan:

| base | n | c | attractor | sharp steps |
|---:|---:|---:|---|---:|
| 2 | 2 | 0 | `01` | 1 |
| 2 | 3 | 0 | `011` | 1 |
| 3 | 3 | 1 | `002` | 2 |
| 3 | 4 | 1 | `0122` | 3 |
| 3 | 5 | 0 | `20211` | 4 |
| 3 | 7 | 1 | `1020212` | 4 |
| 3 | 8 | 0 | `21022111` | 5 |
| 3 | 8 | 1 | `10210212` | 4 |
| 3 | 10 | 1 | `1021110212` | 4 |
| 4 | 3 | 0 | `132` | 3 |
| 4 | 3 | 2 | `020` | 2 |
| 4 | 5 | 1 | `03022` | 4 |
| 4 | 5 | 2 | `20133` | 5 |
| 4 | 6 | 2 | `202133` | 9 |
| 4 | 7 | 0 | `3203211` | 6 |
| 4 | 9 | 1 | `102203312` | 6 |
| 5 | 3 | 3 | `130` | 3 |
| 5 | 4 | 0 | `3032` | 4 |
| 5 | 5 | 3 | `20310` | 5 |
| 5 | 6 | 1 | `031432` | 10 |
| 5 | 8 | 1 | `04310322` | 8 |
| 5 | 9 | 0 | `432043211` | 14 |
| 5 | 10 | 1 | `0432144322` | 8 |
| 5 | 12 | 1 | `104221044212` | 9 |
| 5 | 15 | 1 | `104422110442212` | 12 |
| 5 | 19 | 1 | `1044332211044332212` | 12 |
| 5 | 22 | 1 | `1044433221110443322212` | 11 |
| 6 | 3 | 0 | `253` | 4 |
| 6 | 3 | 2 | `014` | 3 |
| 6 | 4 | 5 | `5130` | 12 |
| 6 | 5 | 3 | `25304` | 8 |
| 7 | 3 | 4 | `140` | 3 |
| 7 | 5 | 5 | `41520` | 7 |
| 7 | 6 | 5 | `526406` | 11 |
| 7 | 11 | 0 | `65430653211` | 17 |
| 8 | 3 | 0 | `374` | 5 |
| 8 | 3 | 4 | `040` | 3 |
| 8 | 9 | 5 | `530654176` | 17 |
| 8 | 17 | 3 | `33066654320777534` | 19 |
| 9 | 3 | 3 | `026` | 4 |
| 9 | 6 | 3 | `184165` | 24 |
| 11 | 3 | 6 | `160` | 5 |
| 11 | 26 | 4 | `4430AA8777664422110A887545` | 51 |
| 12 | 3 | 0 | `5B6` | 7 |
| 12 | 3 | 4 | `038` | 4 |
| 12 | 3 | 5 | `149` | 6 |
| 12 | 5 | 3 | `09286` | 11 |
| 13 | 3 | 7 | `170` | 7 |
| 13 | 6 | 0 | `951A74` | 20 |
| 13 | 6 | 3 | `185CA5` | 24 |
| 14 | 3 | 0 | `6D7` | 8 |
| 15 | 3 | 5 | `04A` | 6 |
| 15 | 5 | 0 | `A4E95` | 13 |
| 16 | 3 | 0 | `7F8` | 9 |
| 16 | 3 | 8 | `080` | 4 |

The three families 5a–5c add 95 further universal pairs that are not listed
individually.

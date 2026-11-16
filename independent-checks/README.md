# Independent checks: decimal repdigit-shifted Kaprekar classification

Review date: 15 November 2026. Everything here was written from scratch for the
review. Nothing imports or reuses code from the submission; the only inputs read
are the submission's JSON certificates.

## Files

| File | What it does |
|---|---|
| `indep.py` | Re-proves every unbounded identity and recomputes coverage. Python 3 stdlib only. From the repo root: `python3 -I independent-checks/indep.py release` |
| `fuzz_sym.py` | 120,000 random tests of the symbolic evaluator in `indep.py` against plain integer arithmetic, plus a false identity that must be rejected |
| `brute.c` | Quotient-free brute force over every one of the 10^n starts, all c, n=2..8 |
| `quot.c` | Full paired-difference quotient graph for every (n,c), n=2..47. Schoolbook arithmetic on realizers, cross-checked against 128-bit integers for n<=38 |
| `dist.c` | Exact distribution of iteration counts over all 10^n-10 nonrepdigit starts for a universal pair |
| `quotb.c` | Same operator in base b, c=0..b-1: (b^n-1)/(b-1)*c shift, mod b^n |
| `base10_landscape_n2_47.csv` | One row per (n,c), n=2..47: fixed points, cycle lengths, escapes, universality, unanimous cycles |
| `brute_n2_8.txt`, `base_scan.txt`, `step_distributions.txt` | Raw outputs |
| `families_appendix.md` | All certified fixed-ray pairs and the seven-cycle, decoded into readable closed forms |

Build: `gcc -O2 -o quot quot.c` (same for the other C files).
Run (from this folder): `./quot 2 47 0 1 2 3 4 5 6 7 8 9`, `./brute 2 8`, `./dist 22 7`, `./quotb 2 16 60 3000000`.

## Results

**indep.py:** 114 unbounded fixed identities and 7 unbounded cycle edges re-proved,
375 finite witnesses (15,140 literal map evaluations) re-verified, coverage
recomputed with zero gaps. The tail cutoffs it derives match every entry of the
paper's tables. The symbolic step is independent of the submission in both
halves: column runs are evaluated until the carry is a fixed point of the carry
map, and pairing uses cumulative-count interval intersections with explicit
sign thresholds for every min/max of affine terms.

**brute.c and quot.c:** for 2 <= n <= 47 and every c, the universal pairs are exactly

| n | c | attractor | sharp steps |
|---:|---:|---:|---:|
| 3 | 0 | 495 | 6 |
| 4 | 0 | 6174 | 7 |
| 7 | 4 | 3974085 | 22 |
| 13 | 7 | 7642097543088 | 27 |
| 22 | 7 | 7654332108776443220988 | 49 |

There are 460 (n,c) cases and no int128 cross-check mismatches. No nonrepdigit
start reaches a repdigit for any n >= 3. At n = 2, starts escape to a repdigit
exactly when c >= 5.

**Unanimous cycles** (one attracting cycle, no fixed point, no escapes), n >= 5:
(5,1) length 6, (5,2) 3, (6,7) 6, (7,0) 8, (7,3) 3, (7,7) 3, (8,7) 5, (9,4) 9,
(10,4) 12, (17,7) 3. None occur for 18 <= n <= 47.

**Step distributions** (exact over all 10^n-10 nonrepdigit starts; the n=7 histogram matches brute force bucket by bucket):

| (n,c) | mean steps | starts needing the maximum |
|---|---:|---:|
| (7,4) | 9.5055 | 126 need 22 |
| (13,7) | 13.1877 | 30,888 need 27 |
| (22,7) | 19.7805 | 70,885,334,520 need 49 |

**Other bases** (`quotb.c`; scanned n ranges are in `base_scan.txt`): the c=0
column reproduces the known base-4 7-digit and base-5 9-digit Kaprekar
constants. Shifted universal pairs occur in other bases too:
- base 2, c=1: every odd n from 3 to 59 (attractor 1^k 01 0^(k+1))
- base 3, c=2: every n from 2 to 60
- base 4, c=1: n = 5, 9, 21, 27, 33, ..., 57
- base 5, c=1: n = 6, 8, 10, 12, 15, 19, 22
- sporadic large cases: base 8 (n,c)=(17,3) and (9,5); base 11 (26,4) with sharp bound 51

## Lemma: no escapes for n >= 3

For n >= 3, F_{n,c}(x) is a repdigit only when x is a repdigit.

Proof. Let x be a nonrepdigit with paired differences d_0 >= ... >= d_{m-1}, d_0 >= 1,
and K = D - A. If F(x) = jR, then K = kR or K = 10^n - kR for some k in 1..9,
because 0 < K < 10^n. Write K = T*10^(n-m) - B, where T is the m-digit number
d_0...d_{m-1} and B = sum d_i 10^i, with 0 < B < 10^m <= 10^(n-m). Then the top m
digits of K are those of T-1, and the bottom n-m digits are those of 10^(n-m)-B.
So the units digit of K is 10-d_0. The top digit of K is d_0, or d_0-1 exactly
when d_1 = ... = d_{m-1} = 0. When m >= 2, the tens digit of K is 9-d_1.

- Case K = kk...k. The units digit gives d_0 = 10-k. The top digit is in
  {10-k, 9-k}, so k = 5 and the top digit equals d_0. Then the tens digit
  9-d_1 = 5 gives d_1 = 4. The second digit from the top is d_1 or d_1-1, which is
  not 5. That is a contradiction for n >= 4.
- Case K = 10^n - kR, whose digits are (9-k)...(9-k)(10-k). The units digit gives
  d_0 = k. The top digit 9-k must be k-1, so k = 5 and d_1 = ... = d_{m-1} = 0.
  Then T-1 = 4 9...9, whose second digit 9 is not 4. That is a contradiction for
  n >= 4.
- For n = 3, K = 99 d_0, which is never 555 or 445.

At n = 2, K = 45 = 100 - 5*11 occurs, which matches the escapes observed for c >= 5. ∎

# Complete classification of decimal repdigit-shifted Kaprekar maps

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24251808.svg)](https://doi.org/10.5281/zenodo.24251808)

Nicholas Perry · Independent Researcher · ORCID 0009-0006-4412-4445

For n-digit decimal strings with leading zeros kept and a digit c, define

    F_{n,c}(x) = (D_n(x) − A_n(x) + c·R_n) mod 10^n,   R_n = (10^n − 1)/9,

where D and A sort the digits into descending and ascending order. The map is
**universal** when every non-repdigit start reaches one common non-repdigit
fixed point.

**Theorem (computer-assisted, complete).** For every n ≥ 2 and every
c ∈ {0,…,9}, F_{n,c} is universal exactly at the pairs below.

| n | c | attractor | sharp maximum steps | start attaining it |
|---:|---:|---:|---:|---:|
| 3 | 0 | 495 | 6 | 001 |
| 4 | 0 | 6174 | 7 | 0014 |
| 7 | 4 | 3974085 | 22 | 1000000 |
| 13 | 7 | 7642097543088 | 27 | 1111110000000 |
| 22 | 7 | 7654332108776443220988 | 49 | 7777777775000000000000 |

The first two are the classical Kaprekar constants (Prichett, Ludington and
Lapenta, 1981). The paper states the theorem for n ≥ 5 and settles n ≤ 4 by
enumeration.

## Status

- **Published** on Zenodo. Version 1.1 (24 November 2026, the v9 paper) has
  DOI [10.5281/zenodo.24517044](https://doi.org/10.5281/zenodo.24517044).
  Version 1.0 (15 November 2026, the v7 package, commit `f744c7d`) has DOI
  [10.5281/zenodo.24251809](https://doi.org/10.5281/zenodo.24251809). To cite
  every version, use [10.5281/zenodo.24251808](https://doi.org/10.5281/zenodo.24251808).
- **The Version 1.1 files** are the v9 package, commit `880a292`. Their md5
  checksums match the record exactly:

| File on Zenodo (Version 1.1) | md5 |
|---|---|
| `shifted_kaprekar_structural_results.pdf` | `6eab78f517e805b98624c61793724dfe` |
| `kaprekar_structural_results_v1.1.zip` | `e4f87f1501bb2e9abe69c6ceb6340dea` |
| `shifted_kaprekar_summary.pdf` | `88330e98959f8247a7fd204e97fca290` |

- **v9 is the current paper** (revised 24 November 2026, 13 pages, Zenodo Version 1.1). It answers
  a reader's comment that the paper was too terse: every term is defined where
  it first appears, a new section follows the start 1234567 at n = 7, c = 4
  through every step of the method, the column arithmetic, one family's
  histogram and the width cutoffs are derived, and Appendix D is a glossary.
  The theorem, the numbers and the proof data are unchanged. See
  [zenodo/CHANGES.md](zenodo/CHANGES.md). v8 (the Dolan title fix) is folded
  into v9.
- **Review.** The proof passed five adversarial review rounds, including a
  from-scratch independent re-verification. See [REVIEW_LOG.md](REVIEW_LOG.md).
- **What the theorem leaves open** is in [OPEN_PROBLEMS.md](OPEN_PROBLEMS.md):
  1. a case-free explanation of why unbalanced roots lose the balanced starting orbits
  2. the c ≡ 1 (mod 3) restriction (c ≡ 0 is now excluded by a digit-sum residue)
  3. a proof with fewer computed cases
  4. the no-escape lemma (proved, not yet in the paper) and unique attracting
     cycles (now settled)
  5. families in other bases
- **Structural analysis** of problems 1, 2 and 4b is in
  [notes/structural-analysis.md](notes/structural-analysis.md):
  - explicit column formulas in mirror-sum coordinates, and a complete
    fixed-point solver;
  - shift transfer F_{n,c+1} ≡ F_{n,c} + R_n;
  - the boundary class J(c) = {c−1, 10−c}, which consists of multiples of 3
    exactly when c ≡ 1 (mod 3);
  - a proof that the ten known unanimous cycles are the only ones for n ≥ 5;
  - sharp two-fixed-point cutoffs, 32/45 for shift 4 and 172/173 for shift 7;
  - a center-column analysis of the three exceptional widths
    ([notes/center-column.md](notes/center-column.md)).

All five constants attain the minimum digit sum of a nonzero ordinary Kaprekar output at their width. Their descending runs follow from a bound on carries. [Digit sums, runs and verifier](notes/descending-runs.md)

**Multiple shifts.** At five digits the nine positive shifts preserve a set of 252 numbers.
Any sequence using a shift other than 9 infinitely often brings every non-repdigit start into it.
Choosing the order can force any member, including 83951.
[Common trap and last-shift recovery](notes/shift-recovery.md) · [Fixed schedules and catalog](notes/multiple-shift-constants.md)

All large-width normalized output limits of the repdigit rule are rational. With arbitrary additive offsets, two overlapping 17-digit blocks of e each give a globally attracting fixed point. [Limit theorem and experiments with π, φ, e and four other constants](notes/named-constant-shifts.md)

Plotting the paired digit differences against their reversal gives exact half-width Kaprekar diagonals. At the three shifted roots, a single permutation of the root is the final predecessor for 94–99% of all starts. The five-digit map also shows where varying shifts first agree. [Structural maps and counts](notes/kaprekar-structural-maps.md) · [Three-page figure PDF](notes/figures/kaprekar-structural-maps.pdf)

For positive shifts at widths of at least five, the same three cases are selected by two conditions. There is exactly one non-repdigit fixed point, and that point has digit sum 9⌈n/2⌉. Counting the sorted digit pairs forces the widths and gives central blocks of one 5, one 5 and two 4s. A separate all-width proof shows that every unbalanced sole fixed point misses at least one of four explicit balanced starts. [Fixed-point equations](notes/balanced-fixed-points.md) · [Dynamical proof and orbit witnesses](notes/balance-obstruction.md)

At shift 7 every width from 30 onward has an explicit balanced start whose first iterate is on a two-cycle. Two alternating gap vectors persist when six or ten digits are added. Width 29 has no two-cycle. [Carry identities and witness generator](notes/balanced-cycle-entry.md)

The shift-7 two-cycle phases have exact 2-adic and 5-adic limits. Under canonical decimal truncation, every shift-7 orbit eventually reaches a fixed point. The limiting map admits nontrivial periodic orbits exactly at shifts 1 through 4. [10-adic limit, proof and verifier](notes/ten-adic-limit.md)

At shift 4 every width from 26 onward has a fixed point that all four prescribed balanced starts miss. From width 36 one can choose such a point whose basin reaches it in at most three steps. At shift 7 the starts $2P_n$ and $S_n$ become identical on step six at every odd width from 49 onward. [Basin proof, merger proof and verifiers](notes/finite-basin-capture.md)

For the shift-7 starts $2P_n$, $8P_n$ and $S_n$, a region of the gap space has an explicit entrance threshold for each parity. Inside it, successive steps put the width-dependent count at gaps 4, 1 and 2. A two-coordinate return formula predicts when this pattern ends, with real growth factor $3+\sqrt6$ and an exact factor of 3 in the gcd every six steps. Across all 5,977 odd widths from 49 to 12,001, the two merged starts reach a fixed point at 87, 119, 339 and 1,275. [Return proof and exact orbit census](notes/shift7-gap-return.md)

For every odd width $n\ge49$, an integer matrix built from decimal carries determines the eventual period and entry time of the two merged starts. The binary denominator of one reduced cofactor expression is $2^p-1$, where $p$ is the period. The same width graph identifies the cycle when different cycles have equal length. [Width formula, proof and independent checks](notes/shift7-width-period.md)

At odd shift-7 widths from 49 onward, five mirror sums and the presence of gaps 3, 6 and 9 characterize every final step into a fixed point. The two merged starts miss the entire $7D$ family, and widths 339 and 1,275 follow the same final three gap transitions relative to their respective roots. [Fixed-point entrance theorem and verifier](notes/shift7-fixed-entry.md)

The mirror sums in the three-step return prevent entry into either accessible fixed-point family. The exclusion persists across the first adjacent change of pairing and gives a finite width cutoff for any capture deadline. An independent interval proof over every odd width from 49 finds only 87 and 119 by step 53. Through width 40,001 the four eventual hits are 87, 119, 339 and 1,275. A width-only parity formula represents the complete cone and $W$ basins together at each dyadic scale. [Return obstruction, width predicate and verifiers](notes/shift7-width-parity.md)

After the opening, the merged shift-7 orbit passes random-mapping tests, and capture needs an exact landing on a cone or $W$ entrance target. The density of near misses around those targets predicts 3.7–4.0 captures through width 12,001, where four occur, and 0.27–0.40 for 12,003–40,001, where none occur. The same estimator is unbiased on 124 decoy targets. Expected captures per width decay like $m^{-1.42}$ to $m^{-1.45}$, leaving 0.31–0.38 beyond 40,001. [Capture statistics and verifier](notes/shift7-capture-statistics.md)

Every balanced fixed point overflows past 10^n, so a balanced width satisfies c·n ≡ 1 (mod 9). With the necessity of balance, this explains the residue shared by the three universal pairs, and it excludes shifts 3, 6 and 9 by arithmetic alone. Solving the fixed-point equations at all nine shifts lists every balanced fixed point at every width. One is alone at its width only at (4,7), (7,4), (13,7) and (22,7). In other bases universality does not force balance. [Overflow lemma, complete list and verifiers](notes/overflow-residue.md)

## Layout

| Path | Contents |
|---|---|
| `paper/` | The paper (`shifted_kaprekar_structural_results.pdf`, 13 pages) and the 2-page summary |
| `release/` | The release archive, unpacked: LaTeX source, readable proof text (`STRUCTURAL_RESULTS.md`), certificates, verifiers, SMT audit, `SHA256SUMS` |
| `zenodo/` | Zenodo metadata, changelog, review copy with additions highlighted, and the release zip exactly as packaged |
| `independent-checks/` | Review code and data: re-verifier, C enumerators, base-10 landscape for n ≤ 47, step distributions, other-base scan, decoded families, no-escape lemma |
| `notes/` | Structural analysis (problems 1, 2, 4b): write-up, scripts, attractor data, unanimous-cycle certificate |
| `docs/literature_review.pdf` | Literature review prepared for v3 |
| `OPEN_PROBLEMS.md`, `REVIEW_LOG.md` | What is left, and what was checked |

## Verify

Supplied verifier. It needs only the Python standard library, and assertions
must stay enabled:

    python3 -I release/standalone_results_verifier.py

Independent re-verification, which shares no code with the submission:

    python3 -I independent-checks/indep.py release
    python3 -I independent-checks/fuzz_sym.py

Checksums:

    cd release && sha256sum -c SHA256SUMS

Exhaustive enumeration:

    gcc -O2 -o quot independent-checks/quot.c && ./quot 2 47 0 1 2 3 4 5 6 7 8 9

Structural notes (each command prints PASS or a mismatch count of 0):

    python3 -I notes/scripts/check_formulas.py 7
    python3 -I notes/scripts/mirror_sum_check.py 9
    python3 -I notes/scripts/fixed_point_solver.py validate
    python3 -I notes/scripts/verify_unanimous_certificate.py
    python3 -I notes/scripts/verify_shift4_cutoffs.py
    python3 -I notes/scripts/verify_shift7_cutoffs.py
    python3 -I notes/scripts/verify_shift7_capture_statistics.py
    node notes/scripts/verify_center_column.js

## History

Each commit is the package as it stood at that review round:

| Version | Commit | Contents |
|---|---|---|
| v1 | `5d470c7` | Original upload: 2-page summary, code, certificates and history zips |
| v2 | `7705b0f` | First Zenodo package: 11-page paper with appendices and references |
| v6 | `0b29e2e` | Changelog entries v3–v6 (the v3–v5 packages were not kept): LaTeX, small-width verifier, related work |
| v7 | `f744c7d` | Dolan wording softened; `-O` guard added. **Published on Zenodo as Version 1.0** |
| v8 | `2b0111e` | Dolan title restored |
| v9 | `880a292` | Readability revision: definitions, worked example, derivations, glossary; 13 pages. **Published on Zenodo as Version 1.1** |

To inspect an earlier version: `git checkout 7705b0f` (for example).

## License

CC BY 4.0 (`LICENSE.md`), covering the paper, data and code, including
`independent-checks/`. Citation metadata is in `CITATION.cff`.

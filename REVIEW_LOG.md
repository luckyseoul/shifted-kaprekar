# Review log

There were five adversarial review rounds on 15 November 2026, one for each
version in this repo's history (commits `5d470c7` v1, `7705b0f` v2, `0b29e2e` v6, `f744c7d` v7, `2b0111e` v8). The v3–v5
packages were not kept. Their changes are recorded in `zenodo/CHANGES.md` and
are rolled into the v6 commit.

## What was checked, cumulatively

- **Supplied verifier.** `standalone_results_verifier.py` was run isolated from
  a clean directory with `python3 -I` on every version, and passed each time.
  `SHA256SUMS` matched in full every time.
- **Independent re-verifier.** `independent-checks/indep.py` was written from
  scratch and shares no code with the submission. It reads only the JSON
  certificates.
  - It re-proves all 114 unbounded fixed identities and the 7 cycle edges with
    its own symbolic evaluator. That evaluator runs column carries to the carry
    map's fixed point and uses interval-intersection pairing.
  - It re-checks all 375 finite witnesses (15,140 map evaluations).
  - It recomputes coverage and finds no gaps. Every tail cutoff matches the
    paper's tables.
  - Its evaluator passed 120,000 random tests against plain integer arithmetic
    and rejected a planted false identity (`fuzz_sym.py`).
- **Brute force without the quotient.** All 10^n starts for n ≤ 8 and every c
  (`brute.c`).
- **Full quotient graphs.** Every n ≤ 47 and every c, 460 cases (`quot.c`),
  cross-checked against 128-bit integer arithmetic through n = 38.
- **Combined result.** For 2 ≤ n ≤ 47 the universal pairs are exactly (3,0),
  (4,0), (7,4), (13,7) and (22,7). The sharp bounds 22, 27 and 49 and the three
  starts that attain them are confirmed.
- **Displayed cones (c = 1, 4, 7).** The column arithmetic was derived by hand.
  The stated histograms are exact, and the full two-parameter cones are fixed,
  not only the certified rays. 6,719 cone members were also checked
  numerically.
- **Appendices, each version.** Every Appendix A and B vector and the
  seven-cycle were extracted from the PDF text and re-proved for every t. All
  83 printed witnesses were verified, and the printed witnesses cover exactly
  the widths below the cutoffs.

## Round 1 (v1): findings and how they were resolved

| Finding | Status at v8 |
|---|---|
| c = 0 is Prichett–Ludington–Lapenta (1981), and "universal" is Kay–Downes-Ward's "unanimous"; neither was cited | Resolved: both cited, along with a wider literature section |
| The PDF did not contain the proof: families, cycle and witnesses existed only as JSON | Resolved: Appendices A and B |
| The title overclaimed, and n ≥ 5 was an unnecessary restriction | Resolved: title says "decimal repdigit-shifted"; small widths n ≤ 4 are stated and checked by `verify_small_widths.py` |
| The SMT audit is only partly independent (the column stage is shared logic) | Partly resolved: the paper says what the second encoding replaces but still calls it "independent". `independent-checks/` is independent in both stages |
| Missing lemmas: carry settling, and the step-count factorization | Resolved |
| Bare asserts with no `-O` guard; mismatched PDF bytes; font size | Resolved (the `-O` guard arrived in v7) |
| Addition: no-escape lemma | Not in the paper; proved in `independent-checks/README.md` (OPEN_PROBLEMS 4a) |
| Addition: unique-attracting-cycle table | Not in the paper (OPEN_PROBLEMS 4b) |
| Addition: exact step distributions | Not in the paper (`independent-checks/step_distributions.txt`) |
| Addition: other bases | Not in the paper (OPEN_PROBLEMS 5) |
| Remark on c ≡ 1 (mod 3) | Resolved: the paper notes it and says it has no explanation (OPEN_PROBLEMS 2) |

## Round 2 (v2)

The mathematics was correct.

| Finding | Status |
|---|---|
| Math printed as raw source text (`F_{n,c}`, `10^n`, `n>=5`) | Fixed in v3: LaTeX |
| Unattributed "rechecked independently … 40 values" sentence | Removed in v3 |
| Missing space: "witnesses.Shift 1" | Fixed |
| Package README pointed to files outside the package | Fixed in v3 |
| CITATION.cff type | Explained in the file (CFF allows only software or dataset) |
| 2-page summary covered only n ≥ 5 | Fixed: the summary now covers n ≥ 2 |

## Round 3 (v6)

The mathematics was unchanged and correct.

| Finding | Status |
|---|---|
| Zenodo references Savić [10], Kahramanlar [18] and Galochkin [19] could not be confirmed (Zenodo is blocked from the review environment, and title searches returned nothing) | Confirmed on 15 November 2026 through the desktop browser. Records 20101403, 21472305 and 23410427 resolve, and their titles, authors and dates match the paper |
| Dolan [12]: "five infinite families" could not be confirmed | Softened in v7 |
| Devlin–Zeng [16]: the arXiv paper is real, but the journal details (Integers 21, A97) could not be confirmed | Unchanged |

## Round 4 (v7)

| Finding | Status |
|---|---|
| The v7 edit introduced a typo in Dolan [12]'s title: "Kaprekar constant" | Fixed in v8 |

## Round 5 (v8)

The only change from v7 was the [12] title. The paper text is otherwise
identical, the package is clean, both verifiers pass, and the paper PDF matches
the one in the package byte for byte.

Two minor references are not cited: Iwasaki (2024), which gives a complete
classification of base-10 Kaprekar fixed points, and Walden (2005).

## Publication check

Zenodo record 10.5281/zenodo.24251809 (Version 1.0, 15 November 2026) holds
the v7 files, commit `f744c7d`, verified by md5 for all three files. The
published PDF therefore still has the singular "Kaprekar constant" in the title
of reference [12]. v8 corrects it, and is not on Zenodo.

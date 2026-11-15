# Changes made to the paper and release (15 Nov 2026)

Every change is listed below. The mathematical content and claims are the
author's and are unchanged; additions only explain or list what the
certificates already contain. Every new sentence or table was checked by
independent code (`review_materials/`).

The yellow-highlighted copy is
`review_materials/paper_REVIEW_COPY_additions_highlighted.pdf`. The full
line-by-line diff is `review_materials/STRUCTURAL_RESULTS.diff`.

## Main paper (`STRUCTURAL_RESULTS.md` → `shifted_kaprekar_structural_results.pdf`, 11 pages)

The main PDF used to be the 2-page summary. It is now typeset from the full
proof text by the new `build_paper.py`, which uses Markdown and Chrome, with
all fonts embedded.

**Added (all marked in the review copy):**

1. **ORCID** 0009-0006-4412-4445 in the author line.
2. **Abstract** (new). It is built only from claims already in the paper.
3. **Definition of "sharp maximum iterations"**: the largest, over non-repdigit
   starts, of the least k ≥ 0 with F^k(x) equal to the attractor.
4. **Small widths paragraph.**
   - n ≤ 4 is settled by enumeration: n=1 has no non-repdigit starts, n=2 has
     no universal pair, and only (3,0)→495 and (4,0)→6174 are universal.
   - These are the classical constants [1,2,4,5].
   - Including them, there are five pairs for n ≥ 2.
   - Brute force confirms this for n=2..6.
5. **Gap 1, realizability.** The digits d_0…d_{m−1} followed by zeros sort to
   a_i=d_i and a_{n−1−i}=0. This also adds the definition of an "admissible"
   vector, and a sentence that F depends on x only through its paired
   differences.
6. **Gap 2, distinct lifts.** If Phi(z)=z then F(U(z))=U(z). Since
   Q(U(z))=z, different fixed z give different numbers, and U(z) is not a
   repdigit. Cycles lift the same way.
7. **Carry-settling proof**: carries lie in {−1,0,1} and the update is
   monotone, so a run changes carry at most twice. The κ=10 example uses
   both changes.
8. **Terminology paragraph** defining affine state, period in m, residue,
   ray, cone, affine identity, branch boundary and tail cutoff.
9. **Shift 4.** Added the missing "z_7=0" to the pairing list. Added a note
   that d ≥ 1 is needed, because d=0 is not fixed (checked for a ≤ 14, both
   parities).
10. **Corollary: c ∈ {1,4,7} (c ≡ 1 mod 3) for n ≥ 5.** This is stated as a
    consequence of the families and witnesses, with an explicit note that no
    conceptual explanation is given. It matches the certificate's own
    theorem string.
11. **Witness form and arithmetic**: 73 + 11 + 291 = 375, with
    121 + 170 = 291 for c=4/7.
12. **SMT breakdown**: 199 = 114 fixed-state + 7 cycle-edge + 78 distinctness
    queries.
13. **Citations in the Scope section.**
    - [3,4,5] for the paired-difference reduction.
    - [4] for consistency with the c=0 classical result.
    - [6,7,8] for other bases and variants.
    - OEIS A164733, A164731 and A099009 [9].
14. **References section (9 entries).** Each was checked against a web
    source (publisher, DOI or journal page, OEIS):
    - Kaprekar 1949 and 1955, *Scripta Math.*
    - Prichett 1978, Crelle 303/304
    - Prichett–Ludington–Lapenta 1981, *Fibonacci Quart.* 19(1) 45–52
    - Hasse–Prichett 1978, Crelle 299/300
    - Yamagami–Matsui 2019, *Symmetry* 11(7) 885
    - Kay–Downes-Ward 2022, JIS 25, Art. 22.6.7
    - Bajorska-Harapińska et al. 2017, Gliwice, pp. 233–258
    - OEIS

    The two Kaprekar *Scripta* entries come from the reference list of the
    1981 paper. I did not see them in the original journal.
15. **Appendix A**: the 30 pairs of affine fixed families for
    c=0,2,3,5,6,8,9 and all 73 finite witnesses, taken from
    `global-mod3-obstruction-certificate.json`.
16. **Appendix B**: the shift-1 data.
    - The odd tail pairs for m=3t+r, t ≥ 4.
    - The 10 small odd-width witnesses (cycles at n=5..17, fixed pairs at
      n=19, 21, 23).
    - The persistent 7-cycle for even n ≥ 8.
    - The n=6 fixed pair.

    Each affine row was rechecked for 40 consecutive t, and each witness by
    direct iteration.

**Reworded (version-history wording removed; no change in meaning):**

- Deleted "The previous n<=32 restriction has been removed."
- "Even c=1 is excluded by the previous seven-cycle" → "… by a persistent seven-cycle".
- "Previously certified competing fixed families" → "Competing fixed families (Appendix A)".
- "For c4/c7 the new cutoffs are" → "For c4/c7 the cutoffs are".
- "The boundary A=10" → "The boundary κ=10", because A already denotes the ascending sort.

## Two-page summary (now `shifted_kaprekar_summary.pdf`, built by `build_report.py`)

- **Title** now matches the paper: "Complete classification of decimal repdigit-shifted Kaprekar maps".
- **ORCID** added to the author line.
- **Version-history wording removed.**
  - The "now covers all widths; earlier n ≤ 32 restriction removed" sentence
    is replaced by: "For n ≤ 4 the only universal pairs are the classical
    (3,0) and (4,0), with attractors 495 and 6174."
  - "new cutoffs" → "cutoffs"; "Earlier families" → "Competing fixed families";
    "a new two-parameter family" → "a two-parameter family"; "three earlier
    fixed rays" → "three further fixed rays".
- **Added** "so a universal shift must be 1, 4, or 7".
- "accompanying proof text" → "the full paper", which also has the remaining
  families, witnesses and references.
- **Font size**: the last paragraph is now the same size as the rest.
- **Output file** renamed from `shifted_kaprekar_structural_results.pdf` to
  `shifted_kaprekar_summary.pdf`.

## Release folder (`kaprekar_structural_results_v1.zip`, 236 files)

- **Removed** `history/` (both zips). Not needed for reproduction.
- **README.md**:
  - Added the ORCID.
  - Removed the "now"/"earlier"/"new" wording and the SymPy remark, which
    applied only to discovery scripts in history.
  - The history line now says that history is not included.
  - Added the Z3 `LD_LIBRARY_PATH` note for pip installs, and a warning that
    the audit rewrites `smt-checks/` and its JSON.
  - Listed both PDFs and how to build them.
- **New files**: `build_paper.py`, `shifted_kaprekar_summary.pdf`, `CITATION.cff`, `LICENSE.md` (CC BY 4.0).
- **SHA256SUMS** regenerated (235 entries).
- **Unchanged**:
  - All verifiers, certificates and `smt-checks/`.
  - `standalone_results_verifier.py`, which is byte-identical.
  - `ROUTE_LOG.md`, a provenance log whose "previous version" wording was left as is.

## Not done (from REVIEW.md)

- **Standalone report label.** The report still prints
  `"independent_smt_queries": 199` without calling it a recorded count.
  Changing that would alter the verified checker.
- **`build_standalone.py`** is still not byte-reproducible because of ZIP
  timestamps. I left it unchanged for the same reason.
- **Small width notation.** The shift-4 parameter d still shares a letter
  with the paired differences d_i.

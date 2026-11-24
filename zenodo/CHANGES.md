# Changes made to the paper and release (15 Nov 2026)

## v9 (this version, 24 Nov 2026)

Published on Zenodo as Version 1.1, DOI 10.5281/zenodo.24517044.

A reader found the paper too terse to assess the methods. This revision makes
it readable without changing the theorem, the numbers or the proof data.

- **Terms defined where they first appear** (width, repdigit, shift, start,
  fixed point, cycle, universal, sharp maximum, attaining start, state,
  realizer, mass, affine state, ray, cone, tail cutoff, witness, competing
  families, and others), with a plan of the paper.
- **New section "A worked example: n = 7, c = 4"** follows 1234567 through the
  map, the paired differences, the state, the column arithmetic, the pairing,
  the lift and the step count. The new `brute_n7_c4.c` enumerates all 10^7
  starts and confirms it (no other cycle, at most 22 steps, 126 attaining
  starts).
- **Derived steps that were only stated:** why the carry changes at most twice
  on a run of equal coefficients, why one symbolic check covers every t, how a
  start's step count relates to its state's depth, and the shift 4 and shift 7
  width cutoffs. How to read Appendix A is explained with an example.
- **Appendix C** derives the shift 4 family's output histogram column by column.
- **Appendix D** is a glossary of every term and symbol.
- Layout polished to 13 pages. SHA256SUMS regenerated; the release README now
  says STRUCTURAL_RESULTS.md covers the proof but not the v9 additions.

## v8

- **Reference [12] typo corrected.** The Dolan 2011 title is restored to the
  published form "A classification of Kaprekar constants" (plural). No other
  text was changed. SHA256SUMS, the release zip and the package were rebuilt.

## v7

- **Dolan [12] wording softened.** The paper now says that Dolan classifies all
  base-10 Kaprekar fixed points, without "into five infinite families". The
  Dolan 2011 *Mathematical Gazette* article is closed-access (no OA copy on
  Unpaywall, OpenAlex or Semantic Scholar), so that five-family claim could not
  be confirmed from the source. The five-set classification is Iwasaki,
  *Fibonacci Quart.* 62 (2024), no. 4, 275–281; that reference was not added.
- **Dolan title corrected** to the published form "A classification of Kaprekar
  constant" (singular), as given by Crossref, Cambridge/the Gazette, and
  Devlin–Zeng's bibliography.
- **`verify_three_universal_cases.py`** now has the same `python -O` guard as
  the standalone verifier: `if not __debug__: raise SystemExit('Run without -O')`.
  The existing `check()` helper is unchanged.
- Zenodo references [10], [18], [19] and Devlin–Zeng [16] were rechecked
  against the sources; no wording changes were needed. The Zenodo draft was
  not modified.
- Highlighted copy: v7 changes are in wavy-underlined purple (v6 still
  underlined orange, v5 magenta, v4 bold green, v2/v3 blue).
- SHA256SUMS, the standalone verifier, the release zip and the package were
  rebuilt. The classification and proof data are unchanged.

## v6

- **Small-width image count fixed.** `verify_small_widths.py` now computes the
  image of every start for every (n,c), including n=1, before any early
  return, and counts what it actually computed. It then checks that the count
  equals 111,100, so the reported `images_computed: 111100` is true. Logs and
  JSON were regenerated, the standalone verifier was rebuilt, and the release
  README states the count. The classification is unchanged.
- **Reference [20]** now cites the published version: J. Integer Seq. 29
  (2026), Article 26.4.7,
  https://cs.uwaterloo.ca/journals/JIS/VOL29/Ono/ono3.html, with
  arXiv:2606.20439 kept as the preprint. Author name as on JIS
  ("Dinesh Thakur").
- **Zenodo references [10], [18], [19]** were rechecked. Each DOI resolves
  (HTTP 200) and the Zenodo API confirms its title, author and date. The
  record URLs were added to the reference entries.
- **Galochkin [19] sentence made precise:** it proves that cycle lengths are
  unbounded in base 12, using one explicit parametric family certified with
  digit-multiplicity indices and exact affine arithmetic.
- `.zenodo.json`: added the JIS URL as a `cites` identifier.
- Highlighted copy: v6 changes are in underlined orange.
- SHA256SUMS, the release zip and the package were rebuilt.

## v5

- **Related work added, each cited in context** (refs [10]–[20]; existing
  numbering [1]–[9] unchanged). All details checked against Crossref, arXiv,
  Zenodo or the journal page.
  - Additive constants: Savić 2026 [10], Young 1993 [11].
  - Classical classifications and methods: Dolan 2011 [12],
    Lapenta–Ludington 1979 [13], Ludington 1979 [14], Eldridge–Sagong 1988 [15].
  - Step-count results: Devlin–Zeng 2021 [16], Yamagami 2018 [17].
  - Related methods: Kahramanlar 2026 [18] (gap reduction), Galochkin 2026 [19]
    (affine checker), Chen–Ono–Schwartz–Thakur 2026 [20] (Lean formalization).
- **Scope note after the theorem:** the classification covers only repdigit
  shifts c·Rₙ mod 10ⁿ; other added constants (Savić's 48, 88, 488, …) are
  outside it and can behave differently. Young's n=2 table agrees with our
  enumeration (adding 11 gives the fixed point 11 and a five-cycle).
- Same additions in STRUCTURAL_RESULTS.md and the release README. The summary
  gains a scope paragraph and a related-work sentence.
- `.zenodo.json`: scope sentence in the description, plus 11 new `cites`
  identifiers. `zenodo_metadata.md` updated to match. Paper is now 9 pages.
- Highlighted copy: v5 additions in magenta (v4 still bold green, v2/v3 blue).
- No math, code or proof data changed. SHA256SUMS, the release zip and the
  package were rebuilt.

## v4

- **Repdigit wording fixed (page 2).** Repdigits have count vector
  z=(m,0,…,0), which is not the zero vector. "z is nonzero" is replaced by
  ∑_{j=1}^{9} z_j > 0 ("non-repdigit state") in the quotient section, the
  lifting argument (now "two distinct fixed non-repdigit states"; the
  repdigit state is always fixed and never counted), and the positive-graph
  section ("non-repdigit quotient states", "escape to the repdigit state").
  Same changes in STRUCTURAL_RESULTS.md, the 2-page summary and the
  highlighted copy. The code already used this condition:
  `positivity_threshold(sum(z[1:]))` in every tail check, the zero difference
  tuple (= repdigit state) excluded in `verify_three_universal_cases.py`, and
  `(<= z_1+...+z_9 0)` in every SMT query.
- **Small widths now in the shipped checker.** New `verify_small_widths.py`
  computes every start for n=1,…,4 and every c, and requires the universal
  pairs to be exactly (3,0)→495 and (4,0)→6174 (n=1 has no non-repdigit
  starts). It is called by `verify_complete_classification.py` (report field
  `components.small_widths`) and embedded in `standalone_results_verifier.py`,
  which was rebuilt. The paper, summary and README say so.
- **Report field renamed.** `independent_smt_queries` → `expected_smt_queries`
  in the ordinary verifier output, the JSON report and both logs, because
  that run does not execute Z3. The top-level theorem string now covers n ≥ 2.
- **Layout.** The first fixed-family statement (shift 1, odd widths) is kept
  together on one page.
- SHA256SUMS (now 236 entries), the release zip and this package were
  regenerated.

## v3

- **Math is typeset properly.**
  - The full paper is now built with LaTeX from `shifted_kaprekar_paper.tex`,
    with all fonts embedded. It is 8 pages instead of 11, because of
    typesetting only.
  - Subscripts, superscripts, ≥, Φ, ⌊ ⌋ and binomials are rendered as real
    math throughout: abstract, body, tables and appendices. No raw markup
    remains; I checked by rendering every page and scanning the PDF text.
  - Word-level adjustments made during conversion: "c4/c7" → "c=4 and c=7";
    "a-1,b+7" → "(a−1, b+7)"; "a+5,b+1" → "(a+5, b+1)"; "219,5004,167959" →
    "219, 5004, 167959".
- **Removed the last sentence of Appendix B**, about the appendices being
  "rechecked independently … 40 consecutive parameter values".
- **Fixed the missing space** "witnesses.Shift 1". It came from how the
  markers were stripped, which had also merged two other paragraphs in the
  Markdown. Both are fixed, and the PDF text was scanned for any other
  missing spaces.
- **Math content unchanged.** Every number in the v2 and v3 paper text
  matches, except the removed "40". The formulas were cross-checked against
  the Markdown source, and the appendix tables are generated from the same
  certificate JSON.
- **2-page summary.**
  - The theorem is now stated for all n ≥ 2: (3,0)→495, (4,0)→6174, plus the
    three pairs.
  - The scope line now reads "for all n ≥ 2".
  - The formula lines are typeset with subscripts, superscripts, ≥ and −
    instead of raw `F[n,c]`, `10^n` and `>=`.
- **`verify_three_universal_cases.py`.**
  - The bare `assert`s are replaced by an explicit `check()` that raises
    `RuntimeError`, so `python -O` can no longer skip them.
  - Tested with and without `-O`, both PASS. A deliberately broken value
    exits nonzero under `-O`.
  - Because this module is embedded in the standalone checker,
    `standalone_results_verifier.py` was rebuilt. Its embedded files match
    the readable files byte for byte, and it still passes.
- **`CITATION.cff`.**
  - The top-level type is `software`, since CFF allows only
    software/dataset, and it describes the code archive.
  - The paper is under `preferred-citation` as `type: article`,
    `status: preprint`, publisher Zenodo.
  - The DOI lines are commented TODO placeholders.
  - It validates against CFF 1.2.0.
- **Metadata.** `.zenodo.json` and `zenodo_metadata.md` now use Unicode or
  HTML math (n ≥ 5, 10ⁿ, Dₙ) and include the n ≤ 4 cases.
- **Release.** `build_paper.py` (Chrome-based) was replaced by
  `shifted_kaprekar_paper.tex`. README updated. SHA256SUMS regenerated
  (235 entries).
- **Package README and CHANGES** no longer refer to files outside the package.

## v2


Every change is listed below. The mathematical content and claims are the
author's and are unchanged; additions only explain or list what the
certificates already contain. Every new sentence or table was checked by
independent code.

In `paper_REVIEW_COPY_additions_highlighted.pdf` (in
`metadata_do_not_upload/`), all text added in revision is shown in blue.

### Main paper (`STRUCTURAL_RESULTS.md` → `shifted_kaprekar_structural_results.pdf`)

The main PDF used to be the 2-page summary. It now contains the full proof
text (typeset with LaTeX as of v3).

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

### Two-page summary (now `shifted_kaprekar_summary.pdf`, built by `build_report.py`)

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

### Release folder (`kaprekar_structural_results_v1.zip`, 236 files)

- **Removed** `history/` (both zips). Not needed for reproduction.
- **README.md**:
  - Added the ORCID.
  - Removed the "now"/"earlier"/"new" wording and the SymPy remark, which
    applied only to discovery scripts in history.
  - The history line now says that history is not included.
  - Added the Z3 `LD_LIBRARY_PATH` note for pip installs, and a warning that
    the audit rewrites `smt-checks/` and its JSON.
  - Listed both PDFs and how to build them.
- **New files**: `shifted_kaprekar_summary.pdf`, `CITATION.cff`, `LICENSE.md` (CC BY 4.0). In v3, `shifted_kaprekar_paper.tex` was added and `build_paper.py` removed.
- **SHA256SUMS** regenerated (235 entries).
- **Unchanged**:
  - All certificates and `smt-checks/`, and all verifiers except `verify_three_universal_cases.py` (changed in v3).
  - `standalone_results_verifier.py`, which is byte-identical in v2. In v3 it was rebuilt; see above.
  - `ROUTE_LOG.md`, a provenance log whose "previous version" wording was left as is.

### Not done

- **Standalone report label.** The report still prints
  `"independent_smt_queries": 199` without calling it a recorded count.
  Changing that would alter the verified checker.
- **`build_standalone.py`** is still not byte-reproducible because of ZIP
  timestamps. I left it unchanged for the same reason.
- **Small width notation.** The shift-4 parameter d still shares a letter
  with the paired differences d_i.

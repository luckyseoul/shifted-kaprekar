# Zenodo metadata (v3, nothing uploaded)

Copy these into the Zenodo "New upload" form, or let Zenodo read `.zenodo.json`.

## Files to upload (one record, Publication → Preprint)

1. `shifted_kaprekar_structural_results.pdf`: the full paper (9 pages, typeset with LaTeX). Make it the **default preview file**.
2. `shifted_kaprekar_summary.pdf`: the 2-page summary.
3. `kaprekar_structural_results_v1.zip`: code, certificates and proof data. History zips are not included.

These three files are at the top level of this package.

## Fields

| Field | Value |
|---|---|
| Resource type | Publication / Preprint |
| Title | Complete classification of decimal repdigit-shifted Kaprekar maps |
| Creator | Perry, Nicholas. Affiliation: Independent Researcher. ORCID: 0009-0006-4412-4445 |
| Publication date | 2026-11-15 (or the upload date) |
| Version | 1.1 (1.0 was published 15 Nov 2026) |
| Language | English |
| Access | Open |
| License | **CC BY 4.0** (Creative Commons Attribution 4.0 International) for the whole record, including the code. `LICENSE.md` in the zip says so. |
| Keywords | Kaprekar map; Kaprekar routine; Kaprekar constant; digit sorting; repdigit; fixed points; discrete dynamical systems; computer-assisted proof; recreational mathematics; number theory |
| Subjects (optional) | MSC 2020: 11A63 (radix representation; digital problems), 11Y55 (calculation of integer sequences) |
| Related identifiers (placeholders) | `is supplemented by` → GitHub repo URL **[if any]**; `is referenced by` → OEIS A-numbers **[after acceptance]**; `cites` → Prichett–Ludington–Lapenta 1981 and the 11 references added in v5 (Savić 2026, Young 1993, Dolan 2011, Lapenta–Ludington 1979, Ludington 1979, Eldridge–Sagong 1988, Devlin–Zeng 2021, Yamagami 2018, Kahramanlar 2026, Galochkin 2026, Chen–Ono–Schwartz–Thakur 2026), all already in .zenodo.json; `is new version of` → **[only if an earlier version is ever posted]** |
| Funding | none |

## Description (abstract)

For n-digit decimal strings (leading zeros retained) and a digit c ∈ {0,…,9}, consider the shifted Kaprekar map F(x) = (Dₙ(x) − Aₙ(x) + c·Rₙ) mod 10ⁿ. Here Dₙ and Aₙ sort the digits in descending and ascending order, and Rₙ = (10ⁿ − 1)/9. Call (n,c) universal if every non-repdigit start reaches the same non-repdigit fixed point.

We prove, with computer assistance, that for every n ≥ 5 the universal pairs are exactly (7,4), (13,7) and (22,7). Their fixed attractors are 3974085, 7642097543088 and 7654332108776443220988, and their sharp maximum iteration counts are 22, 27 and 49.

The proof works on the multiplicities of paired digit differences, on which the map acts uniformly in the width. Explicit infinite fixed-point families and a persistent seven-cycle exclude every sufficiently large width. 375 explicit finite witnesses close the remaining negative cases. Complete quotient graphs (219, 5,004 and 167,959 states) settle the three positive cases. For n ≤ 4 the only universal pairs are the classical (3,0) and (4,0), with attractors 495 and 6174. For n ≥ 5 a universal shift must be 1, 4 or 7. The classification concerns only repdigit shifts c·Rₙ; other added constants (for example the non-repdigit constants of Savić 2026) are outside it and can behave differently.

The release includes a standard-library-only Python verifier. It rechecks 114 unbounded fixed-state identities, seven unbounded cycle edges, 375 finite cases and all three positive graphs, and it enumerates every start for n ≤ 4 and every c. An optional independent Z3 audit is also included (199 queries, all UNSAT). These are reproducible computational checks, not peer review. Novelty and priority have not been established.

## AI-assistance disclosure (Notes field)

> AI assistance was used in the research, implementation and preparation. The author is responsible for all content. The computational checks are reproducible verification, not external peer review.

This matches the wording already in the paper and README.

## Before you press Publish

- Read the highlighted copy `metadata_do_not_upload/paper_REVIEW_COPY_additions_highlighted.pdf` and `CHANGES.md`. Every addition is written in your name.
- A Zenodo DOI is permanent; later fixes become version 2.
- Optional: click "Reserve DOI" first, then add it to the PDF, `CITATION.cff` and `.zenodo.json`, and rebuild.

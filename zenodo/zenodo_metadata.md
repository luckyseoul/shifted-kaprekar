# Zenodo metadata (v2, nothing uploaded)

Copy these into the Zenodo "New upload" form, or let Zenodo read `.zenodo.json`.

## Files to upload (one record, Publication → Preprint)

1. `shifted_kaprekar_structural_results.pdf`: the full paper (11 pages). Make it the **default preview file**.
2. `shifted_kaprekar_summary.pdf`: the 2-page summary.
3. `kaprekar_structural_results_v1.zip`: code, certificates and proof data. History zips are not included.

These three files are also bundled in `/workspace/zenodo_package_v2.zip`.

## Fields

| Field | Value |
|---|---|
| Resource type | Publication / Preprint |
| Title | Complete classification of decimal repdigit-shifted Kaprekar maps |
| Creator | Perry, Nicholas. Affiliation: Independent Researcher. ORCID: 0009-0006-4412-4445 |
| Publication date | 2026-11-15 (or the upload date) |
| Version | 1.0 |
| Language | English |
| Access | Open |
| License | **CC BY 4.0** (Creative Commons Attribution 4.0 International) for the whole record, including the code. `LICENSE.md` in the zip says so. |
| Keywords | Kaprekar map; Kaprekar routine; Kaprekar constant; digit sorting; repdigit; fixed points; discrete dynamical systems; computer-assisted proof; recreational mathematics; number theory |
| Subjects (optional) | MSC 2020: 11A63 (radix representation; digital problems), 11Y55 (calculation of integer sequences) |
| Related identifiers (placeholders) | `is supplemented by` → GitHub repo URL **[if any]**; `is referenced by` → OEIS A-numbers **[after acceptance]**; `cites` → doi:10.1080/00150517.1981.12430124 (Prichett–Ludington–Lapenta 1981; already in .zenodo.json); `is new version of` → **[only if an earlier version is ever posted]** |
| Funding | none |

## Description (abstract)

For n-digit decimal strings (leading zeros retained) and a digit c in {0,…,9}, consider the shifted Kaprekar map F_{n,c}(x) = (D_n(x) − A_n(x) + c·R_n) mod 10^n. Here D_n and A_n sort the digits in descending and ascending order, and R_n = (10^n − 1)/9. Call (n,c) universal if every non-repdigit start reaches the same non-repdigit fixed point.

We prove, with computer assistance, that for every n ≥ 5 the universal pairs are exactly (7,4), (13,7) and (22,7). Their fixed attractors are 3974085, 7642097543088 and 7654332108776443220988, and their sharp maximum iteration counts are 22, 27 and 49.

The proof works on the multiplicities of paired digit differences, on which the map acts uniformly in the width. Explicit infinite fixed-point families and a persistent seven-cycle exclude every sufficiently large width. 375 explicit finite witnesses close the remaining negative cases. Complete quotient graphs (219, 5,004 and 167,959 states) settle the three positive cases. For n ≤ 4 the only universal pairs are the classical (3,0) and (4,0), with attractors 495 and 6174. For n ≥ 5 a universal shift must be 1, 4 or 7.

The release includes a standard-library-only Python verifier. It rechecks 114 unbounded fixed-state identities, seven unbounded cycle edges, 375 finite cases and all three positive graphs. An optional independent Z3 audit is also included (199 queries, all UNSAT). These are reproducible computational checks, not peer review. Novelty and priority have not been established.

## AI-assistance disclosure (Notes field)

> AI assistance was used in the research, implementation and preparation. The author is responsible for all content. The computational checks are reproducible verification, not external peer review.

This matches the wording already in the paper and README.

## Before you press Publish

- Read the highlighted copy `review_materials/paper_REVIEW_COPY_additions_highlighted.pdf` and `CHANGES.md`. Every addition is written in your name.
- A Zenodo DOI is permanent; later fixes become version 2.
- Optional: click "Reserve DOI" first, then add it to the PDF, `CITATION.cff` and `.zenodo.json`, and rebuild.

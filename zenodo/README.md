# Zenodo package v6: Complete classification of decimal repdigit-shifted Kaprekar maps

Nicholas Perry (Independent Researcher, ORCID 0009-0006-4412-4445). Version 1.0, 15 Nov 2026.
Status: **prepared, not uploaded.** One record: Publication → Preprint, CC BY 4.0.

## Upload these 3 files (top level of the package)

| File | What it is |
|---|---|
| `shifted_kaprekar_structural_results.pdf` | The full paper. It is 9 pages, typeset with LaTeX, and includes references and appendices. Set it as the preview file. |
| `shifted_kaprekar_summary.pdf` | The 2-page summary. |
| `kaprekar_structural_results_v1.zip` | Code, certificates, proof data and the LaTeX source (237 files). |

## Supporting files in `metadata_do_not_upload/`

| File | What it is |
|---|---|
| `.zenodo.json`, `CITATION.cff` | Machine-readable metadata. `CITATION.cff` is also inside the code zip. |
| `zenodo_metadata.md` | Form fields and the abstract in readable form. |
| `CHANGES.md` | Every edit made to the paper and release. |
| `paper_REVIEW_COPY_additions_highlighted.pdf` | The full paper: text added in the v2/v3 revision in blue, text changed in v4 in bold green, text added in v5 in magenta, text changed in v6 in underlined orange. |
| `README.md` | This file. |

## Reproduce

```bash
python3 -m zipfile -e kaprekar_structural_results_v1.zip .
cd kaprekar_structural_results
sha256sum -c SHA256SUMS                  # 236 OK
python3 standalone_results_verifier.py   # three rows, then JSON with "verification": "PASS"
```

The first three lines of output should be:

```text
7 4 219 21 22 22
13 7 5004 26 27 27
22 7 167959 48 49 49
```

The optional Z3 audit is described in the zip's README. Run it in a copy of the folder. To rebuild the paper PDF, run `tectonic shifted_kaprekar_paper.tex` or `pdflatex`.

## Final verification (15 Nov 2026, America/Chicago)

I unpacked the final zip in an empty temp folder and ran these checks:
- All 236 checksums are OK.
- The standalone verifier passes, and refuses to run under `-O`.
- `verify_three_universal_cases.py` and the new `verify_small_widths.py` pass both with and without `-O`.
- `verify_complete_classification.py` passes and reports `expected_smt_queries: 199` (a count only; Z3 is not run there).
- Pages with changed text (paper pp. 6–7) were checked visually; the shift-1 statement stays on one page.
- `verify_small_widths.py` reports and checks `images_computed: 111100`.
- The Z3 audit passes, with 199/199 UNSAT.
- The LaTeX source compiles.

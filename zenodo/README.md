# Zenodo package v2: Complete classification of decimal repdigit-shifted Kaprekar maps

Nicholas Perry (Independent Researcher, ORCID 0009-0006-4412-4445). Version 1.0, 15 Nov 2026.
Status: **prepared, not uploaded.** One record: Publication → Preprint, CC BY 4.0.

## Upload these 3 files (also bundled in `/workspace/zenodo_package_v2.zip`)

| File | What it is |
|---|---|
| `shifted_kaprekar_structural_results.pdf` | The full paper, 11 pages, with references and appendices. Set it as the preview file. |
| `shifted_kaprekar_summary.pdf` | The 2-page summary. |
| `kaprekar_structural_results_v1.zip` | Code, certificates and proof data (236 files). `history/` is not included. |

## Supporting files (don't upload)

| File | What it is |
|---|---|
| `.zenodo.json`, `CITATION.cff` | Metadata, with ORCID, license and DOI placeholder. `CITATION.cff` is also inside the zip. |
| `zenodo_metadata.md` | Form fields and the abstract, readable version. |
| `CHANGES.md` | Every edit made to the paper and release. |
| `REVIEW.md` | The original referee review. |
| `review_materials/` | Highlighted review copy of the paper, diffs, the original text, and the check scripts. |

## Reproduce

```bash
python3 -m zipfile -e kaprekar_structural_results_v1.zip .
cd kaprekar_structural_results
sha256sum -c SHA256SUMS                  # 235 OK
python3 standalone_results_verifier.py   # three rows, then JSON with "verification": "PASS"
```

Expected first lines:

```text
7 4 219 21 22 22
13 7 5004 26 27 27
22 7 167959 48 49 49
```

The optional Z3 audit is described in the zip's README. Run it in a copy of the folder.

## Final verification (15 Nov 2026, America/Chicago)

The final zip was unpacked in an empty temp folder. All 235 checksums were OK, and the standalone verifier passed. It is byte-identical to the original. The Z3 audit passed, with 199/199 UNSAT.

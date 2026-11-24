# Complete classification of decimal repdigit-shifted Kaprekar maps

Nicholas Perry, Independent Researcher. ORCID 0009-0006-4412-4445. 15 November 2026.
Computer-assisted theorem; novelty and priority remain unconfirmed.

Retain leading zeros, put R_n=(10^n-1)/9, and iterate

    F_{n,c}(x) = (D_n(x)-A_n(x)+c R_n) mod 10^n.

D and A sort the n digits descending and ascending; c is in 0,...,9.
Universal means every non-repdigit start reaches the same non-repdigit
fixed point. A unique attracting longer cycle does not meet this definition.

**Theorem. For every n>=5, the universal pairs are exactly:**

| n | c | Fixed attractor | Sharp maximum steps |
|---:|---:|---:|---:|
| 7 | 4 | 3974085 | 22 |
| 13 | 7 | 7642097543088 | 27 |
| 22 | 7 | 7654332108776443220988 | 49 |

**Small widths.** For n<=4 the only universal pairs are (3,0) with attractor
495 and (4,0) with attractor 6174 (n=1 has no non-repdigit starts). Hence for
every n>=2 the universal pairs are exactly (3,0), (4,0), (7,4), (13,7) and
(22,7). The shipped verifiers check this by exhaustive enumeration of all 10^n
starts for n=1,...,4 and every c (`verify_small_widths.py`, also embedded in
the standalone checker). It computes all 111,100 images (10^n for each
n=1,...,4 and each of the 10 shifts) and reports this count as `images_computed`.

This is an all-width classification, proved by exact infinite families and
finite witnesses. The theorem
concerns this specified decimal operator, repdigit shifts, modular overflow,
and non-repdigit starts. Arbitrary shifts, other bases, and other variants
are outside its scope. In particular, other added constants (for example
the non-repdigit constants 48, 88, 488, ... of Savić 2026,
doi:10.5281/zenodo.20101403) are not covered and can behave differently.

## Reproduce with one file

Python 3.9+, standard library only, with assertions enabled:

```bash
python3 standalone_results_verifier.py
```

This file embeds all required source and proof data, works from any directory,
and requires no network or external input files. It checks all infinite
identities with exact affine arithmetic, all finite negative witnesses with
ordinary decimal arithmetic, and every quotient state in each positive case.
It passed from /tmp; a recorded run took approximately two seconds on the
execution host. Memory is dominated by the 167,959-state positive graph.

The positive output is:

```text
7 4 219 21 22 22
13 7 5004 26 27 27
22 7 167959 48 49 49
```

Columns: width, shift, non-repdigit quotient states (count vectors z with
z_1+...+z_9>0), maximum quotient depth, sharp numeric bound, witness steps.
A JSON report follows with the complete classification (including the
small-width enumeration under `components.small_widths`) and PASS. The field
`expected_smt_queries` (199) is only the number of unbounded queries the
optional Z3 audit below must discharge; this run does not execute Z3. To run
the readable modules or rebuild the embedded checker:

```bash
python3 verify_small_widths.py            # n=1..4, all c, exhaustive
python3 verify_complete_classification.py # everything, n>=2
python3 build_standalone.py
```

## How the all-width proof closes

The tail families give two distinct fixed points at every larger width:

| c | Even n at least | Odd n at least | Period in m=floor(n/2) |
|---:|---:|---:|---:|
| 4 | 124 | 131 | 7 |
| 7 | 182 | 173 | 5 |

All 291 smaller negative cases for these shifts have explicit competing
cycles or fixed pairs. Competing fixed families exclude c=0,2,3,5,6,8,9. A
two-parameter fixed family closes odd c=1; a persistent seven-cycle closes
even c=1. The full proof checks 114 unbounded fixed-state identities, seven
unbounded cycle edges, and 375 finite negative parameter cases. Completeness
is checked against the tail cutoffs, not assumed from a discovery scan.

## Optional independent audit

```bash
python3 audit_complete_smt.py
```

Requires the Z3 shared library, accessed via ctypes; no Python Z3 package is
needed. It regenerates all queries from the certificates. All 199 unbounded
counterexample queries returned UNSAT on Z3 4.13.3.0. This encoding uses
sorted-digit interval intersections independently of the primary greedy
pairing. Small parameter values before the settled-carry tail are checked
with ordinary integers. Saved models are in smt-checks/. The optional solver
is not required for the primary standalone proof.

If Z3 comes from `pip install z3-solver`, point the loader at its bundled
library first:

```bash
export LD_LIBRARY_PATH="$(python3 -c 'import z3,os;print(os.path.dirname(z3.__file__))')/lib"
```

The audit rewrites smt-checks/ and complete-independent-smt-audit.json, so
run it in a copy of this folder if you want SHA256SUMS to keep matching.

## Proof data and provenance

- shifted_kaprekar_structural_results.pdf is the full paper, typeset with
  LaTeX from shifted_kaprekar_paper.tex (for example `tectonic
  shifted_kaprekar_paper.tex` or `pdflatex`). STRUCTURAL_RESULTS.md gives the
  proof in plain Markdown. The worked example, the derivations and the glossary
  added in the 24 November 2026 revision are in the paper only.
- brute_n7_c4.c enumerates all 10^7 starts at n=7, c=4 and confirms the
  paper's worked example: no other cycle, at most 22 steps, 126 starts that
  need exactly 22.
- shifted_kaprekar_summary.pdf is a two-page summary, built by build_report.py
  (needs ReportLab).
- compact-remaining-tail-cover.json supplies 24 fixed pairs for c4/c7 tails.
- remaining-finite-witnesses.json supplies 291 finite c4/c7 counterwitnesses.
- odd-c1-obstruction-certificate.json supplies six identities and ten boundary cases.
- global-mod3-obstruction-certificate.json handles the seven other shifts.
- even-c1-obstruction-certificate.json supplies the seven-cycle and n=6 pair.
- verify_small_widths.py enumerates all starts for n=1,...,4 and every c.
- complete-classification-verification.json records the primary proof.
- complete-independent-smt-audit.json records the 199-query audit.
- verify_n22_independent.py is a separate complete n=22 graph check.
- ROUTE_LOG.md records the research routes and remaining questions.

Older finite-box data and discovery scripts are not part of this release.
Discovery completeness is not an assumption of the proof. The proof checker
uses only the Python standard library.
AI assistance was used in research and preparation. These checks are
reproducible verification, not external peer review.

Historical releases and intermediate discovery files are not included in this
release. The current proof is the root verifier and its named certificates.

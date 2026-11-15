# Route and proof status

COMPLETE for the specified decimal map, n>=5 and c in {0,...,9}: exactly
(7,4), (13,7), and (22,7) have a universal non-repdigit fixed attractor.
Novelty and priority remain OPEN.

## Positive steps retained

- Width-uniform map on ten paired-difference multiplicities.
- Sixty affine fixed identities and 73 boundary cases exclude seven shifts.
- A persistent seven-cycle excludes even c1; n=6 has a fixed pair.
- The new odd-c1 digit histogram depends on five symmetric sums.
- The new fixed family z=(a,2,0,0,b+3,2a-b,2,0,b,2), with a>=0 and
  0<=b<=2a, closes odd c1 using a second set of fixed rays.
- Linear pairing regions for c4/c7 expose fixed cones. Shifting a seed along
  one ray fills residues for another. Every resulting ray is certified afresh.
- Complete tail covers: c4 even n>=124, odd n>=131;
  c7 even n>=182, odd n>=173.
- All 291 remaining c4/c7 negative cases have explicit arithmetic witnesses.
- All three positive graphs were recomputed with sharp bounds 22,27,49.
- The full proof checks 114 fixed identities, seven cycle edges, and 375
  finite negative cases. All 199 independent unbounded SMT queries are UNSAT.
- The standalone verifier passed from an unrelated working directory.

## Resolved limitations of the previous version

The earlier odd-c1 residue cover was incomplete. The new two-parameter family
closes it. The earlier n<=32 result was finite only. Exact tail covers now
reduce all widths to a finite check, which is complete. The discovery used
linear five-sum models and exact pairing regions; its completeness is not
assumed by the independent proof checkers.

## Attempts not to repeat unchanged

- Unique fixed point is insufficient because competing longer cycles occur.
- The spacing 13,22 does not continue to 31, which has a 20-cycle.
- Lifting only zero differences failed for most shifts.
- One-dominant-digit rays miss the c4/c7 fixed cones.
- Generic twenty-run SMT synthesis timed out; simplified histogram models
  were much easier. The generic synthesis script is not used by the proof.
- Carry settling can need two changes: A=10, incoming carry=-1 is a boundary.

## Remaining questions

- Whether the operator or classification has appeared previously.
- A short analytic explanation selecting the three exceptional small pairs.
- Other bases, arbitrary additive constants, and other variants. These are
  outside the classification established here.

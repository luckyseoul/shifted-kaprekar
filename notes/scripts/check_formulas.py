#!/usr/bin/env python3
"""Exhaustive checks of the column formulas used in notes/structural-analysis.md.

  (2) shift transfer: if F_c(x) has no digit 9 then Q(F_{c+1}(x)) = Q(F_c(x));
      if F_c(x) has no digit 0 then Q(F_{c-1}(x)) = Q(F_c(x))
  (4) zero sources: with v_max > c > v_min, every 0 digit of F_c comes from the
      B2 column with d = c-1 or the B6 column with d = 10-c
  (5) regime formulas A (v_max > c > v_min) and B (v_max <= c) for the output
      histogram in mirror-sum coordinates (see fixed_point_solver.py)
Usage: check_formulas.py [M]   (all states with 1 <= m <= M, default 7)"""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..", "..", "independent-checks")]
import itertools
from indep_core import realize, F, Q
from columns import columns
from fixed_point_solver import hist_A, hist_B, boundary, mirror

M = int(sys.argv[1]) if len(sys.argv) > 1 else 7
cnt = dict(shift=0, shift_bad=0, zero=0, zero_bad=0, A=0, A_bad=0, B=0, B_bad=0)
for m in range(1, M + 1):
    for comb in itertools.combinations_with_replacement(range(10), m):
        z = [0] * 10
        for v in comb: z[v] += 1
        if sum(z[1:]) == 0: continue
        for e in (0, 1):
            x = realize(tuple(z), e)
            outs = {c: F(x, c) for c in range(10)}
            for c in range(10):
                y = outs[c]
                if c < 9 and '9' not in y:
                    cnt['shift'] += 1; cnt['shift_bad'] += Q(outs[c + 1]) != Q(y)
                if c > 0 and '0' not in y:
                    cnt['shift'] += 1; cnt['shift_bad'] += Q(outs[c - 1]) != Q(y)
                if c == 0: continue
                vmax, vmin, vf, vg = boundary(z, c)
                s = mirror(z)
                real = [0] * 10
                for ch in y: real[int(ch)] += 1
                if vmax > c > vmin:
                    for dig, d, half, tag in columns(z, c, e)[0]:
                        if dig == 0:
                            cnt['zero'] += 1
                            cnt['zero_bad'] += not ((tag == 'B2' and d == c - 1) or (tag == 'B6' and d == 10 - c))
                    cnt['A'] += 1; cnt['A_bad'] += real != hist_A(s, e, c, vmax, vf, vg)
                if vmax <= c:
                    cnt['B'] += 1; cnt['B_bad'] += real != hist_B(s, e, c, z[c], vg)
print(f"M = {M}")
print(f"shift transfer   : {cnt['shift']} cases, failures {cnt['shift_bad']}")
print(f"zero sources     : {cnt['zero']} zero digits, failures {cnt['zero_bad']}")
print(f"regime A formula : {cnt['A']} states, failures {cnt['A_bad']}")
print(f"regime B formula : {cnt['B']} states, failures {cnt['B_bad']}")
bad = cnt['shift_bad'] + cnt['zero_bad'] + cnt['A_bad'] + cnt['B_bad']
print('RESULT:', 'PASS' if bad == 0 else 'FAIL'); sys.exit(1 if bad else 0)
